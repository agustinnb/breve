#!/usr/bin/env python3
"""Comprehension gate: haiku + core.md restates each BREVE order (bench tasks + held-out); a sonnet judge compares to the
intended meaning in batches of 10. Output: bench/gate_run<N>.json. A human reads every 'no'. usage: comprehension.py <N>"""
import json, os, re, sys
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
from cl import call

CORE = open(os.path.join(HERE, "..", "core.md")).read()
ITEMS = [dict(t, set="bench") for t in json.load(open(os.path.join(HERE, "tasks.json")))] + \
        [dict(t, set="heldout") for t in json.load(open(os.path.join(HERE, "heldout.json")))]
RUBRIC = ("You are a fair judge. For each numbered pair, A is the intended task and B is a restatement. Answer yes if B asks for "
          "the same action, the same object, the same constraints (must, avoid, verify-with, limits such as tries, time, budget, "
          "reply length, read-only, dry run, priority) and the same safety conditions, with no constraint dropped, changed or "
          "invented. Different wording, order or extra explanation is fine. Otherwise answer no. "
          "Reply with exactly one line per pair: `<n>: yes` or `<n>: no - <reason in 12 words>`.")


def restate(t):
    return call(CORE, "Restate this order in plain English, nothing else. Spell out what every code and symbol means.\n" + t["breve"], "gate-restate")[0].strip()


def main(n, only=None):
    global ITEMS
    if only:  # partial run: held-out set plus the listed bench ids
        ITEMS = [t for t in ITEMS if t['set'] == 'heldout' or str(t['id']) in only.split(',')]
    with ThreadPoolExecutor(4) as ex:
        for t, r in zip(ITEMS, ex.map(restate, ITEMS)):
            t["restated"] = r
    for i in range(0, len(ITEMS), 10):
        batch = ITEMS[i:i + 10]
        msg = "\n\n".join(f"{k + 1}.\nA: {t['en']}\nB: {t['restated']}" for k, t in enumerate(batch))
        verdicts = call(RUBRIC, msg, "gate-judge", model="sonnet")[0]
        for k, t in enumerate(batch):
            m = re.search(rf"^{k + 1}:\s*(yes|no)\b[ -]*(.*)$", verdicts, re.M | re.I)
            t["judge"], t["why"] = (m.group(1).lower(), m.group(2).strip()) if m else ("no", "unparsed judge line")
    json.dump(ITEMS, open(os.path.join(HERE, f"gate_run{n}.json"), "w"), indent=1, ensure_ascii=False)
    for t in ITEMS:
        print(f"{t['id']:>3} {t['judge']:>3} | {t['breve'][:60]!r} -> {t['restated'][:110]!r}" + ("" if t["judge"] == "yes" else f"  [{t['why']}]"))
    print("judge yes:", sum(t["judge"] == "yes" for t in ITEMS), "/", len(ITEMS))


main(*sys.argv[1:3])
