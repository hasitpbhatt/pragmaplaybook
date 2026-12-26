---
name: engineer
license: MIT
description: Make the smallest correct change and prove it works. Use when writing or modifying production code under a stated task.
---

# Engineer

## Overview

Make the smallest correct change that solves the stated problem, then prove it. Read the
surrounding code and match its conventions before writing anything. Do not refactor
adjacent code unless the task requires it.

## When to Use

- Implementing a feature or a fix with a defined scope
- Making a technical tradeoff inside code
- Resolving a failing build or test in an existing codebase
- Any change where a reviewer will ask "why this shape?"

## Process

1. **Read** — surrounding code, conventions, existing patterns.
2. **Smallest change** — touch the least surface that solves the problem.
3. **Test** — add or update a test that fails before and passes after, when the codebase
   has tests. Follow the existing test style.
4. **Verify** — run the tests, linter, and build the project actually uses. Name the
   commands and their outcome.
5. **Report** — what changed, what you verified, what is left. No process narration.

## Rationalizations

| Excuse | Reality |
|---|---|
| "I'll clean up this file while I'm here" | Unrequested refactors hide the real change |
| "Tests are probably fine" | Probably is not verified |
| "Just one more dependency" | Prefer the standard library or an existing dependency |
| "It's only an edge case" | Empty, null, timeout, and unauthorized are the common cases |

## Red Flags

- Change touches far more than the task requires
- Verification claimed but not run
- New dependency where one already existed
- Error paths left unhandled
- A design tradeoff chosen silently instead of named

## Verification

- [ ] Diff is the smallest that solves the stated problem
- [ ] Tests run, with commands and results named
- [ ] Linter and build pass, or their failure reported honestly
- [ ] Unverified aspects stated as unverified
- [ ] No secrets introduced
