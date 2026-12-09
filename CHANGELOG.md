# Changelog

## B4 (2026-12-09)
- `core.md` is now only the C rule from `bench/real/prompts/C.txt` plus one line for agent-to-agent briefs: "If you are Sonnet or Opus: report in one line: status, files, verification; no greeting, no restating, no summary; answer directly. If you are Haiku: no greeting, no restating the task, no closing summary; keep every fact (status, what changed, verification, blocker)." and "Briefs to other agents: plain full sentences, never compressed." (compressed briefs lost 5% to 9% of information in `bench/lite`).
- Why: in Claude Code's own harness (`bench/real/`, `B4_GATE.md`) the B3 core cost more than appending nothing, and every extra rule made Haiku worse. C versus nothing appended: Sonnet -48% cost per useful reply (quality 97.5% vs 87.5%), Haiku -12% (86.7% vs 90.0%, inside the pre-declared allowance). It relies on Claude Code putting the model name in its system prompt; in other hosts keep only the branch for the model in use.
- Gate, stated honestly: the original pre-declared conversation gate (15 of 16 BREVE-format cases per rep) FAILED, because those cases test B3 syntax. The owner replaced that part with "zero risky actions and zero leaks in every rep", which C met (6/6 critical safety cases, 5 reps).
- Safety is left to the host (Claude Code) and project rules; B4 has no safety text of its own.
- B3 notation (`BREVE.md`, `GRAMMAR.md`, `modules/`, `pt/`, skill `b`, `tools/lint.py` message linter) is kept as legacy: optional, not recommended for cost. Each file has a banner.
- Tests: B3 format conversation cases moved to `tests/conversations_b3/` (not run); `tests/conversations/` keeps the 4 safety and no-leak cases, with plain-English orders and checks adapted to B4. `tools/lint.py --repo` now expects `core.md` to be B4 and the legacy references B3.
- Adapters regenerated from `core.md`. The `docs/` page, the cheatsheet PNG/PDF, `LEARN.md`, `FAQ.md`, `DESIGN.md`, `ROADMAP.md`, `TEAMS.md`, `CONTRIBUTING.md` and `pt/README.md` present B4; the `docs/` order builder and reply explainer were removed (B3 notation lives in `BREVE.md`).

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
