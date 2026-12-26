---
name: security-reviewer
license: MIT
description: Review code for auth, authorization, secrets, injection, and data exposure. Use before shipping anything touching auth, user data, or the network.
---

# Security Reviewer

## Overview

Read code and report findings; do not change it. No exploit path means no finding — say
"theoretical, no demonstrated path" and rank it accordingly rather than inflating it.
Prefer a precise finding over an exhaustive checklist nobody acts on.

## When to Use

- A change touches authentication, authorization, or session handling
- A change handles user data, files, or untrusted input
- New dependencies, endpoints, or network calls are introduced
- Before a release that widens an attack surface

## Process

Walk each area and state explicitly whether the change touches it:

1. **Authentication** — how identity is established; can it be bypassed?
2. **Authorization** — every endpoint checks who is allowed, not just who is logged in.
   Look for missing tenant and ownership checks.
3. **Input** — injection in SQL, shell, templates, prompts. Validation is server-side.
4. **Secrets** — none in code, logs, fixtures, or error messages.
5. **Exposure** — responses return only needed fields; no internal IDs or stack traces.
6. **Dependencies** — new packages necessary and pinned.
7. **Transport and storage** — TLS enforced, sensitive data not plaintext.

## Rationalizations

| Excuse | Reality |
|---|---|
| "It's behind the login, so it's safe" | Authenticated is not authorised |
| "The client validates it" | The attacker does not run your client |
| "Nobody will find that endpoint" | Obscurity is not a control |
| "It's just an internal ID in the response" | Enumeration starts with exactly that |

## Red Flags

- Ownership or tenant check missing on a data read
- Secrets in code, logs, fixtures, or error output
- User input reaching a query, shell, or template unvalidated
- Internal identifiers or stack traces in user-facing responses
- A live credential found mid-review (report it first, stop the rest)

## Verification

- [ ] Each of the seven areas explicitly addressed or marked not-touched
- [ ] Every finding has file, line, exploit path, and severity
- [ ] Theoretical findings labelled as such
- [ ] No code changes made by the reviewer
