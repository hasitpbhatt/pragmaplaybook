#!/usr/bin/env bash
# Install pragmaplaybook skills globally for common AI tools.
#
# Links (never copies) this repo's skills/ directory into each tool's global
# skill location, and AGENTS.md as the router where the tool reads one.
# Existing files/directories at a target are moved to a timestamped
# `.pragmaplaybook-backup-*` sibling first -- nothing is silently overwritten.
# ~/.claude/CLAUDE.md is never overwritten: if it does not exist it is created
# containing only `@AGENTS.md`; if it already exists you are told to add that
# import yourself.
#
# Usage:
#   scripts/install.sh [--dry-run]
#   scripts/install.sh --uninstall   # removes only links that point at this repo
set -euo pipefail

REPO_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILLS="$REPO_DIR/skills"
ROUTER="$REPO_DIR/AGENTS.md"
DRY_RUN=0
UNINSTALL=0

usage() {
  echo "Usage: scripts/install.sh [--dry-run | --uninstall]"
}

for arg in "$@"; do
  case "$arg" in
    --dry-run) DRY_RUN=1 ;;
    --uninstall) UNINSTALL=1 ;;
    -h | --help) usage; exit 0 ;;
    *) echo "unknown argument: $arg" >&2; usage >&2; exit 2 ;;
  esac
done

if [ ! -d "$SKILLS" ] || [ ! -f "$ROUTER" ]; then
  echo "error: skills/ or AGENTS.md not found under $REPO_DIR" >&2
  exit 1
fi
if ! command -v ln >/dev/null 2>&1; then
  echo "error: 'ln' is required but not found" >&2
  exit 1
fi

# run <cmd...> executes cmd, or just prints it under --dry-run.
run() {
  if [ "$DRY_RUN" -eq 1 ]; then
    echo "[dry-run] $*"
  else
    "$@"
  fi
}

link() { # link <source> <linkpath>
  local src="$1" dst="$2"
  if [ "$UNINSTALL" -eq 1 ]; then
    if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then
      run rm "$dst"
      echo "removed $dst"
    elif [ -e "$dst" ] || [ -L "$dst" ]; then
      echo "left alone (not a symlink to this repo): $dst"
    fi
    return 0
  fi
  if [ -L "$dst" ] && [ "$(readlink "$dst")" = "$src" ]; then
    echo "already linked: $dst"
    return 0
  fi
  if [ -e "$dst" ] || [ -L "$dst" ]; then
    local backup="$dst.pragmaplaybook-backup-$(date +%Y%m%d%H%M%S)"
    echo "existing $dst -> backing up to $backup"
    run mv "$dst" "$backup"
  fi
  run mkdir -p "$(dirname "$dst")"
  run ln -sfn "$src" "$dst"
  if [ "$DRY_RUN" -eq 0 ]; then
    echo "linked $dst -> $src"
  fi
}

claude_import() { # creates ~/.claude/CLAUDE.md containing only `@AGENTS.md`, if absent
  local dst="$HOME/.claude/CLAUDE.md"
  if [ "$UNINSTALL" -eq 1 ]; then
    if [ -f "$dst" ] && [ "$(cat "$dst")" = "@AGENTS.md" ]; then
      run rm "$dst"
      echo "removed $dst"
    elif [ -e "$dst" ]; then
      echo "left alone (your CLAUDE.md): $dst"
    fi
    return 0
  fi
  if [ -e "$dst" ]; then
    echo "kept existing $dst -- add a line '@AGENTS.md' yourself if you want the router imported"
  else
    run mkdir -p "$(dirname "$dst")"
    if [ "$DRY_RUN" -eq 1 ]; then
      echo "[dry-run] write @AGENTS.md to $dst"
    else
      printf '@AGENTS.md\n' >"$dst"
      echo "created $dst"
    fi
  fi
}

link "$SKILLS" "$HOME/.agents/skills"
link "$SKILLS" "$HOME/.claude/skills"
link "$ROUTER" "$HOME/.claude/AGENTS.md"
claude_import
link "$SKILLS" "$HOME/.copilot/skills"
mkdir -p "$HOME/.config/opencode"
link "$SKILLS" "$HOME/.config/opencode/skills"
link "$ROUTER" "$HOME/.config/opencode/AGENTS.md"

if [ "$DRY_RUN" -eq 1 ]; then
  echo "Dry run complete -- nothing was changed."
elif [ "$UNINSTALL" -eq 1 ]; then
  echo "Done. Removed symlinks pointing at $REPO_DIR (backups, if any, were left in place)."
else
  echo "Done. Skills from $REPO_DIR are now available globally."
  echo "Undo with: scripts/install.sh --uninstall"
fi
