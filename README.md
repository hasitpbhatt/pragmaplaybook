# pragmaplaybook

**Succinct, powerful, drop-in.** A collection of agent skills and playbooks for interviews, PR reviews, learning, incident response, debugging, TDD, planning, and retrospectives — load any skill into your AI agent and it enforces the same discipline a senior engineer would.

## What's inside

```
skills/         → Agent-loadable SKILL.md files (drop this repo into your agent)
AGENTS.md       → Router that tells an agent which skill to load, and when
tests/          → Calibration test cases (currently pr-review)
CHANGELOG.md    → Release history (Keep a Changelog)
VERSION         → Current released version
```

Most skills are a single `SKILL.md` with YAML frontmatter (`name`, `description`). `skills/system-design/canvas.md` is a fillable companion template loaded alongside the system-design skill, and `tests/pr-review.md` holds its calibration cases.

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

Or load one skill on demand — this fallback works in any agent, including ones with no install command:

```
Load skills/pr-review/SKILL.md before reviewing this PR.
```

Or let the agent self-select: drop `AGENTS.md` in your repo root and it routes each situation to the right skill.

To pin a version, check out a git tag (e.g., `git checkout v1.0.0`) or copy the files you want into your own repo.

### Creating .github/github-app.yml (optional, Copilot-specific)

Create `.github/github-app.yml` in the root of your repo if you use GitHub Copilot's app-level skill loader:

```yaml
instructions: |
  This repo contains agent skills under skills/.
  When reviewing a PR, read skills/pr-review/SKILL.md first.
  When debugging, read skills/debug/SKILL.md first.
  When preparing for a system design interview, read skills/system-design/SKILL.md first.
```

The Copilot app may load the skills automatically on every new session; verify behavior in your version and treat this as optional. All other routes (drop-in `AGENTS.md`, one-line prompt) work without it.

### Existing .github/github-app.yml

If the file already exists, simply update the `instructions:` block (it is cumulative with global instructions).

```yaml
instructions: |
  This repo contains agent skills under skills/.
  When reviewing a PR, read skills/pr-review/SKILL.md first.
  When debugging, read skills/debug/SKILL.md first.
  When preparing for a system design interview, read skills/system-design/SKILL.md first.
```

### How it actually works

When you run `npx skills add .` or ask an agent to load a skill, the CLI / agent reads the `instructions` block and routes to the correct file. This is how GitHub Copilot, Cursor, Claude Code, and every other agent that respects the Agent Skills standard discovers skills.

### Hardcoded fallback (no config file needed)

Even without the file, the agent can still use any skill with a one-line prompt:

```
Read skills/pr-review/SKILL.md, then review the current diff with it.
```

This works today in Copilot, Cursor, Claude Code, Continue.dev, and any agent that can read local Markdown files.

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
| `debug` | Disciplined debug loop (feedback → hypothesise → fix) |
| `grill` | Relentless interview to stress-test a plan or idea |
| `retro` | Post-session improvements to the agent's environment |
| `product-strategist` | Deciding what to build next, who it is for, or what to cut |
| `founder` | Choosing between bets, setting price, or protecting runway |
| `growth-marketer` | Positioning, launch plans, or acquisition experiments |
| `ux-researcher` | Planning interviews or usability tests, or synthesising findings |
| `ux-designer` | Shaping an interaction, screen, or user flow into a buildable spec |
| `engineer` | Implementing a scoped feature or fix and proving it works |
| `qa-engineer` | Attacking a change adversarially before calling it done |
| `security-reviewer` | Reviewing auth, secrets, injection, or data exposure |
| `data-analyst` | Defining metrics, writing SQL, or judging an experiment result |
| `critic` | Red-teaming a settled plan or argument before committing |

## Using these in your own repo

1. Install, or copy `skills/` and `AGENTS.md` in.
2. Keep `AGENTS.md` — it's the routing table. Without it the agent won't know the skills exist.
3. Skills are read-only guidance: nothing here executes code, and no skill requires network access.

## Philosophy

- **One idea per file.** No fluff.
- **Process, not prose.** Every skill is a workflow with steps, gates, and exit criteria.
- **Anti-rationalization.** Each skill lists the excuses agents use to skip steps, with rebuttals.
- **Verification is non-negotiable.** "Seems right" is never sufficient.

## Contributing

Every skill must include Overview, When to Use, Process, Rationalizations, Red Flags, and Verification, in that order. If a `SKILL.md` exceeds ~200 lines, split it. Prefer deletion over addition: a skill that removes complexity beats one that adds it. No skill merges without a Verification section.

### Adding a new skill

1. Create `skills/<name>/SKILL.md` with YAML frontmatter `name` and `description`.
2. Include the six required sections in order. Keep descriptions actionable (trigger phrases).
3. Add a routing line to `AGENTS.md` and a row to the README skill table.
4. If you ship a companion file (like `skills/system-design/canvas.md`), mention it in README and AGENTS.
5. Add or update calibration cases in `tests/` (currently `tests/pr-review.md`).

### Validating changes

There is no automated CI yet. Check by hand: frontmatter present, all six headings present in order, line count under ~200, no secrets (scan tracked files). Tighten YAML with `python -c` or a YAML linter if you edit frontmatter.

Calibration cases live in `tests/pr-review.md`. Run them manually:
```bash
python run_tests.py
```
Then load `skills/pr-review/SKILL.md` in your AI agent and present each test case diff. Record results in `TEST_RESULTS.md`.

## Third-party skills

`skills-lock.json` and any skill it references are local install state, not part of this repo. They're gitignored so consumers don't inherit unrelated skills. Third-party skills keep their own licenses — this repo's MIT covers only the skills listed above.

## License

MIT
