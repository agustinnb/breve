#!/usr/bin/env python3
"""Token cost of each verb/code/field/symbol of core.md, measured in batched lines (bisection). Writes bench/wordcost.md."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cl import count

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
GROUPS = {
    "verb": "fix add chg rm mv rf test run dep rev find read sum res plan cmt pr cln undo st stop go no exp".split(),
    "code": "OK PART ERR BLK WIP OBJ ASK HAND".split(),
    "field": "f: ver: conf: cost: diff: learn: id: nx: why: at: e: rec: done: left: ctx:".split(),
    "symbol": "! ~ ? ^ @ # > % .. _ ;ok ;err *3 t:10m $:2 tok:50k v0 v1 v2 v3".split(),
}
# cheaper alternatives to try for any item that costs >1 token
ALT = {"fix": ["bug", "patch"], "chg": ["change", "edit"], "rm": ["delete", "del"], "mv": ["move"], "rf": ["refactor"],
       "dep": ["deploy", "ship"], "rev": ["review"], "sum": ["summary"], "plan": ["design"], "cmt": ["commit"],
       "cln": ["clean"], "undo": ["revert"], "stop": ["halt"], "exp": ["expand"], "OK": ["ok", "done"],
       "ERR": ["error", "fail"], "BLK": ["blocked"], "ASK": ["ask"], "HAND": ["handoff"], "WIP": ["busy"],
       "ver:": ["check:"], "nx:": ["next:"], "ctx:": ["context:"], "rec:": ["pick:"], "conf:": ["sure:"],
       "t:10m": ["10m"], "tok:50k": ["50k"], "$:2": ["$2"], ";ok": ["then"]}
BATCH = 8
CACHE = os.path.join(ROOT, "bench", "wordcost.json")
cost = json.load(open(CACHE)) if os.path.exists(CACHE) else {}


def measure(items):
    if len(items) == 1:
        cost[items[0]] = count(items[0]); return
    n = count(" ".join(items))
    if n <= len(items):
        for i in items: cost[i] = 1
        return
    h = len(items) // 2
    measure(items[:h]); measure(items[h:])


def main():
    if not cost:
        for items in GROUPS.values():
            for i in range(0, len(items), BATCH):
                measure(items[i:i + BATCH])
        json.dump(cost, open(CACHE, "w"), indent=1)
    wanted = sorted({a for k in cost if cost[k] > 1 for a in ALT.get(k, [])})
    alt = {}
    for i in range(0, len(wanted), 6):  # a batch of n items costing n tokens means all cost 1; else count one by one
        b = wanted[i:i + 6]
        if count(" ".join(b)) <= len(b):
            alt.update({a: 1 for a in b})
        else:
            alt.update({a: count(a) for a in b})
    rows = ["| kind | item | tokens |", "|---|---|---|"]
    for kind, items in GROUPS.items():
        rows += [f"| {kind} | `{i}` | {cost[i]} |" for i in items]
    cand = ["| item | tokens | alternative | alt tokens |", "|---|---|---|---|"]
    for k, c in cost.items():
        if c > 1:
            for a in ALT.get(k, []):
                if alt[a] < c:
                    cand.append(f"| `{k}` | {c} | `{a}` | {alt[a]} |")
    multi = [f"`{k}` ({c})" for k, c in cost.items() if c > 1]
    out = ("# Word cost (haiku tokenizer, measured in context)\n\n"
           "Method: items joined by spaces in one system prompt, tokens = input tokens minus a 1-token baseline; "
           "batches of 8, split in halves when a batch costs more than one token per item. "
           "Boundary merges can shift a count by 1. Spec is not edited; this is only a list.\n\n"
           + "\n".join(rows) + "\n\n## Items above 1 token\n\n" + (", ".join(multi) or "none")
           + "\n\n## Candidates with a cheaper alternative\n\n"
           + ("\n".join(cand) if len(cand) > 2 else "none found among the alternatives tried") + "\n")
    open(os.path.join(ROOT, "bench", "wordcost.md"), "w").write(out)
    print(out)


main()
