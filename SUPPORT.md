# Support

## Getting Help

| Channel | Best For |
|---------|----------|
| [GitHub Issues](https://github.com/hasitpbhatt/pragmaplaybook/issues) | Bug reports, skill requests, documentation fixes, questions |
| Email: hasit.p.bhatt@gmail.com | Security concerns only (see [SECURITY.md](SECURITY.md)) — not general support |

## Before You Ask

1. Check existing issues.
2. Read the skill — each `SKILL.md` is self-contained.
3. Try the one-liner: `Load skills/<name>/SKILL.md, then <your task>`.

## Common Questions

### "How do I use a skill?"

Any agent: `Load skills/pr-review/SKILL.md before reviewing this PR.`

Tool-specific loaders (plugin marketplaces, skill directories, `@skill` mentions)
follow each vendor's current documentation and change between versions; the
Markdown structure here follows the open Agent Skills format
(`skills/<name>/SKILL.md` with `name`/`description` frontmatter), which those
loaders discover. If a loader behaves differently than described there, pin
the tool version you tested and open an issue with versions (see below).

### "How do I install globally?"

```bash
bash scripts/install.sh --dry-run   # preview, changes nothing
bash scripts/install.sh             # symlink skills into each tool's global dir
bash scripts/install.sh --uninstall # remove only the symlinks it created
```

The installer backs up anything it would replace and never overwrites an
existing `~/.claude/CLAUDE.md`. Claude Code can also load this repo as a
plugin marketplace (`hasitpbhatt/pragmaplaybook`); see `.claude-plugin/`.

### "Can I modify a skill?"

Yes. Copy `skills/<name>/SKILL.md` to your project and edit.

### "A skill gave bad advice"

Open an issue with: which skill, what you asked, what it said, what you
expected, and your agent/tool version. A reproducible bad output is the most
useful bug report this repo can receive.

### "I want a new skill"

Open an issue describing the job, the trigger phrases, and a calibration case
that would tell a good `SKILL.md` from a bad one (see [tests/README.md](tests/README.md)).

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).
