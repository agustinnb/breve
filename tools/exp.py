#!/usr/bin/env python3
"""Deterministic expansion of a BREVE B3 message into plain English (or Spanish). exp.py "<msg>" [--es]"""
import re, sys

EN = dict(
    verbs=dict(fix="Fix", add="Add", change="Change", del_="Remove", move="Move/rename", refactor="Refactor", test="Test", run="Run",
               deploy="Deploy", review="Review", find="Search", read="Read", summarize="Summarize", research="Research", plan="Plan",
               cmt="Commit", pr="Open PR", clean="Clean up", undo="Revert", status="Status", stop="Stop", pause="Pause",
               resume="Resume", go="Approved, continue", no="Rejected", exp="Expand into plain language", cmp="Compare",
               mon="Monitor", sched="Schedule", est="Estimate", opt="Optimize", doc="Write docs", trans="Translate",
               pub="Publish", help="Ask for help", lock="Lock", unlock="Unlock"),
    codes=dict(done="Done and verified", PART="Partial", error="Failed", BLK="Blocked", WIP="In progress",
               OBJ="Disagree", ASK="Decision needed", HAND="Handoff", NOOP="Nothing to do", ACK="Received, working on it"),
    done_unv="Done, not verified (counts as partial)",
    fields=dict(f="Files", ver="Verified by", unv="Not verified", conf="Confidence", cost="Cost", diff="Diff", learn="Lesson",
                id="Thread", nx="Next step", why="Reason", at="Failed at", e="Error", done="Done", left="Left", ctx="Context",
                rec="Recommended", options="Options", risk="Risk", rb="Rollback plan", alt="Alternative", src="Source",
                url="Link", ref="Reference", try_="Tried", need="Missing", who="Who must act", side="Side effects",
                eta="Time left", pct="Percent done"),
    conf=dict(h="high", m="medium", l="low"),
    scopes=dict(db="database", ui="UI", cfg="config", deps="dependencies", env="environment", local="local", staging="staging",
                prod="production", ci="CI", doc="docs", mob="mobile", desk="desktop", fn="function", api="API"),
    sym=dict(project="Project", agent="Agent", must="Must", avoid="Avoid", verify="Verify with", out="Output to",
             urgent="Urgent", question="Question"),
    mods=dict(dry="Say what you would do, do nothing.", ro="Read-only.", unsure="Unsure: propose, do not act.",
              silent="Reply only on failure.", prio="Priority {}."),
    models=dict(s="sonnet", h="haiku", o="opus"),
    detail=dict(v0="the bare result, no code, no fields", v1="one line", v2="up to 5 lines", v3="full"), reply="Reply", forall="For all:",
    tries="at most {} attempts, then report blocked", timeout="timeout {}", budget="budget ${}", tokens="{} tokens max",
    then="Then: ", ok="Then, only if the previous step succeeded: ", err="Then, only if the previous step failed: ",
    par="In parallel: ")
ES = dict(
    verbs=dict(fix="Arreglar", add="Agregar", change="Cambiar", del_="Borrar", move="Mover/renombrar", refactor="Refactorizar",
               test="Testear", run="Correr", deploy="Desplegar", review="Revisar", find="Buscar", read="Leer", summarize="Resumir",
               research="Investigar", plan="Planear", cmt="Commit", pr="Abrir PR", clean="Limpiar", undo="Revertir", status="Estado",
               stop="Parar", pause="Pausar", resume="Retomar", go="Aprobado, seguí", no="Rechazado",
               exp="Expandir a lenguaje natural", cmp="Comparar", mon="Monitorear", sched="Programar", est="Estimar",
               opt="Optimizar", doc="Documentar", trans="Traducir", pub="Publicar", help="Pedir ayuda", lock="Reservar",
               unlock="Liberar"),
    codes=dict(done="Hecho y verificado", PART="Parcial", error="Falló", BLK="Bloqueado", WIP="En curso",
               OBJ="No estoy de acuerdo", ASK="Hace falta una decisión", HAND="Traspaso", NOOP="Nada que hacer",
               ACK="Recibido, trabajando"),
    done_unv="Hecho, sin verificar (cuenta como parcial)",
    fields=dict(f="Archivos", ver="Verificado con", unv="Sin verificar", conf="Confianza", cost="Costo", diff="Diff",
                learn="Lección", id="Hilo", nx="Próximo paso", why="Motivo", at="Falló en", e="Error", done="Hecho",
                left="Falta", ctx="Contexto", rec="Recomendado", options="Opciones", risk="Riesgo", rb="Plan de vuelta atrás",
                alt="Alternativa", src="Fuente", url="Enlace", ref="Referencia", try_="Se probó", need="Falta", who="Quién actúa",
                side="Efectos secundarios", eta="Tiempo restante", pct="Porcentaje hecho"),
    conf=dict(h="alta", m="media", l="baja"),
    scopes=dict(db="base de datos", ui="UI", cfg="config", deps="dependencias", env="entorno", local="local", staging="staging",
                prod="producción", ci="CI", doc="docs", mob="móvil", desk="escritorio", fn="función", api="API"),
    sym=dict(project="Proyecto", agent="Agente", must="Obligatorio", avoid="Evitar", verify="Verificar con",
             out="Entregar en", urgent="Urgente", question="Pregunta"),
    mods=dict(dry="Decir qué harías, no hacer nada.", ro="Solo lectura.", unsure="No seguro: proponer, no actuar.",
              silent="Responder solo si falla.", prio="Prioridad {}."),
    models=dict(s="sonnet", h="haiku", o="opus"),
    detail=dict(v0="solo el resultado, sin código ni campos", v1="una línea", v2="hasta 5 líneas", v3="completo"), reply="Respuesta", forall="Para todos:",
    tries="como máximo {} intentos, después reportar bloqueo", timeout="tiempo máximo {}", budget="presupuesto ${}",
    tokens="{} tokens como máximo", then="Luego: ", ok="Luego, solo si el paso anterior salió bien: ",
    err="Luego, solo si el paso anterior falló: ", par="En paralelo: ")
# Spanish aliases and B2 names are read too
ALIAS = dict(arreglar="fix", agregar="add", cambiar="change", borrar="del", mover="move", renombrar="move", refactorizar="refactor",
             testear="test", correr="run", levantar="run", desplegar="deploy", revisar="review", buscar="find", leer="read",
             resumir="summarize", investigar="research", planear="plan", commit="cmt", abrir="pr", limpiar="clean", revertir="undo",
             estado="status", parar="stop", pausar="pause", retomar="resume", aprobado="go", rechazado="no", expandir="exp",
             comparar="cmp", monitorear="mon", programar="sched", estimar="est", optimizar="opt", documentar="doc",
             traducir="trans", publicar="pub", chg="change", rm="del", mv="move", rev="review", dep="deploy", rf="refactor", sum="summarize", res="research", cln="clean", st="status", **{"del": "del_"})
CODE_ALIAS = dict(OK="done", ERR="error")
SPLIT = re.compile(r"\s*(;|\s&\s|\n|\s(?:then|else)\s)\s*")
CONN = {";": "then", "": "then", "&": "par", "then": "ok", "else": "err"}


def _scope(w, L):
    return L["scopes"].get(w, w)


def _order(text, L):
    head, _, rules = text.partition("|")
    words = (head + " " + rules).split()
    headerless = words[0][0] in "#!~%@"
    verb = None if headerless else ALIAS.get(words[0], words[0])
    out, obj, groups, last = [], [], [], None
    for w in (words if headerless else words[1:]):
        m = re.match(r"^(\w+|\$):(\S+)$", w)
        if w[0] in "!~%>" and len(w) > 1:
            last = [{"!": "must", "~": "avoid", "%": "verify", ">": "out"}[w[0]], [w[1:]]]
            groups.append(last)
        elif w[0] == "#" and len(w) > 1:
            groups.append(["project", [w[1:]]]); last = None
        elif w[0] == "@" and len(w) > 1:
            groups.append(["agent", [L["models"].get(w[1:], w[1:])]]); last = None
        elif w == "^":
            groups.append(["urgent", []]); last = None
        elif w == "?":
            groups.append(["question", []]); last = None
        elif w in ("dry", "ro", "??", "v-") or re.fullmatch(r"\^\d", w):
            k = {"dry": "dry", "ro": "ro", "??": "unsure", "v-": "silent"}.get(w)
            groups.append(["raw", [L["mods"][k] if k else L["mods"]["prio"].format(w[1:])], True]); last = None
        elif re.fullmatch(r"v[0-3]", w):
            groups.append(["reply", [L["detail"][w]]]); last = None
        elif re.fullmatch(r"\*\d+", w):
            groups.append(["raw", [L["tries"].format(w[1:])]]); last = None
        elif m and m.group(1) in ("t", "tok", "$"):
            k, v = m.groups()
            groups.append(["raw", [L[{"t": "timeout", "tok": "tokens", "$": "budget"}[k]].format(v)]]); last = None
        elif m and m.group(1) in L["fields"]:
            groups.append(["raw", [f"{L['fields'][m.group(1)].lower()} {m.group(2)}"]]); last = None
        elif last is not None:
            last[1].append(w)
        else:
            obj.append(_scope(w, L))
    out.append(L["forall"] if headerless else " ".join([L["verbs"][verb]] + obj) + ".")
    for kind, vals, *_ in groups:
        label = L["sym"].get(kind) or (L["reply"] if kind == "reply" else None)
        v = " ".join(_scope(x, L) if kind in ("avoid", "must") else x for x in vals)
        out.append(f"{label}: {v}." if label and v else (f"{label}." if label else f"{v[0].upper()}{v[1:]}" + ("" if v.endswith(".") else ".")))
    return " ".join(out)


def _reply(text, L):
    parts = [p.strip() for p in text.split("|")]
    code, _, obj = parts[0].partition(" ")
    code = CODE_ALIAS.get(code, code)
    has_ver = any(re.match(r"^ver:", p) for p in parts[1:])
    label = L["done_unv"] if code == "done" and not has_ver else L["codes"][code]
    out = [f"{label}: {obj}." if obj else f"{label}."]
    for p in parts[1:]:
        m = re.match(r"^(\w+):\s*(.*)$", p)
        if m and (m.group(1) in L["fields"] or m.group(1) == "try"):
            k, v = m.groups()
            v = L["conf"].get(v, v) if k == "conf" else v
            out.append(f"{L['fields']['try_' if k == 'try' else k]}: {v}.")
        elif re.match(r"^a\)", p):
            out.append(f"{L['fields']['options']}: {p}.")
        else:
            out.append(p + ".")
    return " ".join(out)


def expand(msg, lang="en"):
    L = ES if lang == "es" else EN
    m = re.sub(r"\s//.*", "", msg.strip())
    m = re.sub(r"^(b|B3)\s+", "", m)
    if m.split()[0] in L["codes"] or m.split()[0] in CODE_ALIAS:
        return _reply(m, L)
    m = m.replace("(", "").replace(")", "")
    parts = SPLIT.split(m)
    out = []
    for i in range(0, len(parts), 2):
        pre = L[CONN[parts[i - 1].strip()]] if i else ""
        out.append(pre + _order(parts[i], L))
    return " ".join(out)


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if a != "--es"]
    if len(args) != 1:
        sys.exit(__doc__)
    print(expand(args[0], "es" if "--es" in sys.argv else "en"))
