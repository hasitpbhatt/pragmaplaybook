# Security Policy

## Supported versions

| Version | Supported |
|---------|-----------|
| 1.2.x (latest) | Yes — security fixes land here |
| 1.1.x | Best effort — upgrade to 1.2.x |
| < 1.1.0 | No |

## Reporting a vulnerability

Please do not open a public issue for security vulnerabilities.

Report security concerns privately by email to hasit.p.bhatt@gmail.com with a
description of the issue and impact, steps to reproduce, and any suggested
fix. You will receive an acknowledgment within 7 days.

## Scope

This repository is Markdown skills plus two small stdlib-only Python helpers
(`run_tests.py`, `scripts/validate.py`) and one Bash installer
(`scripts/install.sh`). Skills themselves contain no executable code, make no
network calls, and require no secrets. The most security-relevant surface is
`scripts/install.sh`: it only creates symlinks (and timestamped backups of
anything it replaces) under your home directory, and supports `--dry-run` and
`--uninstall`. Review it before running it, as with any installer.
