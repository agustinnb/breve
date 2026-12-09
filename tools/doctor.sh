#!/usr/bin/env bash
# Check a BREVE install: file present, import line in CLAUDE.md, version line current. Exit 1 on any failure.
dst="$HOME/.claude"
src="$(cd "$(dirname "$0")/.." && pwd)"
want="$(head -1 "$src/core.md")"
fail=0
ok()  { echo "ok    $1"; }
bad() { echo "FAIL  $1"; fail=1; }

if [ -f "$dst/breve.md" ]; then ok "breve.md present"; else bad "breve.md missing (run install.sh)"; fi
if grep -qxF "@~/.claude/breve.md" "$dst/CLAUDE.md" 2>/dev/null; then ok "import line in CLAUDE.md"; else bad "import line missing in CLAUDE.md"; fi
if [ -f "$dst/breve.md" ]; then
  have="$(head -1 "$dst/breve.md")"
  if [ "$have" = "$want" ]; then ok "version line: $have"; else bad "version line is '$have', expected '$want'"; fi
  cmp -s "$dst/breve.md" "$src/core.md" || echo "note  installed core differs from this checkout"
fi
grep -o '^@~/.claude/breve/modules/[a-z-]*\.md' "$dst/CLAUDE.md" 2>/dev/null | while read -r l; do
  [ -f "${l/#@~/$HOME}" ] || { echo "FAIL  module file missing: $l"; exit 1; }
done || fail=1
exit $fail
