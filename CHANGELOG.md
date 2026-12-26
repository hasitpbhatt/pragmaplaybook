# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [Unreleased]

## [1.2.0] - 2026-12-26

Deep audit release (see `AUDIT.md`): automation, installer safety, and
registry-sync fixes. No skill's six-section interface changed.

### Added

- `scripts/validate.py` (stdlib-only) enforcing the skill standards:
  frontmatter (`name`/`description`/`license: MIT`), exactly the six required
  `##` sections in order, the ~200-line limit, plus sync across every registry
  that lists skills (AGENTS.md, README, plugin/marketplace manifests,
  `.github/github-app.yml`, bug-report template) and VERSION/CHANGELOG agreement
- GitHub Actions CI (`.github/workflows/ci.yml`): validator + calibration
  check + installer smoke test on Python 3.10 and 3.12, read-only permissions
- `AUDIT.md`: five-lens deep audit (release/community, security, agent
  ecosystem, documentation, QA) with findings and fix status
- `tests/README.md`: how calibration cases work and how to add cases for a new skill
- Hardened `scripts/install.sh` with `--dry-run` and `--uninstall`
- `license: MIT` frontmatter on every skill; `.editorconfig`; `.github/CODEOWNERS`

### Changed

- `pr-review` and `system-design`: extra `##` headings demoted to `###`
  subsections under Process so Verification is again the last section and the
  six-section order holds exactly; no guidance removed (the skill-editing
  reminder moved from the `pr-review` skill into `tests/README.md`)
- `tdd` description now carries an explicit trigger clause
- `grill`/`critic` descriptions disambiguated (interactive interview vs solo critique)
- `AGENTS.md` gained a "When skills overlap" routing section
- U.S. spelling standardized across skills/README/AGENTS (was mixed `-ise`/`-ize`)

### Fixed

- Registry drift: `.github/github-app.yml` and the bug-report dropdown listed
  only 10 of 20 skills; marketplace keywords listed only 6; `plugin.json`
  keywords missed `debug`. All registries now list all 20 skills
- `scripts/install.sh` no longer overwrites existing files: targets are backed
  up to timestamped siblings, an existing `~/.claude/CLAUDE.md` is kept (with a
  hint to add the `@AGENTS.md` import), and the Claude router now links to
  `~/.claude/AGENTS.md` so the import resolves
- `run_tests.py` now asserts exactly 6 cases and requires a diff block per case;
  both scripts are executable
- Duplicate pre-Overview paragraphs removed in `tdd`, `debug`, `grill` and
  `wayfinder`; `tdd` rationalizations rewritten as excuses, not restated red flags
- `wayfinder` Process fleshed out: map/ticket body templates, frontier and
  blocking rules, chart-vs-resolve invocation modes
- `skills/system-design/SKILL.md` now references its companion `canvas.md`;
  trailing whitespace removed from the canvas template
- CHANGELOG structure repaired: previously the 1.1.0 content sat under
  `[Unreleased]` with a duplicate `Added` heading, a false "templates removed"
  entry (the files exist), and `[1.0.0] - TBD`

## [1.1.0] - 2026-12-25

### Added

- Ten product role skills, each following the six-section rule:
  `product-strategist`, `ux-researcher`, `ux-designer`, `founder`, `data-analyst`,
  `critic`, `security-reviewer`, `growth-marketer`, `qa-engineer`, `engineer`
- `AGENTS.md` "Role skills" router section
- README skill-table rows for the ten role skills
- New skills listed in `.claude-plugin/plugin.json` and its keywords

### Fixed

- `.claude-plugin/plugin.json` version aligned to `VERSION` (both 1.1.0)

## [1.0.1] - 2026-11-25

### Added

- Community health files: CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, SUPPORT,
  issue templates, PR template
- Cross-tool portability: `CLAUDE.md` router import, marketplace manifests
- Global install script (`scripts/install.sh`)

### Changed

- `pr-review`: added "Submitting the PR (repo requirements)" covering the
  target repo's template and CONTRIBUTING, AI policy and disclosure, demo proof,
  honest checkboxes, and lean human descriptions

## [1.0.0] - 2026-11-24

### Added

- `VERSION` and `CHANGELOG.md`
- `run_tests.py` calibration-case check (parseable, states criteria, non-zero exit otherwise)
- Initial release: the ten workflow skills (`pr-review`,
  `system-design`, `coding-interview`, `learning`, `incident-response`,
  `wayfinder`, `tdd`, `debug`, `grill`, `retro`)

### Notes

- Calibration cases for `pr-review` were executed against a skill-loaded
  reviewer: 6/6 pass (see `TEST_RESULTS.md`, historical record of 2026-11-24)
- Version tagging follows semver; breaking changes to skill interfaces
  (heading names, frontmatter fields) bump the major version
