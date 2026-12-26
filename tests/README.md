# Calibration tests

Calibration cases probe the one rule a skill depends on most: feed a reviewer
(a person, or a model with the skill loaded) a small input, then compare the
result against the case's `Must` / `Must not` criteria.

## Running

```bash
python3 run_tests.py            # checks cases are parseable and state criteria
python3 scripts/validate.py     # checks case count, criteria, diff blocks, and repo structure
```

`run_tests.py` does not run a reviewer. To execute the cases for real: load
`skills/pr-review/SKILL.md` in an agent, present each case from
`tests/pr-review.md`, compare verdict/findings with `Must` / `Must not`, and
record precision, recall, severity accuracy, and noise. `TEST_RESULTS.md` is
the historical record of the 2026-11-24 run (6/6, single Copilot reviewer).

When you edit the `pr-review` skill, re-run its cases and update the record.

## Adding a case for a new skill

1. Create `tests/<skill>.md` with one small, realistic input per rule the skill
   depends on (a diff, a prompt, a transcript fragment), each in its own
   `## N. Title` section with a diff or input block.
2. State `- Must:` (what a correct run produces) and `- Must not:` (the
   characteristic failure: a false alarm, a skipped gate, an unverified claim).
3. Execute the cases against a skill-loaded reviewer and record the outcome
   the same way `TEST_RESULTS.md` does.

Only `pr-review` has cases today; the other 19 skills are covered structurally
by `scripts/validate.py` but have no calibration cases yet. New skills must
ship with cases; backfilling the rest is tracked in `AUDIT.md` (finding Q-1).
