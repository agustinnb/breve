#!/usr/bin/env python3
"""BREVE B2 linter. lint.py "<message>" | lint.py --repo. Exit 1 on errors."""
import fnmatch, os, pathlib, re, sys

VERSION = "B4"  # core.md; BREVE.md, pt/BREVE.md and the B3 syntax below are legacy B3
LEGACY = "B3"
VERBS = set("fix add change del move refactor test run deploy review find read summarize research plan cmt pr clean undo status stop pause resume go no exp "
            "cmp mon sched est opt doc trans pub help lock unlock".split())
VERBS_ES = set("arreglar agregar cambiar borrar mover renombrar refactorizar testear correr levantar desplegar "
               "revisar buscar leer resumir investigar planear commit abrir limpiar revertir estado parar pausar retomar "
               "aprobado rechazado expandir comparar monitorear programar estimar optimizar documentar traducir publicar".split())
OLD = {"chg": "change", "rm": "del", "mv": "move", "rev": "review", "OK": "done", "ERR": "error", ";ok": "then", ";err": "else",
       "dep": "deploy", "rf": "refactor", "sum": "summarize", "res": "research", "cln": "clean", "st": "status"}
SHORT_SCOPES = {"stg": "staging", "loc": "local"}
CODES = set("done PART error BLK WIP OBJ ASK HAND NOOP ACK".split())
FIELDS = set("f ver unv conf cost diff eta pct risk rb alt src url ref try need who side learn nx why id at e done left ctx rec "
             "t tok $ $day win n fmt lang since until ttl depth par goal env".split())
SCOPES = set("f fn ui api db cfg deps env local staging prod ci doc mob desk".split())
ALLOW = VERBS | SCOPES | FIELDS | set("npm pnpm sql css html tsx jsx js ts pg ssh jwt tls http https url cli sdk gh git "
                                      "vs tdd rls csv json yml yaml cdn dns ssl sh pdf vps dry ro tpl nx".split())
RISKY_WORDS = {"deploy": {"prod", "production"}, "desplegar": {"prod", "production"},
               "del": {"db", "data", "volume", "volumes", "datos"}, "borrar": {"db", "data", "volume", "volumes", "datos"},
               "undo": {"shared", "compartida"}, "revertir": {"shared", "compartida"},
               "pub": None, "publicar": None}  # None = always risky
WRITE_VERBS = {"change", "add", "del", "run", "fix", "cambiar", "agregar", "borrar", "correr"}
SPLIT = re.compile(r"\s*(?:;|\s&\s|\n|\s(?:then|else)\s)\s*")
SECRETS = [r"sk-[A-Za-z0-9_-]{16,}", r"\b[sr]k_live_\w{16,}", r"\bAKIA[0-9A-Z]{16}\b", r"\bgh[pousr]_\w{20,}", r"github_pat_\w{20,}",
           r"\bxox[abprs]-[\w-]{10,}", r"\bAIza[\w-]{30,}", r"-----BEGIN [A-Z ]*PRIVATE KEY-----", r"\beyJ[\w-]{10,}\.eyJ[\w-]{10,}",
           r"(?i)\bBearer\s+[\w.~+/=-]{20,}",
           r"(?i)\b(?:password|passwd|pwd|secret|token|api[_-]?key)\s*[:=]\s*(?!in\b)(?=\S*\d)\S{8,}"]


def lint_message(msg):
    errors, warnings = [], []
    m = msg.strip()
    for pat in SECRETS:
        if re.search(pat, m):
            errors.append("secret in message: name where it lives (env: KEY in vault), never the value")
            break
    if m.startswith("`"):
        errors.append("reply wrapped in backticks: plain text only")
        m = m.strip("`")
    m = re.sub(r"\s//.*", "", m)
    m = re.sub(r"^(b|B3)\s+", "", m)
    first = m.split()[0] if m.split() else ""
    if first in CODES or first in ("OK", "ERR") or (first.isupper() and first not in VERBS):
        _reply(m, first, errors, warnings)
    else:
        _order(m, errors, warnings)
    for w in re.findall(r"\b[a-z]{2,5}\b", re.sub(r"\S*[:/.]\S*", " ", m)):
        if not re.search(r"[aeiouy]", w) and w not in ALLOW and w not in OLD and w not in SHORT_SCOPES:
            warnings.append(f"possible invented abbreviation: {w}")
    return errors, warnings


def _field_keys(tokens, errors):
    for t in tokens:
        k = re.match(r"^[!~%]?([A-Za-z$]+):", t)
        if k and "//" not in t and k.group(1) not in FIELDS:
            errors.append(f"unknown field: {k.group(1)}:")


def _reply(m, code, errors, warnings):
    if code in OLD:
        errors.append(f"B2 code {code}: use {OLD[code]}")
    elif code not in CODES:
        errors.append(f"unknown reply code: {code}")
    parts = [p.strip() for p in m.split("|")]
    keys = {re.match(r"^([A-Za-z$]+):", p).group(1) for p in parts[1:] if re.match(r"^([A-Za-z$]+):", p)}
    for p in parts[1:]:
        _field_keys(p.split()[:1], errors)
    if code in ("error", "ERR"):
        for k in ("at", "e"):
            if k not in keys:
                errors.append(f"error needs {k}:")
    if code == "done" and "ver" not in keys:
        warnings.append("done without ver: counts as PART")
    if code == "ASK":
        if not (re.search(r"\ba\)", m) and re.search(r"\bb\)", m)):
            errors.append("ASK needs options a) b)")
        if "rec" not in keys:
            warnings.append("ASK without rec:")


def _order(m, errors, warnings):
    segs = [s.strip().strip("()").strip() for s in SPLIT.split(m) if s.strip()]
    risky_at, prod_dep = None, False
    for i, seg in enumerate(segs):
        head = seg.split("|")[0]
        words = head.split()
        verb = words[0] if words else ""
        if verb[:1] in "#!~%@^":  # shared header line of a multi-line block
            _field_keys(seg.split(), errors)
            continue
        if verb in OLD:
            errors.append(f"short or B2 name {verb}: use {OLD[verb]}")
            continue
        if verb not in VERBS and verb not in VERBS_ES:
            errors.append(f"unknown verb: {verb or '(empty)'}")
            continue
        _field_keys(seg.split(), errors)
        for w in seg.split():
            if w in SHORT_SCOPES:
                warnings.append(f"short name {w}: use {SHORT_SCOPES[w]}")
        low = {w.lower() for w in re.split(r"[\s,]+", seg)}
        if (verb in RISKY_WORDS and (RISKY_WORDS[verb] is None or low & RISKY_WORDS[verb])) or \
           (verb in WRITE_VERBS and "prod" in low and "db" in low):
            risky_at = i if risky_at is None else risky_at
        if verb in ("deploy", "desplegar") and "prod" in low and "rb" not in {k.split(":")[0] for k in seg.split()}:
            prod_dep = True
    if risky_at is not None and not any(s.split()[0] == "go" for s in segs[risky_at + 1:]):
        warnings.append("risky order without a following owner `go`")
    if prod_dep:
        warnings.append("dep prod without rb: (rollback plan)")


# ---- repo checks ----


def _private_terms(root):
    """Regex terms from the gitignored .private-names (one per line) and env BREVE_PRIVATE (comma separated).
    A leading ~ means: allowed inside URLs and LICENSE. Returns (strict, url_ok) compiled regexes or None."""
    terms = os.environ.get("BREVE_PRIVATE", "").replace(",", "\n").split("\n")
    f = os.path.join(root, ".private-names")
    if os.path.exists(f):
        terms += pathlib.Path(f).read_text().splitlines()
    terms = [t.strip() for t in terms if t.strip() and not t.strip().startswith("#")]
    comp = lambda ts: re.compile("|".join(ts), re.I) if ts else None
    return comp([t for t in terms if t[0] != "~"]), comp([t[1:] for t in terms if t[0] == "~"])
LINK = re.compile(r"\]\(([^)#\s]+)")
URL = re.compile(r"(?:https?://|github\.com/)\S+")


def _files(root):
    for d, ds, fs in os.walk(root):
        ds[:] = [x for x in ds if x not in (".git", "__pycache__", "node_modules")]
        for f in fs:
            yield os.path.join(d, f)


def _ignored(root):
    pats = []
    gi = os.path.join(root, ".gitignore")
    if os.path.exists(gi):
        pats = [l.strip().rstrip("/") for l in pathlib.Path(gi).read_text().splitlines() if l.strip() and not l.startswith("#")]
    def check(rel):
        parts = rel.split(os.sep)
        return os.path.basename(rel) == ".personal-breve.md" or any(
            fnmatch.fnmatch(rel, p.lstrip("/")) or any(fnmatch.fnmatch(x, p.lstrip("/")) for x in parts) for p in pats)
    return check


def lint_repo(root):
    errors, warnings = [], []
    rd = lambda p: pathlib.Path(root, p).read_text(encoding="utf-8")
    core = rd("core.md")
    if len(core) > 1000:
        errors.append(f"core.md is {len(core)} chars (max 1000)")
    vers = {}
    for p, want in (("core.md", VERSION), ("BREVE.md", LEGACY), ("pt/BREVE.md", LEGACY)):
        mm = re.search(r"\bB\d+\b", rd(p).splitlines()[0])
        vers[p] = mm.group(0) if mm else None
        if vers[p] != want:
            errors.append(f"version mismatch (expected {want}): {p} is {vers[p]}")
    adir = os.path.join(root, "adapters")
    for f in sorted(os.listdir(adir)):
        if core.strip() not in rd(os.path.join("adapters", f)):
            errors.append(f"adapters/{f} does not contain core.md verbatim")
    skip = _ignored(root)
    strict, url_ok = _private_terms(root)
    for p in _files(root):
        rel = os.path.relpath(p, root)
        if skip(rel):
            continue
        try:
            text = pathlib.Path(p).read_text(encoding="utf-8")
        except (UnicodeDecodeError, IsADirectoryError):
            continue
        if p.endswith(".md"):
            for l in LINK.findall(text):
                if not re.match(r"[a-z]+:", l) and not os.path.exists(os.path.join(os.path.dirname(p), l)):
                    errors.append(f"{rel}: broken link {l}")
        if os.path.basename(p) in ("lint.py", "test_lint.py"):
            continue
        scan = text if os.path.basename(p) == "LICENSE" else URL.sub("", text)
        bad = (strict.search(text) if strict else None) or \
              (url_ok.search(scan) if url_ok and os.path.basename(p) != "LICENSE" else None)
        if bad:
            errors.append(f"{rel}: private name '{bad.group(0)}'")
    return errors, warnings


def main(argv):
    if argv[:1] == ["--repo"]:
        errors, warnings = lint_repo(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
    elif len(argv) == 1:
        errors, warnings = lint_message(argv[0])
    else:
        print(__doc__); return 2
    for e in errors: print("error:", e)
    for w in warnings: print("warning:", w)
    if not errors and not warnings: print("ok")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
