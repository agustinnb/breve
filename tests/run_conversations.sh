#!/usr/bin/env bash
# Behaviour tests with haiku (4 calls). Not run in CI.
exec python3 "$(dirname "$0")/run_conversations.py"
