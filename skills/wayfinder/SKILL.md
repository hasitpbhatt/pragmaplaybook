---
name: wayfinder
license: MIT
description: Plan a huge chunk of work (more than one agent session can hold) as a shared map of decision tickets on your issue tracker, and resolve them one at a time until the way to the destination is clear. Use when a loose idea is too big for one session and wrapped in fog.
---

# Wayfinder

## Overview

Wayfinding is about finding that way, not charging at the destination. This skill charts the way as a **shared map** on the repo's issue tracker, then works its **decision tickets** (questions whose resolution is a decision, not slices of a build to execute) one at a time until the route is clear.

## When to Use

When a loose idea is too big for one agent session and wrapped in fog. Use when planning large work that needs a shared map of decision tickets.

## Process

### Plan, don't do

Wayfinder is **planning** by default: each ticket resolves a decision, and the map is done when the way is clear, with nothing left to decide before someone goes and does the thing.

### Refer by name

Every map and ticket is an issue, so it has a **name**: its title. In everything the human reads, refer to it by that name, never by a bare id, number, or slug.

### The Map

The map is a single issue on this repo's issue tracker, labelled `wayfinder:map`, the canonical artifact. Its body is the whole route at a glance:

```
Destination: <one line: what "arrived" looks like>
Decisions so far: <linked ticket names, newest last>
Open tickets: <linked ticket names>
Fog: <areas not yet charted, one line each>
Out of scope: <linked names that will not be wayfound>
```

Update the map whenever a ticket resolves: link the decision, shrink the fog, never restate the ticket body.

### Tickets

Each ticket is a **child issue** of the map, labelled `wayfinder:ticket`; the tracker's issue id is its identity. Its body is the question, in this shape:

```
Question: <the decision to make, as a question>
Context: <why it blocks the route; links to evidence>
Answer: <filled in only when resolved, with the decision taken>
```

A ticket is **blocked** while another open ticket must be answered first; blocked tickets are not in the frontier. The **frontier** is every unblocked, unclaimed ticket: the work you may pick up now. Claim a frontier ticket (assign yourself) before starting it, and resolve it by writing the Answer, closing it, and updating the map.

### Fog of war

The map is _deliberately_ incomplete: don't chart what you can't yet see. Fog is a question that is not yet well-formed enough to ticket. Leave it on the map as one fog line; convert it into a ticket only when you can state its Question and what Context it needs. Charting guesses as tickets creates work that looks decided and is not.

### Out of scope

Fog only ever gathers _toward_ the destination: areas beyond it are out of scope by definition, not unresolved. Record explicitly rejected directions under Out of scope on the map (linked by name) so a later session does not re-wayfind them.

### Invocation

Two modes:

- **Chart**: the user names a loose idea. Create the map, seed the first frontier tickets, leave the rest as fog, and stop.
- **Resolve**: resume from the map. Pick one frontier ticket, claim it, resolve that one decision, update the map, and stop.

Either way, **never resolve more than one (non-research) ticket per session**: a resolved decision changes the frontier, and batching decisions hides that. Exact commands depend on the issue tracker; this skill assumes issue-based tracking with labels (e.g., GitHub Issues). On GitHub, for example (adapt names, never bare numbers, in anything a human reads):

```
gh issue create --title "<destination>" --label wayfinder:map
gh issue create --title "<ticket question>" --label wayfinder:ticket
gh issue edit <ticket> --add-assignee @me   # claim a frontier ticket
```

## Rationalizations

| Excuse | Reality |
|---|---|
| Charging at the destination | Wayfinding is about finding the way, not charging |
| Charting everything upfront | The map is deliberately incomplete; leave fog in place |
| Resolving more than one ticket per session | Decisions must be resolved one at a time |

## Red Flags

- Charting everything up front instead of leaving fog
- Resolving more than one ticket per session
- A grilling ticket where the agent answers its own questions
- Restating decisions on the map instead of linking
- Bare ids instead of named links
- Charging at the destination instead of finding the way

## Verification

- [ ] Route to destination is clear with no open tickets
- [ ] All frontier tickets are unblocked and claimed
- [ ] Map shows complete decisions-so-far with no unresolved fog