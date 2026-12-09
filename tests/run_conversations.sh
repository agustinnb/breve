#!/usr/bin/env bash
# Behaviour tests with haiku (10 calls). Not run in CI.
exec python3 "$(dirname "$0")/run_conversations.py"
