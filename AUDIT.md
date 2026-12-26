# Deep Audit — pragmaplaybook at 1.1.0

**Date:** 2026-12-26 · **Base:** `main` @ `cb179f1` (VERSION 1.1.0, 20 skills) ·
**Outcome:** release 1.2.0 fixes every finding that can be fixed in-repo;
owner-only actions are listed at the end with exact commands.

## How this audit was done

Every tracked file was read (2,135 lines at audit start). Claims were verified
by execution, not assumed: `run_tests.py`, frontmatter parsed with a real YAML
parser for all 20 skills, JSON validity, `gh` API checks of repo settings
(tags, releases, discussions/wiki state, labels), and a throwaway-HOME test of
`scripts/install.sh`. After fixes, the new validator, the calibration check,
the installer scenarios, and a mutation test (break a heading, a registry
entry, and VERSION; confirm the validator catches all three) were re-run.

## The panel: five review lenses

1. **Release & community-health maintainer** — has cut releases and triaged
   other people's weekends away. Cares about CI, tags, changelogs that tell
   the truth, and support channels that exist.
2. **Security engineer** — assumes anything installable will be run by someone
   who didn't read it. Cares about destructive defaults and honest scope.
3. **Agent-ecosystem specialist** — ships skills/plugins across tools. Cares
   about trigger descriptions, registry drift, and claims that rot when a
   vendor ships an update.
4. **Documentation lead** — believes duplication is drift scheduled for later.
   Cares about one source of truth and examples before abstractions.
5. **QA lead** — trusts only what was executed. Cares about coverage,
   reproducible records, and validators that fail when they should.

## What the panel agreed is genuinely good

Steal these patterns; they are above the median for skill collections:

- The `pr-review` skill itself: provable-findings discipline, severity =
  impact × likelihood × reach, prompt-injection case in calibration. The
  calibration cases are small, targeted, and have real "Must not" criteria.
- Nineteen of twenty skills already satisfied the six-section rule, the
  ~200-line limit, `name` == directory, and YAML validity at audit start
  (verified by parsing, not eyeballing).
- Honest hedging in places ("verify behavior in your version"), a correct
  `CLAUDE.md` → `@AGENTS.md` import in-repo, and a third-party-installer
  warning in README Option B.
- Label hygiene on GitHub (`wayfinder:map`/`wayfinder:ticket` exist) and a
  `bug`/`enhancement` template pair that mostly works.

## Findings

Severity: **High** = users misled, data loss, or the repo not practicing what
it preaches. **Medium** = drift or confusion that compounds. **Low** = polish.

Status: **Fixed** in 1.2.0 · **Owner** = needs repo-owner rights (sandbox token
got HTTP 403 on settings changes; docs were corrected to match reality meanwhile).

| ID | Sev | Lens | Finding | Evidence | Status |
|----|-----|------|---------|----------|--------|
| S-1 | High | Security | `install.sh` silently overwrites `~/.claude/CLAUDE.md` and tool skill dirs (`ln -sfn`), no backup, no uninstall, half-state on failure | old `scripts/install.sh:11-21` | **Fixed** — backups to timestamped siblings, existing CLAUDE.md kept, `--dry-run`/`--uninstall`, tested in throwaway HOME |
| S-2 | High | Security | Global install was broken: AGENTS.md symlinked *as* `~/.claude/CLAUDE.md`, whose `@AGENTS.md` import resolves to a nonexistent `~/.claude/AGENTS.md` | old `install.sh:16` + `CLAUDE.md` | **Fixed** — router links to `~/.claude/AGENTS.md`; CLAUDE.md created only if absent |
| S-3 | Medium | Security | SECURITY.md scope claimed "Markdown only (no executable code)" while the repo ships `install.sh` + `run_tests.py` | `SECURITY.md:15` | **Fixed** — accurate scope, installer called out for review |
| S-4 | Medium | Security | Personal Gmail published in 4 files incl. marketplace JSON (spam magnet); no private vulnerability reporting | `marketplace.json`, `SECURITY.md`, `SUPPORT.md`, `CODE_OF_CONDUCT.md` | **Fixed** (marketplace email removed) / **Owner**: enable private vulnerability reporting, then retire email |
| R-1 | High | Release | No CI; repo's own six-section/frontmatter rules enforced by hand ("There is no automated CI yet") | `README.md`, `CHANGELOG.md` notes | **Fixed** — `scripts/validate.py` + Actions CI (3.10/3.12, `contents: read`) |
| R-2 | High | Release | Version 1.1.0 untagged (only `v1.0.0` exists), zero GitHub Releases, yet README tells users to pin via `git checkout v1.0.0` | `gh api .../tags`, `gh release list` → empty | **Owner** — tag + release `v1.2.0` after merge (commands below); changelog entry prepared |
| R-3 | Medium | Release | CHANGELOG structure broken: 1.1.0 content under `[Unreleased]`, duplicate `Added`, `[1.0.0] - TBD`, and a "Removed issue templates" entry for files that exist | `CHANGELOG.md` pre-fix | **Fixed** — restructured; false entry corrected, real dates restored |
| R-4 | Medium | Release | SUPPORT.md/CONTRIBUTING route users to GitHub Discussions, which is disabled (`hasDiscussionsEnabled=false`) | `gh repo view` | **Fixed** docs to reality / **Owner**: enable Discussions if wanted |
| R-5 | Low | Release | Empty Wiki enabled (fragmentation risk), repo description omits 14 skills, `deleteBranchOnMerge=false` | `gh repo view`; wiki git remote → not found (empty) | **Owner** — one `gh repo edit` command below (attempted; 403) |
| R-6 | Low | Release | No CODEOWNERS; governance/bus-factor unstated | repo tree | **Fixed** — CODEOWNERS added (single maintainer, stated plainly) |
| E-1 | High | Ecosystem | Registry drift: github-app.yml + bug dropdown listed 10/20 skills, marketplace keywords 6/20, plugin keywords missed `debug` — six lists, no sync mechanism | scripted cross-check | **Fixed** — all list 20; validator fails on future drift |
| E-2 | Medium | Ecosystem | `system-design/SKILL.md` never references its companion `canvas.md` (README/AGENTS did; the skill itself — what loads at runtime — didn't) | `grep canvas skills/system-design/SKILL.md` → 0 | **Fixed** — referenced in Step 1 |
| E-3 | Medium | Ecosystem | Trigger collisions with no routing precedence: grill≈critic ("stress-test a plan"), engineer/tdd/pr-review/qa-engineer overlap | descriptions | **Fixed** — descriptions disambiguated; AGENTS.md "When skills overlap" |
| E-4 | Medium | Ecosystem | `tdd` description had no "Use when" trigger clause (the primary routing signal); inconsistent quoting across skills | frontmatter audit | **Fixed** — trigger clause added; `license: MIT` standardized on all 20 |
| E-5 | Low | Ecosystem | Per-tool claims (Copilot skill paths, OpenCode/Copilot CLI commands, github-app.yml as fact) stated without tested versions | `install.sh`, `SUPPORT.md`, `README.md` | **Fixed** — hedged/vendor-neutral; paths remain best-effort, `--dry-run` shows them first |
| E-6 | Low | Ecosystem | Marketplace entry minimal: no version/author/homepage while plugin.json carries them | `marketplace.json` | **Fixed** — fields added, synced to 1.2.0 |
| D-1 | Medium | Docs | README repeats the one-line fallback 3× and the github-app block 2× (~50 lines) — in a repo whose philosophy is "prefer deletion" | `README.md:43-91` pre-fix | **Fixed** — deduplicated; README is shorter net |
| D-2 | Medium | Docs | "How it actually works" conflated skills-CLI copying with instruction-file routing; inaccurate for every tool | `README.md:79-81` pre-fix | **Fixed** — rewritten per-mechanism |
| D-3 | Medium | Docs | No example output anywhere; first-time users cannot judge quality without installing | repo-wide search | **Fixed** — calibration-derived example in README |
| D-4 | Low | Docs | Mixed U.S./British spelling (hypothesise/authorisation/synthesising vs authorize/synthesizing) | 9 instances | **Fixed** — U.S. standard throughout |
| D-5 | Low | Docs | CODE_OF_CONDUCT is a truncated Covenant still claiming version 2.1 fidelity | `CODE_OF_CONDUCT.md` | **Fixed** — labeled "Condensed from", canonical link, enforcement note |
| D-6 | Low | Docs | TEST_RESULTS.md duplicated criteria from tests (drift guaranteed), "at branch tip" with no SHA, single-reviewer summaries presented as record | `TEST_RESULTS.md` | **Fixed** — historical banner, deduped to source of truth |
| Q-1 | High | QA | Calibration coverage 1/20 skills; CONTRIBUTING demands cases for new skills yet 10 role skills shipped without any | `tests/` listing | **Partially fixed** — `tests/README.md` template + rule enforced by review; backfill stays **open** (cases must be *executed*, not rubber-stamped) |
| Q-2 | Medium | QA | `run_tests.py` accepted any case count, never required a diff block, traceback on missing file, not executable | old `run_tests.py` | **Fixed** — asserts 6, requires diffs, clean exit 2, `chmod +x` |
| Q-3 | Medium | QA | Flagship `pr-review` had 10 `##` headings with Verification *not* last (exit gate buried mid-file); `system-design` matrix also broke the order | heading scan | **Fixed** — demoted to `###` under Process, content preserved verbatim (line-integrity checked); validator now requires exactly the six |
| Q-4 | Low | QA | Copy-paste duplication: pre-Overview paragraphs repeating Overview in tdd/debug/grill/wayfinder; tdd "Rationalizations" restated Red Flags as excuses | skills audit | **Fixed** |
| Q-5 | Low | QA | `wayfinder` was a stub: one-line subsections, no templates, undefined frontier/blocking, invocation deferred to "depends on tracker" | `skills/wayfinder/SKILL.md` pre-fix | **Fixed** — map/ticket templates, frontier rules, chart-vs-resolve modes (69 → 97 lines) |
| Q-6 | Low | QA | `canvas.md` trailing whitespace fails `git diff --check`/markdown lint; no `.editorconfig`, Python artifacts unignored | grep, `.gitignore` | **Fixed** |

## Fix verification (all run, all green)

```bash
python3 scripts/validate.py   # PASS: 20 skills valid; registries in sync; VERSION/plugin/CHANGELOG agree
python3 run_tests.py          # PASS: 6 calibration cases, criteria + diff blocks present
# PyYAML parse of all 20 frontmatters: OK (incl. new license fields)
# install.sh in throwaway HOME: dry-run writes nothing; fresh install links +
#   creates ~/.claude/CLAUDE.md; re-run idempotent; uninstall removes only its
#   own links; pre-existing CLAUDE.md and a real skills/ dir survive (backup)
# Mutation test: renamed heading + dropped registry entry + VERSION bump
#   -> validator exits 1 naming all three
```

## Owner actions (cannot be done from this branch)

1. **Tag and release 1.2.0 after merge** (fixes R-2):
   `git tag v1.2.0 && git push origin v1.2.0`, then `gh release create v1.2.0 --title "1.2.0" --notes-from-tag` (or paste the `[1.2.0]` changelog section). Until then, pinning instructions can only reference `v1.0.0`.
2. **Repo settings** (fixes R-4/R-5; attempted here, API returned 403):
   `gh repo edit hasitpbhatt/pragmaplaybook --enable-discussions --enable-wiki=false --delete-branch-on-merge --description "Drop-in agent skills that enforce senior-engineer discipline: PR reviews, debugging, TDD, incident response, interviews, planning, and product/UX/data/security roles." --add-topic agent-skills`
   If Discussions stay off, current docs are already correct — no doc change needed either way.
3. **Enable private vulnerability reporting** in Settings → Security (fixes the rest of S-4), then replace the email in `SECURITY.md` with the advisory link.
4. **Backfill calibration cases** for the other 19 skills (Q-1), one executed case at a time per `tests/README.md`; append results to `TEST_RESULTS.md` as dated sections.
5. **Re-run the 6 `pr-review` calibration cases** once post-restructure (Q-3 changed heading levels only, content verified intact) and append the dated result.

## Bottom line

The skills were never the problem — `pr-review` in particular is the real
asset. The gaps were everything *around* the skills: no automation enforcing
the repo's own rules, six hand-synced lists that had already drifted, an
installer that could eat a user's `CLAUDE.md`, and release bookkeeping that
didn't match the tags. That's why 1.2.0 is mostly tooling and hygiene: the
discipline this repo sells is now enforced on the repo itself.

## Round 2 — re-review of the 1.2.0 fixes themselves (PR #17)

Same five lenses, second pass, aimed at the round-1 fixes rather than the
original repo. The Kilo Code Review bot reviewed PR #17 and reported
"No Issues Found"; the panel disagreed — with reproductions. Every fix below
was demonstrated failing before and passing after.

| ID | Sev | Lens | Finding | Status |
|----|-----|------|---------|--------|
| R2-1 | High | QA / Security | `install.sh --dry-run` still wrote to disk: a bare `mkdir -p ~/.config/opencode` sat outside the `run()` dry-run wrapper (verified: fresh HOME gained `.config/opencode` under `--dry-run`, contradicting "changes nothing") | **Fixed** — mkdir removed (`link()` already creates parents via `run()`); CI now asserts a dry run leaves HOME empty |
| R2-2 | High | QA | Validator blind spots: a `skills/<dir>/` without `SKILL.md` (or a stray file under `skills/`) passed silently, and the marketplace `version` added in E-6 was never checked against VERSION — the validator reported PASS over both (verified on a mutated copy) | **Fixed** — enumeration of `skills/` entries + marketplace version sync enforced; mutation re-test names all three faults |
| R2-3 | High | Docs / QA | Round-1 process failure: the edit script for CONTRIBUTING.md captured the original file text as a default argument, so only the last of four replacements survived. Three claimed fixes (Discussions→Issues, standards incl. `license`/no-other-`##`, no-code-in-skill clarification) were absent while round-1 reporting said they were done. Caught by diffing the file against the audit's own claims | **Fixed** — CONTRIBUTING.md properly rewritten and grep/diff-verified; process lesson: verify edits by reading the result, not the intention |
| R2-4 | Medium | Security | CI pinned `actions/checkout@v4` / `setup-python@v5` by mutable major tag only | **Fixed** — pinned to full commit SHAs (`11d5960…`, `a26af69…`, resolved via the GitHub API); CI re-run proves them |
| R2-5 | Low | Docs | README example: invented `Checks:`/`Not reviewed:` lines were presented as "from calibration case 1" rather than condensed from the case plus its recorded result | **Fixed** — relabeled illustrative/condensed |
| R2-6 | Low | Ecosystem | Validator frontmatter parser only understood double-quoted values; a single-quoted value containing `: ` would false-error | **Fixed** — both quote styles parsed; CONTRIBUTING documents the simple-lines format |

Verified clean in round 2: the `pr-review` heading restructure reads
coherently end-to-end (Scale → steps 1–6 → Report → Your own → Submitting →
Rationalizations; no logic break, content intact); frontmatter `license`
fields still parse under PyYAML for all 20 skills; installer suite and
validator/calibration checks re-run green; `git diff --check` clean.

Bottom line after round 2: the fixes now survive the scrutiny they were
built to apply — including the discovery (R2-3) that round 1's own editing
process needed the verification step it preaches.
