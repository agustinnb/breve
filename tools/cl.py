#!/usr/bin/env python3
"""Shared haiku caller + token counter (no API key: reads usage from `claude -p`). cl.py count <file|->"""
import json, os, subprocess, sys, time

FLAGS = ["--output-format", "json", "--tools", "", "--strict-mcp-config",
         "--setting-sources", "", "--disable-slash-commands", "--no-session-persistence"]


LOG = os.environ.get("BREVE_CALLS_LOG", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "bench", "calls.log"))


def call(system, msg, tag="", model="haiku"):
    """-> (text, input_tokens, output_tokens). Every call is logged in bench/calls.log (override: BREVE_CALLS_LOG)."""
    r = subprocess.run(["claude", "-p", *FLAGS, "--model", model, "--system-prompt", system, msg], cwd="/",
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=180)
    with open(LOG, "a") as f:  # exact call log, written before parsing so failed calls count too
        f.write(f"{time.strftime('%F %T')} {tag or '-'}\n")
    d = json.loads(r.stdout)
    u = d["usage"]
    return d["result"], u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"], u["output_tokens"]


_base = {}


def count(text, as_system=True):
    """Tokens of text = input tokens(text) - input tokens("x") + 1."""
    if "b" not in _base:
        _base["b"] = call("x", "hi")[1]
    _, n, _ = call(text, "hi") if as_system else call("x", text)
    return n - _base["b"] + 1


if __name__ == "__main__" and sys.argv[1:2] == ["count"]:
    srcs = sys.argv[2:] or ["-"]
    for src in srcs:  # one baseline call for all files
        n = count(sys.stdin.read() if src == "-" else open(src).read())
        print(n if len(srcs) == 1 else f"{src}: {n}")
