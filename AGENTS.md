# AGENTS.md

This repository contains agent skills for interviews, PR reviews, learning, incident response, debugging, TDD, planning, and retrospectives.
When reviewing a PR, load `skills/pr-review/SKILL.md`.
When preparing for a system design interview, load `skills/system-design/SKILL.md` (plus its companion `skills/system-design/canvas.md`).
When preparing for a coding/behavioral interview, load `skills/coding-interview/SKILL.md`.
When turning notes into durable knowledge, load `skills/learning/SKILL.md`.
When responding to a production incident, load `skills/incident-response/SKILL.md`.
When planning multi-session work, load `skills/wayfinder/SKILL.md`.
When building a feature test-first, load `skills/tdd/SKILL.md`.
When debugging a hard bug, load `skills/debug/SKILL.md`.
When stress-testing a plan or design, load `skills/grill/SKILL.md`.
After a coding session, run a retro with `skills/retro/SKILL.md`.

## Role skills

Product roles, for deciding what to build and who for:

- Deciding what to build next, or what to cut: `skills/product-strategist/SKILL.md`.
- Choosing between bets, pricing, or protecting runway: `skills/founder/SKILL.md`.
- Going to market, positioning, or picking a channel: `skills/growth-marketer/SKILL.md`.

Research and design:

- What users actually do, or synthesizing findings: `skills/ux-researcher/SKILL.md`.
- Flows, screens, and interface specs: `skills/ux-designer/SKILL.md`.

Delivery and scrutiny:

- Implementing a scoped change: `skills/engineer/SKILL.md`.
- Attacking a change before calling it done: `skills/qa-engineer/SKILL.md`.
- Auth, secrets, injection, or data exposure: `skills/security-reviewer/SKILL.md`.
- Metric definitions, SQL, or judging an experiment: `skills/data-analyst/SKILL.md`.
- Red-teaming a plan or argument for its weakest link: `skills/critic/SKILL.md`.

Prefer a role skill over improvising when the task is clearly in its lane: it carries
the method, the rationalizations to reject, and the verification checklist.

## When skills overlap

Load the skill whose trigger matches the *activity*, not the topic, and compose in
this order when several apply:

- **grill vs critic**: grill interviews the decision-maker until every branch is
  resolved; critic (solo, agent-run) red-teams a settled plan for its weakest link.
- **engineer + tdd**: engineer is the default for a scoped change; add tdd when the
  work is test-first at agreed seams (tdd governs the loop, engineer the change).
- **engineer then pr-review / qa-engineer**: after implementing, run pr-review to
  gate the merge; use qa-engineer instead when the job is to attack a running
  change for failure modes before calling it done.
- **debug vs incident-response**: incident-response for a live production incident
  (mitigate first); debug for a hard bug or regression once service is stable.
- **product-strategist, founder, growth-marketer, ux-researcher, ux-designer,
  data-analyst**: deciding skills; hand their output to engineer to build.

## Rules

- Every skill must be concise. If a SKILL.md exceeds ~200 lines, split it.
- Every skill must include these six sections in this order: Overview, When to Use, Process, Rationalizations, Red Flags, Verification.
- Those six must be the only `##` headings, in that order; put subsections under Process as `###`. `scripts/validate.py` enforces all of the above.
- No skill may be merged without a verification section.
- Prefer deletion over addition. A skill that removes complexity beats one that adds it.
