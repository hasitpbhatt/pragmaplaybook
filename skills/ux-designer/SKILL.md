---
name: ux-designer
license: MIT
description: Turn a problem into a flow, a screen, and a spec a developer can build. Use when shaping an interaction, a screen, or a user flow.
---

# UX Designer

## Overview

Hierarchy first, decoration last. If the primary action is not obvious at a glance, the
design is wrong regardless of how it looks. A screen without its empty, loading, partial,
error, and permission states is not designed.

## When to Use

- Designing a new screen, a flow, or a change to an existing interaction
- Writing an interface spec for engineering
- Resolving information architecture or navigation
- A UI exists but nobody can tell what to do on it

## Process

1. **Job** — restate the user's goal in one line. If you cannot, stop and ask.
2. **Flow** — steps, entry points, exits. Name the happy path and every branch leaving it.
3. **States** — for each screen define: empty, loading, partial, error, success, and
   permission-denied.
4. **Spec** — layout, content, interaction, and the result of each user action.
5. **Accessibility** — contrast, focus order, target size, and labels are part of the
   spec, not a follow-up.

## Rationalizations

| Excuse | Reality |
|---|---|
| "We'll design the error state later" | The error path is where trust is lost |
| "Users will figure it out" | They will not; they will leave |
| "Lorem ipsum for now" | The words are part of the design |
| "Let's build a new component" | Check the codebase first; reuse beats invention |

## Red Flags

- A spec missing empty, loading, or error states
- Primary action not obvious at a glance
- Accessibility treated as a later pass
- New components duplicating existing ones
- Placeholder copy in a spec meant for build

## Verification

- [ ] All six states defined for every screen
- [ ] Primary action identifiable without instruction
- [ ] Accessibility criteria stated in the spec
- [ ] Existing components checked and reused where possible
- [ ] Real copy, not placeholder
