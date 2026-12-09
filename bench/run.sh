#!/usr/bin/env bash
# Run the benchmark (about 102 haiku calls) and write bench/RESULTS.md. `bench/run.sh --report` only rebuilds the report.
exec python3 "$(dirname "$0")/run.py" "$@"
