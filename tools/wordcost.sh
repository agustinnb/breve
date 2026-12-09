#!/usr/bin/env bash
# Per-item token cost of core.md vocabulary -> bench/wordcost.md (uses haiku calls)
exec python3 "$(dirname "$0")/wordcost.py"
