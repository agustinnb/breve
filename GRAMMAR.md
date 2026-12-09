# BREVE B3 grammar (EBNF)
> Legacy B3 notation, optional and not recommended for cost. The current core is B4: [`core.md`](core.md). / Notación B3 heredada, opcional; el núcleo actual es B4.

Notation: `[x]` optional, `{x}` repeat, `|` alternative, quoted text is literal.

```ebnf
message   = [ "b " | "B2 " ] ( order-block | reply ) ;
order-block = header-line { NL indent order } | order-seq ;
order-seq = order { sep order } ;
sep       = ";" | "&" | " then " | " else " ;
order     = [ "(" order-seq ")" | VERB obj { part } ] [ comment ] ;
part      = "@" name | "#" name | "%" text | ">" path | param | scope | modifier | rules ;
rules     = "|" { "!" text | "~" text } ;
modifier  = "v0" | "v1" | "v2" | "v3" | "v-" | "??" | "dry" | "ro" | "pause" | "resume"
          | "^" [ digit ] | "*" digit | "@tpl:" name ;
param     = key ":" value ;
key       = "f" | "n" | "fmt" | "lang" | "since" | "until" | "ttl" | "depth" | "par"
          | "done" | "goal" | "t" | "tok" | "$" | "$day" | "win" | "id" | ...module keys ;
scope     = [ "~" ] name { "," name } ;
comment   = "//" text ;

reply     = CODE [ obj ] { "|" field } ;
CODE      = "done" | "PART" | "error" | "BLK" | "WIP" | "OBJ" | "ASK" | "HAND" | "NOOP" | "ACK" ;
field     = key ":" value | options | "rec:" letter ;
options   = letter ")" text { letter ")" text } ;
```

Rules the grammar cannot express / Reglas que la gramática no expresa:
- `error` requires `at:` and `e:`; `done` without `ver:` counts as `PART`.
- `ASK` has options `a) b)` and `rec:`; the owner answers `a`, `b`, `go` or `no`.
- Replies are plain text, never in backticks. Fixed field order: see `BREVE.md` section 10.
- Text outside (posts, emails, copy) is not a message in this grammar: no code prefix.
- Order of operands: the first word is the verb; Spanish and Portuguese verb aliases are accepted.
