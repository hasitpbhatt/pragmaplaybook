# pragmaplaybook

[![CI](https://github.com/hasitpbhatt/pragmaplaybook/actions/workflows/ci.yml/badge.svg)](https://github.com/hasitpbhatt/pragmaplaybook/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Succinct, powerful, drop-in.** A collection of agent skills and playbooks for interviews, PR reviews, learning, incident response, debugging, TDD, planning, retrospectives, and product/UX/data/security roles — load any skill into your AI agent and it enforces the same discipline a senior engineer would.

## What's inside

```
skills/         → Agent-loadable SKILL.md files (drop this repo into your agent)
AGENTS.md       → Router that tells an agent which skill to load, and when
scripts/        → validate.py (structure + registry sync) and install.sh (global symlinks)
tests/          → Calibration test cases (currently pr-review; see tests/README.md)
CHANGELOG.md    → Release history (Keep a Changelog)
VERSION         → Current released version
```

Most skills are a single `SKILL.md` with YAML frontmatter (`name`, `description`, `license`). `skills/system-design/canvas.md` is a fillable companion template loaded alongside the system-design skill, and `tests/pr-review.md` holds its calibration cases.

Twenty skills ship in two groups. **Workflow skills** cover doing: PR reviews,
system design and coding interviews, learning, incident response, wayfinding, TDD,
debugging, grilling a plan, and retros. **Role skills** cover deciding and judging:
`product-strategist`, `founder`, `growth-marketer`, `ux-researcher`, `ux-designer`,
`engineer`, `qa-engineer`, `security-reviewer`, `data-analyst`, `critic`.

## Quick start

### Option A: Manual (works everywhere, no installer)

Drop `AGENTS.md` in your repo root, or load a single skill on demand:

```
Load skills/pr-review/SKILL.md before reviewing this PR.
```

This requires no tools and works in any agent (Claude Code, Cursor, OpenCode, Copilot CLI, VS Code, etc.).

### Option B: skills CLI installer (third-party)

```bash
npx skills add hasitpbhatt/pragmaplaybook
```

The `skills` CLI is a third-party open-source tool not maintained by this repo. Review what it writes to your machine and pin the CLI version before running in shared/CI environments. Skills are read-only Markdown; the installer should only add files under your skill directory.

To pin a version, check out a git tag (releases are tagged `vX.Y.Z`, e.g. `git checkout v1.2.0`) or copy the files you want into your own repo.

### Claude Code plugin (optional)

This repo is also a Claude Code plugin marketplace (`hasitpbhatt/pragmaplaybook`, see `.claude-plugin/`). Add the marketplace from inside Claude Code and install `pragmaplaybook-skills`; the twenty skills then load by name. Vendor commands change between versions — prefer your version's plugin docs if they differ.

### Global install script (optional)

```bash
bash scripts/install.sh --dry-run   # preview, changes nothing
bash scripts/install.sh             # symlink skills/ into each tool's global skill dir
bash scripts/install.sh --uninstall # remove only the symlinks it created
```

The installer backs up anything it would replace and never overwrites an existing `~/.claude/CLAUDE.md`.

### Optional: .github/github-app.yml (Copilot)

Some Copilot setups read a repo-level instructions file. If yours does, copy `.github/github-app.yml` from this repo into yours (or merge its `instructions:` into your existing file) so Copilot sessions route to the right skill. Treat this as optional and unverified across Copilot versions: the drop-in `AGENTS.md` and the one-line prompt above work without it.

### How routing works

Loaders differ per tool, so there is no single mechanism: the skills CLI copies skill directories where the tool discovers them; `AGENTS.md` (and the Copilot instructions file) are plain instruction files the agent reads at session start and follows to open the right `SKILL.md`; a one-line prompt just tells the agent which file to read. All three end at the same `skills/<name>/SKILL.md` files — pick whichever your tool supports, and pin tool versions you have tested.

## Skills

All skills live under `skills/<name>/SKILL.md`.

| Skill | Use when |
|---|---|
| `pr-review` | Before merging any change — enforces design → correctness → security → performance → tests → readability, scaled to risk |
| `system-design` | Technical interview — 6-step framework + trade-off matrix |
| `coding-interview` | DSA + behavioral interview coach (STAR, complexity, honesty gates) |
| `learning` | Turn notes into durable knowledge (spaced repetition, Feynman) |
| `incident-response` | Production incidents, on-call, postmortem |
| `wayfinder` | Plan huge, multi-session work as a map of decision tickets |
| `tdd` | Red-green-refactor TDD with vertical slices |
| `debug` | Disciplined debug loop (feedback → hypothesize → fix) |
| `grill` | Relentless interview to stress-test a plan or idea |
| `retro` | Post-session improvements to the agent's environment |
| `product-strategist` | Deciding what to build next, who it is for, or what to cut |
| `founder` | Choosing between bets, setting price, or protecting runway |
| `growth-marketer` | Positioning, launch plans, or acquisition experiments |
| `ux-researcher` | Planning interviews or usability tests, or synthesizing findings |
| `ux-designer` | Shaping an interaction, screen, or user flow into a buildable spec |
| `engineer` | Implementing a scoped feature or fix and proving it works |
| `qa-engineer` | Attacking a change adversarially before calling it done |
| `security-reviewer` | Reviewing auth, secrets, injection, or data exposure |
| `data-analyst` | Defining metrics, writing SQL, or judging an experiment result |
| `critic` | Red-teaming a settled plan or argument before committing |

## Example output

Illustrative output, condensed from calibration case 1 in `tests/pr-review.md` and its recorded result in `TEST_RESULTS.md` (an invoice endpoint with a missing per-object authorization check, bundled with a rename):

```
Verdict: Request changes
Checks: tests NOT RUN · backend checks N/A
Findings:
  Blocker: any logged-in user can read any invoice · api/invoices.py:get_invoice ·
    trigger: user A requests user B's invoice id · expected 403, actual returns B's row ·
    fix: check invoice.owner_id == current_user.id before returning
  Required: no test for the new endpoint
  Request: move the rename into its own PR (mixed change)
Not reviewed or could not verify: login/session handling (outside the diff)
```

Note what is absent: no SQL-injection alarm (the query is parameterized) and no style nits. That restraint is the skill working as intended; see `TEST_RESULTS.md`.

## Using these in your own repo

1. Install, or copy `skills/` and `AGENTS.md` in.
2. Keep `AGENTS.md` — it's the routing table. Without it the agent won't know the skills exist.
3. Skills are read-only guidance: no skill executes code or requires network access. (The repo's own `scripts/` are separate reviewable tooling; see Option B's installer warning and `scripts/install.sh --dry-run`.)

## Philosophy

- **One idea per file.** No fluff.
- **Process, not prose.** Every skill is a workflow with steps, gates, and exit criteria.
- **Anti-rationalization.** Each skill lists the excuses agents use to skip steps, with rebuttals.
- **Verification is non-negotiable.** "Seems right" is never sufficient.

## Contributing

Every skill must include Overview, When to Use, Process, Rationalizations, Red Flags, and Verification, in that order, and no other `##` headings (subsections go under Process as `###`). If a `SKILL.md` exceeds ~200 lines, split it. Prefer deletion over addition: a skill that removes complexity beats one that adds it. No skill merges without a Verification section.

### Adding a new skill

1. Create `skills/<name>/SKILL.md` with YAML frontmatter `name`, `description`, and `license: MIT`.
2. Include the six required sections in order. Keep descriptions actionable (trigger phrases).
3. Add a routing line to `AGENTS.md` and a row to the README skill table.
4. If you ship a companion file (like `skills/system-design/canvas.md`), mention it in README and AGENTS.
5. Add or update calibration cases in `tests/` (currently `tests/pr-review.md`).

### Validating changes

```bash
python3 scripts/validate.py   # frontmatter, six sections, line limit, registry sync, version agreement
python3 run_tests.py          # calibration cases parse and state Must/Must-not criteria
```

Both are stdlib-only (Python 3.10+) and run in CI (`.github/workflows/ci.yml`) on every push and PR. To execute the calibration cases for real, load `skills/pr-review/SKILL.md` in your AI agent, present each case diff from `tests/pr-review.md`, and record the outcome in `TEST_RESULTS.md` (see `tests/README.md`).

## Third-party skills

`skills-lock.json` and any skill it references are local install state, not part of this repo. They're gitignored so consumers don't inherit unrelated skills. Third-party skills keep their own licenses — this repo's MIT covers only the skills listed above.

## License

MIT
