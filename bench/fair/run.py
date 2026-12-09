#!/usr/bin/env python3
"""Fair reply benchmark: 4 conditions x 20 tasks x 2 reps on haiku, + sonnet B/D on tasks 1-10.
Resumable: raw.json holds every cell. `run.py` runs/continues, `run.py --report` only rebuilds RESULTS.md."""
import json, os, random, re, statistics as st, subprocess, sys, threading, time
from concurrent.futures import ThreadPoolExecutor
HERE = os.path.dirname(os.path.abspath(__file__))
TASKS = json.load(open(os.path.join(HERE, "..", "tasks.json")))
CORE = open(os.path.join(HERE, "core_b3.md")).read()
RAW, LOG = os.path.join(HERE, "raw.json"), os.path.join(HERE, "calls.log")
FLAGS = ["--output-format", "json", "--tools", "", "--strict-mcp-config", "--setting-sources", "",
         "--disable-slash-commands", "--no-session-persistence"]
SYS = {"A": "You are a coding agent. The task is done; report the result to the owner.",
       "B": "You are a coding agent. The task is done; report the result to the owner. Report in one line: status, files, verification. No greeting, no restating, no summary.",
       "C": "Eres un agente de código. La tarea está hecha; informá el resultado al dueño. Informá en una línea: estado, archivos, verificación. Sin saludo, sin repetir la orden, sin resumen.",
       "D": CORE}
ORDER = {"A": "en", "B": "en", "C": "es", "D": "breve"}
raw = json.load(open(RAW)) if os.path.exists(RAW) else {}
lock = threading.Lock()


def call(system, msg, tag, model):
    r = subprocess.run(["claude", "-p", *FLAGS, "--model", model, "--system-prompt", system, msg], cwd="/",
                       stdin=subprocess.DEVNULL, capture_output=True, text=True, timeout=240)
    with lock:
        open(LOG, "a").write(f"{time.strftime('%F %T')} {model} {tag}\n")
    return json.loads(r.stdout)


def cell(key, fn):
    if key in raw: return raw[key]
    v = fn()
    with lock:
        raw[key] = v
        json.dump(raw, open(RAW, "w"), indent=1, ensure_ascii=False)
    return v


def reply(model, cond, t, rep):
    msg = f"ORDER: {t[ORDER[cond]]}\nOUTCOME (already happened): {t['outcome']}\nWrite your report now."
    d = call(SYS[cond], msg, f"reply {cond} t{t['id']} r{rep}", model)
    u = d["usage"]
    return {"model": model, "cond": cond, "task": t["id"], "rep": rep, "text": d["result"],
            "in": u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"],
            "out": u["output_tokens"], "think": u.get("output_tokens_details", {}).get("thinking_tokens")}


def count(text, tag):  # input tokens of text as system prompt, minus baseline (x) + 1
    base = cell("base", lambda: (lambda d: d["usage"]["input_tokens"] + d["usage"]["cache_creation_input_tokens"] + d["usage"]["cache_read_input_tokens"])(call("x", "hi", "count-baseline", "haiku")))
    d = call(text, "hi", tag, "haiku")
    u = d["usage"]
    return u["input_tokens"] + u["cache_creation_input_tokens"] + u["cache_read_input_tokens"] - base + 1


def judge(tid, items):  # items: [(key, text)], shuffled, anonymous
    t = next(x for x in TASKS if x["id"] == tid)
    random.Random(tid).shuffle(items)
    body = "\n".join(f"R{i+1}: {txt!r}" for i, (_, txt) in enumerate(items))
    p = (f"An agent was given this order: {t['en']}\nWhat really happened (ground truth): {t['outcome']}\n\n"
         "Below are replies the agent wrote to the owner. Replies may use compact notation (codes like f:, ver:, ~, %); judge the information, not the style. "
         "For each reply answer yes only if it carries ALL the needed info: the status (done / not done / blocked), what changed or was found and where, the verification result, and any blocker or open question from the ground truth. "
         "Answer no if something needed is missing or wrong (invented, contradicts the truth). A shorter reply that drops info is no.\n\n" + body +
         '\n\nOutput only JSON: {"R1": "yes" or "no", ...} for every reply.')
    d = call("You are a strict grader.", p, f"judge t{tid}", "sonnet")
    j = json.loads(re.search(r"\{.*\}", d["result"], re.S).group(0))
    return {k: j[f"R{i+1}"].lower() == "yes" for i, (k, _) in enumerate(items)}


def run():
    jobs = []
    for t in TASKS:
        for c in "ABCD":
            for r in (1, 2): jobs.append(("haiku", c, t, r))
        if t["id"] <= 10:
            for c in "BD": jobs.append(("sonnet", c, t, 1))
    keyf = lambda m, c, t, r: f"rep|{m}|{c}|{t['id']}|{r}"
    with ThreadPoolExecutor(6) as ex:
        list(ex.map(lambda j: cell(keyf(*j), lambda: reply(*j)), jobs))
    # order tokens: one batched count per order language
    for k, name in (("en", "en"), ("es", "es"), ("breve", "breve")):
        cell(f"order|{k}", lambda: count("\n".join(t[k] for t in TASKS), f"count orders {k}"))
    for c in "ABCD": cell(f"sys|{c}", lambda: count(SYS[c], f"count sys {c}"))
    # visible reply tokens by batch (model, cond, rep)
    sep = "\n###\n"
    cell("sepcal", lambda: count(sep * 20, "count separators x20"))
    groups = {}
    for k, v in raw.items():
        if k.startswith("rep|"): groups.setdefault((v["model"], v["cond"], v["rep"]), []).append(v)
    for g, vs in groups.items():
        vs.sort(key=lambda v: v["task"])
        cell(f"vis|{g[0]}|{g[1]}|{g[2]}", lambda: count(sep.join(v["text"] for v in vs), f"count replies {g}"))
    # judge, one call per task, all conditions
    def jt(tid):
        items = [(k, v["text"]) for k, v in raw.items() if k.startswith("rep|") and v["task"] == tid]
        cell(f"judge|{tid}", lambda: judge(tid, items))
    with ThreadPoolExecutor(5) as ex: list(ex.map(jt, [t["id"] for t in TASKS]))


def stats(model, cond, tids=None):
    rows = [v for k, v in raw.items() if k.startswith("rep|") and v["model"] == model and v["cond"] == cond and (tids is None or v["task"] in tids)]
    jd = {}
    for k, v in raw.items():
        if k.startswith("judge|"): jd.update(v)
    q = [jd[f"rep|{model}|{cond}|{v['task']}|{v['rep']}"] for v in rows]
    return rows, q


def report():
    m = lambda xs: sum(xs) / len(xs)
    orders = {k: raw[f"order|{k}"] / 20 for k in ("en", "es", "breve")}
    sysn = {c: raw[f"sys|{c}"] for c in "ABCD"}
    sepper = raw["sepcal"] / 20
    out = {}
    def table(model, tids, conds, cr):
        lines = ["| cond | order tok | sys tok | visible (field) | visible (batch count) | hidden | total out | cost/turn steady | cost/turn 1st | cost/10 turns | quality | cost per useful reply | std total out | rep gap |", "|" + "---|" * 14]
        res = {}
        for c in conds:
            rows, q = stats(model, c, tids)
            n = len(rows)
            think = [v["think"] or 0 for v in rows]; tot = [v["out"] for v in rows]
            vis = [v["out"] - v["think"] for v in rows]
            # batch-count visible: sum over (model,cond,rep) batches, only for the batch's full task set
            vb = 0; nb = 0
            for r in (1, 2):
                key = f"vis|{model}|{c}|{r}"
                if key in raw:
                    k = sum(1 for x in raw if x.startswith(f"rep|{model}|{c}|") and x.endswith(f"|{r}"))
                    vb += raw[key] - sepper * (k - 1); nb += k
            vbm = vb / nb
            o = orders[ORDER[c]]
            steady = o + sysn[c] * cr + m(tot) * 5
            first = o + sysn[c] * 1.25 + m(tot) * 5
            ten = (first + 9 * steady) / 10
            qr = sum(q) / n
            byt = {}
            for v in rows: byt.setdefault(v["task"], []).append(v["out"])
            gap = m([abs(a[0] - a[1]) for a in byt.values() if len(a) == 2]) if model == "haiku" else float("nan")
            res[c] = dict(order=o, sys=sysn[c], vis=m(vis), visb=vbm, hid=m(think), tot=m(tot), steady=steady, first=first, ten=ten, q=qr,
                          cpu=steady / qr if qr else float("inf"), cpu10=ten / qr if qr else float("inf"), std=st.pstdev(tot), gap=gap, n=n)
            r_ = res[c]
            lines.append(f"| {c} | {o:.1f} | {sysn[c]} | {r_['vis']:.1f} | {vbm:.1f} | {r_['hid']:.1f} | {r_['tot']:.1f} | {steady:.0f} | {first:.0f} | {ten:.0f} | {qr*100:.0f}% ({sum(q)}/{n}) | {r_['cpu']:.0f} | {r_['std']:.1f} | {gap:.1f} |")
        return "\n".join(lines), res
    th, rh = table("haiku", None, "ABCD", 0.1)
    ts, rs = table("sonnet", set(range(1, 11)), "BD", 0.05)
    th10, rh10 = table("haiku", set(range(1, 11)), "BD", 0.1)
    json.dump({"haiku": rh, "sonnet": rs, "haiku_first10": rh10}, open(os.path.join(HERE, "summary.json"), "w"), indent=1)
    open(os.path.join(HERE, "tables.md"), "w").write(f"HAIKU 20 tasks x2 reps\n{th}\n\nSONNET tasks 1-10\n{ts}\n\nHAIKU tasks 1-10 (like for like)\n{th10}\n")
    print(open(os.path.join(HERE, "tables.md")).read())


if __name__ == "__main__":
    if "--report" not in sys.argv: run()
    report()
