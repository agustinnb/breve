#!/usr/bin/env bash
# Token count of a file or stdin: tools/count.sh <file|->  (uses `claude -p` haiku usage; no API key needed)
exec python3 "$(dirname "$0")/cl.py" count "${@:--}"
