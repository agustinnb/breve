#!/usr/bin/env python3
"""BREVE B3 benchmark. Order tokens: all 20 tasks, one batched count per format (natural EN, BREVE B3, JSON, YAML).
Reply tokens: haiku writes its report from a per-task fake outcome, natural EN vs BREVE (core.md), on a subset of tasks.
Results: bench/results.json (resumable), report: bench/RESULTS.md. `run.py --report` rebuilds the report only."""
import json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "tools"))
sys.path.insert(0, HERE)
from formats import parse, to_json, to_yaml

CORE = open(os.path.join(HERE, "..", "core.md")).read()
NATURAL = "You are a coding agent. Report the result of the task to the user."
TASKS = json.load(open(os.path.join(HERE, "tasks.json")))
SUBSET = [1, 2, 4, 5, 6, 8, 10, 12, 14, 16, 18, 20]  # budget: 2 calls per task
RES = os.path.join(HERE, "results.json")
res = json.load(open(RES)) if os.path.exists(RES) else {}
TEXTS = {"natural EN": [t["en"] for t in TASKS], "BREVE B3": [t["breve"] for t in TASKS],
         "JSON": [to_json(parse(t["breve"])) for t in TASKS], "YAML": [to_yaml(parse(t["breve"])) for t in TASKS]}


def cell(key, fn):
    if key not in res:
        res[key] = fn()
        json.dump(res, open(RES, "w"), indent=1, ensure_ascii=False)


def run():
    from cl import call, count
    for name, texts in TEXTS.items():
        cell("order_" + name, lambda texts=texts: count("\n".join(texts), as_system=False))
    for i in SUBSET:
        t = next(x for x in TASKS if x["id"] == i)
        msg = lambda order: f"ORDER: {order}\nOUTCOME (already happened): {t['outcome']}\nWrite your report now."
        cell(f"reply_{i}_en", lambda: call(NATURAL, msg(t["en"]), "bench-reply-en")[2])
        cell(f"reply_{i}_breve", lambda: call(CORE, msg(t["breve"]), "bench-reply-b3")[2])


def report():
    o = {k: res["order_" + k] for k in TEXTS}
    en = sum(res[f"reply_{i}_en"] for i in SUBSET); br = sum(res[f"reply_{i}_breve"] for i in SUBSET)
    sub = lambda kind: sum(res[f"reply_{i}_{kind}"] for i in SUBSET)
    pct = lambda a, b: f"{100 * (a - b) / a:.0f}%"
    b2 = json.load(open(os.path.join(HERE, "results_b2.json")))
    b2_orders = {"es": 670, "en": 479, "breve": 274}
    rows = ["| id | cat | reply natural EN | reply BREVE B3 |", "|---|---|---|---|"]
    rows += [f"| {i} | {next(t['cat'] for t in TASKS if t['id'] == i)} | {res[f'reply_{i}_en']} | {res[f'reply_{i}_breve']} |" for i in SUBSET]
    rows.append(f"| | **total ({len(SUBSET)} tasks)** | {en} | {br} |")
    out = f"""# BREVE benchmark results (B3, with B2 for comparison)

Tokens come from `claude -p` haiku usage (no API key): haiku-tokenizer counts, not other models'.

## Orders, 20 tasks (tokens of all 20 orders together, minus a 1-token baseline)

| format | tokens | vs natural EN |
|---|---|---|
| natural English | {o['natural EN']} | 0% |
| JSON (compact, from the BREVE order) | {o['JSON']} | {pct(o['natural EN'], o['JSON'])} saved |
| YAML (block style, from the BREVE order) | {o['YAML']} | {pct(o['natural EN'], o['YAML'])} saved |
| **BREVE B3** | {o['BREVE B3']} | {pct(o['natural EN'], o['BREVE B3'])} saved |

B2 measured earlier on the same 20 tasks (old order wording, `chg`/`;ok` etc.): natural EN {b2_orders['en']}, BREVE B2 {b2_orders['breve']}, Spanish {b2_orders['es']}. B3 words (`change`, `then`, `done`) are common words but this tokenizer still splits some short ones, so B3 orders are {'longer' if o['BREVE B3'] > b2_orders['breve'] else 'not longer'} than B2 ({o['BREVE B3']} vs {b2_orders['breve']}); some B3 orders also changed to carry the full meaning (tasks 10, 18, 20), so this is indicative only.

## Replies (subset of {len(SUBSET)} tasks, output tokens, per-category fake outcome in `tasks.json`)

{chr(10).join(rows)}

BREVE B3 replies are {abs(round(100 * (en - br) / en))}% {'shorter' if br < en else 'LONGER'} than natural English replies on this subset. Output token counts include whatever hidden reasoning haiku spends (the usage field does not separate it), so one-line replies show hundreds of tokens; read the reply columns as noisy, not as reply length.

## Order + reply, subset

Orders for the subset are not measured separately (batched); using the 20-task order totals scaled by {len(SUBSET)}/20: natural EN about {o['natural EN'] * len(SUBSET) // 20} + {en} = {o['natural EN'] * len(SUBSET) // 20 + en}; BREVE B3 about {o['BREVE B3'] * len(SUBSET) // 20} + {br} = {o['BREVE B3'] * len(SUBSET) // 20 + br}.

## B2 results (previous run, kept for the record)

B2, 20 tasks, one fixed outcome for all tasks (`done: changed app/auth.ts line 42, tests 118/118 pass`): replies natural EN 8,788, BREVE 9,976 tokens (BREVE 14% longer). That outcome did not fit most tasks, so haiku sometimes answered OBJ/PART; B3 uses a per-category outcome, so the two reply columns are NOT comparable. Raw B2 data: `results_b2.json`. B2 comprehension (haiku judge): 9/20.

## Comprehension and behaviour gate (B3)

{open(os.path.join(HERE, "gate.md")).read()}

## Caveats

- Haiku only; other models may differ. One run per cell, no repeats; small n.
- Replies were measured on {len(SUBSET)} of 20 tasks only, because of the 250-call budget.
- The natural baseline has no brevity instruction; a natural prompt saying "answer in one line" would narrow the gap, not measured.
- core.md costs input tokens every session (cached after the first turn); break-even needs several tasks per session.
- Local transcripts held 0 BREVE messages when `tools/stats.py` ran (counts only, see `stats.txt`).
"""
    open(os.path.join(HERE, "RESULTS.md"), "w").write(out)
    print(out)


if __name__ == "__main__":
    if "--report" not in sys.argv:
        run()
    report()
