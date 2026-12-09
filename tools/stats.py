#!/usr/bin/env python3
"""Aggregate BREVE usage in local Claude Code transcripts. Prints counts only, never message contents."""
import collections, glob, json, os, re, sys

PATHS = [os.path.expanduser("~/.claude/projects/**/*.jsonl"),
         os.path.expanduser("~/Library/Application Support/orca/claude-profiles/*/home/projects/**/*.jsonl")]
CODE = re.compile(r"^(done|OK|PART|error|ERR|BLK|WIP|OBJ|ASK|HAND|NOOP|ACK)[ \t]")
B2 = {"OK": "done", "ERR": "error"}  # B2 codes count as their B3 name
ORDER = re.compile(r"^b[ \t]")


def texts(msg):
    c = msg.get("content")
    if isinstance(c, str):
        yield c
    elif isinstance(c, list):
        for b in c:
            if isinstance(b, dict) and b.get("type") == "text":
                yield b.get("text", "")


def collect(patterns):
    c = {"orders": 0, "replies": collections.Counter(), "breve_len": 0, "plain_n": 0, "plain_len": 0, "files": 0}
    for pat in patterns:
        for p in glob.glob(pat, recursive=True):
            c["files"] += 1
            with open(p, errors="replace") as f:
                for ln in f:
                    try:
                        d = json.loads(ln)
                        role, msg = d["type"], d["message"]
                    except (ValueError, KeyError, TypeError):
                        continue
                    for t in texts(msg):
                        t = t.strip()
                        if role == "user" and ORDER.match(t):
                            c["orders"] += 1
                        elif role == "assistant" and t:
                            m = CODE.match(t)
                            if m and " | " in t.split("\n")[0]:
                                c["replies"][B2.get(m.group(1), m.group(1))] += 1
                                c["breve_len"] += len(t)
                            else:
                                c["plain_n"] += 1
                                c["plain_len"] += len(t)
    return c


def summary(c):
    n = sum(c["replies"].values())
    pct = lambda k: f"{100 * c['replies'][k] / n:.0f}%" if n else "n/a"
    avg = lambda a, b: f"{a / b:.0f}" if b else "n/a"
    return "\n".join([f"Transcript files scanned: {c['files']}", f"BREVE messages: {c['orders'] + n} (orders {c['orders']}, replies {n})",
                      f"ASK: {pct('ASK')} | error: {pct('error')} | PART: {pct('PART')} (share of BREVE replies)",
                      f"Average reply length (chars): BREVE {avg(c['breve_len'], n)} vs non-BREVE {avg(c['plain_len'], c['plain_n'])} ({c['plain_n']} non-BREVE text replies)"])


if __name__ == "__main__":
    print(summary(collect(PATHS)))
