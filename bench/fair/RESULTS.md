# BREVE fair reply benchmark (does BREVE save tokens vs plain language?)

Raw data: `raw.json` (every reply, usage, thinking tokens, counts, judge verdicts). Tables are rebuilt from it by `python3 run.py --report` (also writes `tables.md`, `summary.json`). Calls: `calls.log` (220 `claude -p` calls of the 320 budget; 1 of them a probe).

## Verdict

**No. In this test BREVE is not the cheapest and does not beat "plain English + one brevity rule".** On Haiku, per useful reply, B (English + brevity rule) costs 1,370 units, C (Spanish + brevity rule) 1,388, A (plain, no rule) 2,717, D (BREVE with the 1,000-token core) 3,173. On Sonnet (tasks 1-10), B 651 vs D 1,704. The brevity rule alone gives most of the saving (A to B: total output 361 to 213 tokens, quality up from 68% to 80%). BREVE's visible reply is the shortest (67 tokens vs 81 for B), but with the core loaded the model reasons much more (354 hidden tokens vs 132), its quality is lower (70% vs 80% on Haiku, 60% vs 90% on Sonnet), and the 993-token core adds cost. The only case where BREVE gets close is the counterfactual "ignore hidden reasoning": visible-only, steady state, Haiku, per useful reply B 545 vs D 643 (still B); Sonnet B 476 vs D 499 (tie).

## Method

- 20 tasks from `bench/tasks.json`, same per-category fake outcome as the old bench. Message: `ORDER: <order>` + `OUTCOME (already happened): <outcome>` + "Write your report now."
- Conditions: A English order, neutral system prompt. B English order + one-line brevity rule. C Spanish order + the same rule in Spanish. D BREVE order, system prompt = committed `core.md` (`core_b3.md`, 993 tokens).
- Haiku, 2 reps per task x condition = 160 calls. Sonnet, B and D, tasks 1-10, 1 rep = 20 calls. `claude -p --output-format json`, no tools, no settings.
- `usage.output_tokens_details.thinking_tokens` exists, so hidden reasoning = that field; visible = `output_tokens - thinking_tokens`. Cross-check: the visible reply texts were also counted with the `count.sh` method (input tokens of the text minus baseline), batched 20 replies per call with `###` separators (separator cost, 2 tokens each, subtracted). The two agree within 1 token on Haiku (e.g. D 67.0 vs 66.0).
- Order tokens: batched count of the 20 orders per language, divided by 20 (516 EN, 700 ES, 310 BREVE; per-task order tokens were not counted separately).
- Cost units = input-token price of the model; output = 5x (Haiku and Sonnet list ratio). Cost per turn = order + system x cache factor + total output x 5. Steady state: cache read 0.1 (Haiku) / 0.05 (Sonnet, as you specified). First turn: cache write 1.25. "10 turns" = (first + 9 x steady) / 10. Hidden reasoning is billed as output, so it is inside total output. Claude Code's own ~560-token baseline is identical in all conditions and left out.
- Quality: Sonnet judge, one call per task with all replies of all conditions shuffled and anonymous, plus the order and the ground-truth outcome. yes = carries status, what changed or was found and where, verification result, any blocker. 20 judge calls.

## Haiku, 20 tasks x 2 reps (40 replies per condition)

| cond | order tok | system tok | visible reply | hidden reasoning | total out | cost/turn steady | cost/turn 1st | cost/turn over 10 | quality | cost per useful reply (steady) | std of total out | mean abs gap between reps (per task) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| A English, neutral | 25.8 | 21 | 225.0 | 136.2 | 361.2 | 1,834 | 1,858 | 1,837 | 68% (27/40) | 2,717 | 205.9 | 50.2 |
| B English + rule | 25.8 | 47 | 81.1 | 131.9 | 213.1 | 1,096 | 1,150 | 1,101 | 80% (32/40) | 1,370 | 133.2 | 40.4 |
| C Spanish + rule | 35.0 | 70 | 91.5 | 94.5 | 186.0 | 972 | 1,052 | 980 | 70% (28/40) | 1,388 | 170.6 | 32.4 |
| D BREVE + core | 15.5 | 993 | 67.0 | 354.3 | 421.3 | 2,221 | 3,363 | 2,336 | 70% (28/40) | 3,173 | 254.7 | 88.2 |

Reading: orders are shorter in BREVE (15.5 vs 25.8 tokens, 40% fewer) but that saves 10 tokens per turn; one more hidden-reasoning token costs 5 of them. Reasoning variation is large (std 130-250 tokens), so differences of about 10% between A/B/C totals are within noise; the A vs B gap and the D gap are not.

## Haiku, tasks 1-10 only (like for like with the Sonnet table)

| cond | visible | hidden | total out | steady | quality | per useful reply |
|---|---|---|---|---|---|---|
| B | 77.4 | 84.7 | 162.1 | 841 | 80% (16/20) | 1,051 |
| D | 53.6 | 366.3 | 419.9 | 2,215 | 65% (13/20) | 3,407 |

## Sonnet, tasks 1-10, 1 rep (10 replies per condition)

| cond | order tok | system tok | visible reply | hidden reasoning | total out | cost/turn steady (cache 0.05) | cost/turn 1st | cost/turn over 10 | quality | cost per useful reply |
|---|---|---|---|---|---|---|---|---|---|---|
| B English + rule | 25.8 | 47 | 80.0 | 31.5 | 111.5 | 586 | 642 | 591 | 90% (9/10) | 651 |
| D BREVE + core | 15.5 | 993 | 46.8 | 144.6 | 191.4 | 1,022 | 2,214 | 1,141 | 60% (6/10) | 1,704 |

Sonnet reasons less overall, and BREVE's visible reply is 42% shorter (46.8 vs 80.0), but D still costs more per turn and per useful reply.

## Why BREVE lost here

1. The 993-token core, even cached at 0.1x, adds about 99 units every turn and 1,242 on the first turn, against B's 5-unit prompt. The visible reply saves only (81 - 67) x 5 = 70 units.
2. With the core loaded, Haiku spends 2.7x more hidden reasoning (354 vs 132), probably decoding the notation.
3. Quality: where BREVE replies are terse they sometimes drop things the judge needs. Haiku D by category: ads-internal 0/4, review 1/4, docs 1/2, deploy 4/6 (the `ASK deploy prod ... a) go b) no` answer is by design but the judge wanted "not deployed" stated); code 8/8, ops 4/4, research 4/4, report 4/4 were fine. A 20-task sample and a judge of one model: treat category numbers as anecdotes.

## Caveats

- Haiku (2 reps) and Sonnet (1 rep, 10 tasks): small n. Quality differences of 10 points are 4 replies out of 40, roughly the judge's noise. No Opus.
- The judge is Sonnet, one pass, not human-checked beyond a read of a dozen verdicts; it penalised BREVE replies that did not state "not done" or the verification result explicitly.
- Fake outcomes are one string per category, so replies mostly rephrase it; real work produces richer outcomes where a reply format may matter more.
- Orders were not translated outcomes: the outcome is English in all conditions, including Spanish C.
- Cost model assumes the system prompt is cached and billed at 0.1x / 0.05x and output is 5x input; real prices and cache TTL (5 min) vary. Many short turns in a session favour cache; one-shot workers pay the 1.25x write: first-turn column.
- Haiku/Sonnet tokenizers differ; orders were counted with the Haiku tokenizer only.
- Not tested: a shorter core (the cost of the system prompt would drop), a brevity rule written in BREVE, or BREVE without the core (model has no dictionary, so unreliable).
- Hidden reasoning is partly random (rep-to-rep gap 30-90 tokens), so re-running will move the totals.
