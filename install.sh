#!/usr/bin/env bash
# Install BREVE for Claude Code. Idempotent.
# Usage: ./install.sh [--skill] [--module <name>]...   (HOME is respected; run from a checkout)
set -euo pipefail
src="$(cd "$(dirname "$0")" && pwd)"
dst="$HOME/.claude"
skill=0; modules=()
while [ $# -gt 0 ]; do
  case "$1" in
    --skill) skill=1 ;;
    --module) shift; [ $# -gt 0 ] || { echo "--module needs a name" >&2; exit 1; }; modules+=("$1") ;;
    *) echo "usage: install.sh [--skill] [--module <name>]..." >&2; exit 1 ;;
  esac
  shift
done

import_line() {  # add an import line to CLAUDE.md once
  touch "$dst/CLAUDE.md"
  grep -qxF "$1" "$dst/CLAUDE.md" || printf '\n%s\n' "$1" >> "$dst/CLAUDE.md"
}

for m in ${modules[@]+"${modules[@]}"}; do
  [ -f "$src/modules/$m.md" ] || { echo "no such module: $m" >&2; exit 1; }
done
mkdir -p "$dst"
cp "$src/core.md" "$dst/breve.md"
import_line "@~/.claude/breve.md"
if [ "$skill" = 1 ]; then
  mkdir -p "$dst/skills/b"
  cp "$src/skill/b/SKILL.md" "$src/BREVE.md" "$dst/skills/b/"
fi
for m in ${modules[@]+"${modules[@]}"}; do
  mkdir -p "$dst/breve/modules"
  cp "$src/modules/$m.md" "$dst/breve/modules/$m.md"
  import_line "@~/.claude/breve/modules/$m.md"
done
echo "BREVE installed in $dst"
