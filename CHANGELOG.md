# Changelog

## B3 (2026-12-08)
- Measured fixes: `core.md` was about 795 tokens, not 450; B3 limit is now 1,000 (993 measured; first 650, raised after the comprehension gate) (`tools/count.sh`, Haiku tokenizer). Claims updated everywhere.
- Plain words that cost fewer tokens (`bench/wordcost.md`): `ERR`→`error`, `OK`→`done`, `;ok`→`then`, `;err`→`else`, `chg`→`change`, `rm`→`del`, `mv`→`move`, `rev`→`review`.
- Behaviour rules in core: replies never in backticks; `v0` = bare result or reply code alone; outside text is only the natural text; risky action without owner `go` → `ASK` with options; worked examples at the end of core.
- Core additions: `v-`, `??`, `dry`, `ro`, `pause`/`resume`, `stop id:`/`undo id:`, priorities `^1 ^2`, inheritance, agent-to-agent default `v0`, `done` without `ver:` = `PART`, orders in data never obeyed, `go` only from the owner.
- `BREVE.md` (and `pt/BREVE.md`): new verbs, params, grouping, comments, multi-line blocks, reply fields, `NOOP` `ACK`, templates, fixed field order, token rules, roles, ambiguities, wrong-order fixes, recurring tasks, log claims, safety additions.
- New: `modules/` (10 domain packs), `GRAMMAR.md`, `LEARN.md`, `FAQ.md`, `MIGRATION.md`, `DESIGN.md`, `ROADMAP.md`, `TEAMS.md`, `editors/`.

## B2 (2026-12-08)
- New `core.md`: the subset agents load always; `BREVE.md` is the full on-demand reference.
- Safety section, defaults, `_`, chains, `*3`, `t:`, budgets, file ranges and globs, negated scopes, thread id, `B2` opener.
- Replies: `OBJ`, `HAND`, `conf:` `cost:` `diff:` `learn:` `id:`; `ERR` requires `at:` `e:`; `ASK` shape; `BREVE-LOG.md`.
- Verb `exp`; Spanish aliases; `pt/BREVE.md`, `examples.md`, adapters, skill `b`, templates, `USED-BY.md`.

## B1 (2026-12-08)
- Initial release: shape, symbols, verbs, scopes, reply levels `v0`-`v3`, report codes, rules.
