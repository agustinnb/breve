"""BREVE order -> structured dict -> compact JSON / YAML, to compare order tokens across formats."""
import json, re

LISTS = {"!": "must", "~": "avoid"}
SINGLE = {"%": "verify", ">": "out", "#": "project", "@": "agent"}


def _step(text):
    head, _, rules = text.partition("|")
    words = (head + " " + rules).split()
    d, obj, last = {"verb": words[0]}, [], None
    for w in words[1:]:
        if w[0] in "!~" and len(w) > 1:
            d.setdefault(LISTS[w[0]], []).append(w[1:]); last = None
        elif w[0] in "%>" and len(w) > 1:
            d[SINGLE[w[0]]] = w[1:]; last = w[0]
        elif w[0] in "#@" and len(w) > 1:
            d[SINGLE[w[0]]] = w[1:]; last = None
        elif re.fullmatch(r"v[0-3-]", w):
            d["reply"] = w; last = None
        elif re.fullmatch(r"\*\d+", w):
            d["tries"] = int(w[1:]); last = None
        elif w in ("ro", "dry", "??"):
            d.setdefault("flags", []).append(w); last = None
        elif re.match(r"^\w+:\S+$", w):
            k, v = w.split(":", 1); d[k] = v; last = None
        elif last in ("%", ">"):  # words after % or > continue its value
            d[SINGLE[last]] += " " + w
        else:
            obj.append(w)
    d["object"] = " ".join(obj)
    return {k: d[k] for k in ["verb", "object"] + [k for k in d if k not in ("verb", "object")]}


def parse(order):
    m = re.sub(r"^b\s+", "", order.strip())
    parts = re.split(r"\s(then|else)\s", m)
    if len(parts) == 1:
        return _step(m)
    steps = [_step(parts[0])]
    for i in range(1, len(parts), 2):
        steps.append({"when": parts[i], **_step(parts[i + 1])})
    return {"steps": steps}


def to_json(d):
    return json.dumps(d, separators=(",", ":"), ensure_ascii=False)


def _yaml(d, indent=""):
    out = []
    for k, v in d.items():
        if isinstance(v, list) and v and isinstance(v[0], dict):
            out.append(f"{indent}{k}:")
            for item in v:
                first, *rest = _yaml(item, indent + "  ").split("\n")
                out.append(f"{indent}- {first.strip()}")
                out += rest
        elif isinstance(v, list):
            out.append(f"{indent}{k}:")
            out += [f"{indent}- {x}" for x in v]
        else:
            out.append(f"{indent}{k}: {v}")
    return "\n".join(out)


def to_yaml(d):
    return _yaml(d)
