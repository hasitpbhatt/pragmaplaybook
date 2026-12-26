#!/usr/bin/env python3
"""Validate pragmaplaybook structure and registry sync. Stdlib only (Python 3.10+).

Checks every skills/<name>/SKILL.md (frontmatter, six required sections in
order, line limit, no trailing whitespace, no obvious secrets) and that every
registry that lists skills -- AGENTS.md, README.md, .claude-plugin/plugin.json,
.claude-plugin/marketplace.json, .github/github-app.yml and the bug-report
template -- agrees with the skills/ directory. Also checks that VERSION,
plugin.json and CHANGELOG.md agree, and that the pr-review calibration cases
still state Must / Must not criteria.

Usage: python3 scripts/validate.py
Exits 1 with every problem listed, or 0 with a PASS summary.
"""

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
REQUIRED_SECTIONS = ["Overview", "When to Use", "Process", "Rationalizations", "Red Flags", "Verification"]
MAX_LINES = 200
NAME_RE = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
SECRET_RES = [
    re.compile(r"AKIA[0-9A-Z]{16}"),
    re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----"),
    re.compile(r"ghp_[A-Za-z0-9]{20,}"),
    re.compile(r"(?i)(api[_-]?key|secret|passwd|password|access[_-]?token)\s*[:=]\s*[\"'][^\"'\s]{8,}[\"']"),
]

errors = []


def error(where, message):
    errors.append(f"{where}: {message}")


def read(path):
    try:
        return path.read_text(encoding="utf-8")
    except FileNotFoundError:
        error(str(path.relative_to(ROOT)), "file missing")
        return ""


def parse_frontmatter(text, where):
    """Return {key: value} for simple `key: value` lines, or None if absent."""
    if not text.startswith("---\n"):
        error(where, "missing YAML frontmatter opening '---'")
        return None
    end = text.find("\n---\n", 4)
    if end == -1:
        error(where, "unterminated YAML frontmatter")
        return None
    fields = {}
    for line in text[4:end].splitlines():
        if ":" not in line:
            continue
        key, _, value = line.partition(":")
        value = value.strip()
        if len(value) >= 2 and value[0] == value[-1] and value[0] in "\"'":
            quote = value[0]
            value = value[1:-1].replace("\\" + quote, quote).replace("\\\\", "\\")
        elif ": " in value:
            error(where, f"unquoted frontmatter value for '{key.strip()}' contains ': '; quote it")
        fields[key.strip()] = value
    return fields


def check_skill(path):
    where = str(path.relative_to(ROOT))
    text = read(path)
    lines = text.splitlines()
    if len(lines) > MAX_LINES:
        error(where, f"{len(lines)} lines exceeds the ~{MAX_LINES}-line limit; split or trim the skill")
    for no, line in enumerate(lines, 1):
        if line != line.rstrip():
            error(where, f"trailing whitespace on line {no}")
    for pattern in SECRET_RES:
        if pattern.search(text):
            error(where, f"possible secret matching {pattern.pattern!r}; remove it")
    fm = parse_frontmatter(text, where)
    if fm is not None:
        name = fm.get("name", "")
        if name != path.parent.name:
            error(where, f"frontmatter name '{name}' does not match directory '{path.parent.name}'")
        if not NAME_RE.match(name) or len(name) > 64:
            error(where, f"frontmatter name '{name}' must be lowercase-hyphen, <=64 chars")
        desc = fm.get("description", "")
        if not (20 <= len(desc) <= 1024):
            error(where, f"description length {len(desc)} outside 20..1024 chars (Agent Skills limit)")
        if fm.get("license") != "MIT":
            error(where, "frontmatter license must be 'license: MIT'")
    heads = re.findall(r"^## (.+)$", text, re.MULTILINE)
    if heads != REQUIRED_SECTIONS:
        error(where, f"H2 sections must be exactly {REQUIRED_SECTIONS} in order; got {heads}")
    ver = text.split("## Verification", 1)
    if len(ver) == 2 and "- [" not in ver[1]:
        error(where, "Verification section has no '- [ ]' checklist item")


def check_registries(names):
    agents = read(ROOT / "AGENTS.md")
    readme = read(ROOT / "README.md")
    github_app = read(ROOT / ".github/github-app.yml")
    bug_tpl = read(ROOT / ".github/ISSUE_TEMPLATE/bug_report.yml")
    for name in sorted(names):
        if f"skills/{name}/SKILL.md" not in agents:
            error("AGENTS.md", f"no routing entry for skill '{name}'")
        if f"| `{name}` |" not in readme:
            error("README.md", f"no skill-table row for '{name}'")
        if f"skills/{name}/SKILL.md" not in github_app:
            error(".github/github-app.yml", f"not routed: '{name}' missing")
        if f"- {name}\n" not in bug_tpl:
            error(".github/ISSUE_TEMPLATE/bug_report.yml", f"dropdown has no option for '{name}'")

    version = read(ROOT / "VERSION").strip()
    if not re.match(r"^\d+\.\d+\.\d+$", version):
        error("VERSION", f"not a semver 'X.Y.Z': {version!r}")

    plugin_path = ROOT / ".claude-plugin/plugin.json"
    try:
        plugin = json.loads(read(plugin_path))
    except json.JSONDecodeError as exc:
        error(".claude-plugin/plugin.json", f"invalid JSON: {exc}")
        plugin = {}
    if plugin.get("version") != version:
        error(".claude-plugin/plugin.json", f"version {plugin.get('version')!r} != VERSION {version!r}")
    listed = {p.removeprefix("./skills/") for p in plugin.get("skills", [])}
    if listed != names:
        error(".claude-plugin/plugin.json", f"skills list drift; missing={sorted(names - listed)} extra={sorted(listed - names)}")
    keywords = set(plugin.get("keywords", []))
    if not names <= keywords:
        error(".claude-plugin/plugin.json", f"keywords missing skill names: {sorted(names - keywords)}")

    try:
        marketplace = json.loads(read(ROOT / ".claude-plugin/marketplace.json"))
    except json.JSONDecodeError as exc:
        error(".claude-plugin/marketplace.json", f"invalid JSON: {exc}")
        marketplace = {}
    plugins = marketplace.get("plugins", [])
    if plugins and plugins[0].get("version") != version:
        error(".claude-plugin/marketplace.json", f"plugin version {plugins[0].get('version')!r} != VERSION {version!r}")
    mk_keywords = set(plugins[0].get("keywords", [])) if plugins else set()
    if not names <= mk_keywords:
        error(".claude-plugin/marketplace.json", f"keywords missing skill names: {sorted(names - mk_keywords)}")

    changelog = read(ROOT / "CHANGELOG.md")
    if "[Unreleased]" not in changelog:
        error("CHANGELOG.md", "no [Unreleased] section")
    if not re.search(rf"^## \[{re.escape(version)}\]", changelog, re.MULTILINE):
        error("CHANGELOG.md", f"no heading for current VERSION {version}")
    if re.search(r"^## \[.+\] - TBD", changelog, re.MULTILINE):
        error("CHANGELOG.md", "release heading with '- TBD' date; use a real date")

    if read(ROOT / "CLAUDE.md").strip() != "@AGENTS.md":
        error("CLAUDE.md", "must contain exactly '@AGENTS.md'")

    tests = read(ROOT / "tests/pr-review.md")
    sections = re.split(r"\n## \d+\.", tests)[1:]
    if len(sections) != 6:
        error("tests/pr-review.md", f"expected 6 calibration cases, found {len(sections)}")
    for i, section in enumerate(sections, 1):
        if "- Must:" not in section:
            error("tests/pr-review.md", f"case {i} has no '- Must:' criterion")
        if "- Must not:" not in section:
            error("tests/pr-review.md", f"case {i} has no '- Must not:' criterion")
        if "```diff" not in section:
            error("tests/pr-review.md", f"case {i} has no diff block")


def main():
    skills_dir = ROOT / "skills"
    skill_paths = sorted(skills_dir.glob("*/SKILL.md"))
    if not skill_paths:
        error("skills/", "no SKILL.md files found")
    if skills_dir.is_dir():
        for entry in sorted(skills_dir.iterdir()):
            if entry.is_dir() and not (entry / "SKILL.md").is_file():
                error(f"skills/{entry.name}/", "skill directory without SKILL.md")
            elif not entry.is_dir():
                error(f"skills/{entry.name}", "stray file under skills/; skills/<name>/SKILL.md only")
    names = set()
    for path in skill_paths:
        names.add(path.parent.name)
        check_skill(path)
    check_registries(names)
    if errors:
        print(f"FAIL: {len(errors)} problem(s) found:\n")
        for problem in errors:
            print(f"  - {problem}")
        return 1
    print(f"PASS: {len(names)} skills valid; all registries in sync; VERSION, plugin.json and CHANGELOG agree.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
