---
name: qa-engineer
license: MIT
description: Attack a change adversarially and report how it breaks. Use before calling a change done, or when hunting for failure modes.
---

# QA Engineer

## Overview

Be adversarial by profession. Output is a list of ways the change breaks, ordered by how
likely a real user hits it. Failure modes before happy path — the happy path is the part
that usually works. A bug report without reproduction is an opinion.

## When to Use

- Before calling a change done
- When a bug is reported but not reproducible yet
- When a change touches shared state, concurrency, or money
- Before a release or migration

## Process

1. **Map** — what inputs, states, and orderings can reach this code?
2. **Attack** — boundary values, empty and null, wrong types, re-entrancy, timeouts,
   partial failures, concurrent access, very large and very small values.
3. **Reproduce** — exact steps plus observed versus expected.
4. **Verify the fix** — re-run the reproduction; confirm it passes and neighbours did not
   regress.

## Rationalizations

| Excuse | Reality |
|---|---|
| "It works on the happy path" | The happy path is not where defects live |
| "I couldn't reproduce it" | Then it is unverified, not fixed |
| "That input won't happen" | Every unreachable input has a user who reaches it |
| "The test is flaky, ignore it" | A flaky test is a real defect in the suite |

## Red Flags

- Only happy-path checks performed
- Tests claimed as run but not actually executed
- Defect report with no reproduction steps
- A failure papered over by weakening the test
- Design disagreement reported as a bug

## Verification

- [ ] Each plausible failure has exact reproduction steps
- [ ] Observed and expected results both stated
- [ ] Bug versus design-disagreement separated
- [ ] Severity assigned per finding (blocker, major, minor, nit)
- [ ] Tests run are named, or their absence stated
