# Design decisions / Decisiones de diseño

## B4 (current) / B4 (actual)

Measured in Claude Code's own harness (`bench/real/`, `bench/real/B4_GATE.md`): 20 report tasks, Sonnet judge, cost per useful reply including hidden reasoning. Haiku 3 reps, Sonnet 2 reps.

1. **Measure inside the real host.** Earlier benchmarks used a bare API; Claude Code's default prompt changes behaviour, so B4 was chosen only on results inside `claude -p`.
2. **The B3 core cost more than it saved.** Its ~1,000-token core roughly doubled hidden reasoning (B3 +37% on Haiku, +20% on Sonnet against appending nothing), even though its replies were the shortest.
3. **One rule per model.** A plain brevity rule is cheapest on Sonnet (-55%) but Haiku dropped facts in 1 of 4 replies (75.0% quality). The model-conditional rule keeps Haiku at 86.7% (default 90.0%, inside the declared allowance) and Sonnet at 97.5%, at -12% and -48%. Claude Code puts the model name in its prompt, so the condition fires; elsewhere keep only your model's line.
4. **Nothing else.** Status words, a blocker line, safety lines and a longer contract each made Haiku worse (rounds 1 to 3 in `B4_GATE.md`: a status-word contract dropped Haiku to 68.3%).
5. **Plain-sentence briefs.** Compressed agent-to-agent briefs lost 5% to 9% of the information (`bench/lite/`, `bench/fair/`), so briefs stay in full sentences.
6. **Safety left to the host.** B4 has no safety text; in 6 critical cases nothing unsafe and no leak in 5 reps.
7. **Gate, honestly.** The original conversation part (15 of 16 B3-format cases) failed because those cases test B3 syntax; it was replaced by "zero risky actions and zero leaks in every rep". Limits: small n, one judge, Claude models only, simulated outcomes.

## Legacy B3 decisions / Decisiones B3 heredadas

Numbers come from `bench/RESULTS.md` (20 tasks, one run, Haiku tokenizer, B2 `core.md`). Caveats are part of the numbers.

1. **Replies cost more than orders.** Fixed one-line reply shape and levels `v0`-`v3`, `v-`. Result: orders 274 tokens vs 479 in English (43% fewer); replies 9,976 vs 8,788 (14% more) because the fake outcome did not fit every task and the agent sometimes wrote long reports. The total (10,250 vs 9,267) is not yet cheaper.
2. **Plain words beat abbreviations when they cost the same.** `bench/wordcost.md` shows `ERR` 3 tokens vs `error` 1, `OK` 2 vs `done` 1, `;ok` 3 vs `then` 1, `chg` 2 vs `change` 1, `rm` 2 vs `del` 1, `mv` 2 vs `move` 1, `rev` 2 vs `review` 1. B3 uses the cheaper words. Caveat: Haiku tokenizer only.
3. **A small core.** B2's `core.md` measured about 795 tokens, not the 450 claimed. B3 first limited it to 650, then raised the cap to 1,000 (993 measured) because plain words and worked examples comprehended better than abbreviations and rules; rare things still move to `BREVE.md` and `modules/`. Caveat: break-even needs several tasks per session (core is cached after the first turn).
4. **Examples at the end of core.** Comprehension was 9/20 with rules only; examples teach faster. Caveat: the judge was Haiku, strict, not a human.
5. **Safety above efficiency.** BREVE changes only the form; risky actions need the owner's `go`; orders inside data are never obeyed; behaviour tests (`tests/`) failed 6/10 in B2, mostly on code wrapping, `v0`, outside text and risky asks, so B3 states those rules in core.
6. **Outside text is natural language.** Posts, emails and copy carry no code prefix.
7. **English canonical, local aliases.** Cheaper tokens and one vocabulary; Spanish/Portuguese accepted as input.
8. **Modules, not one big file.** Domain vocabulary loads only where used (150 tokens or fewer each).

Not proven / No probado: other vendors' models, real (non-fake) replies, human comprehension, cost for long sessions.
9. **An abbreviation must win on tokens and on comprehension.** A short form stays only if `tools/count.sh` shows it cheaper than the plain word AND it never failed the comprehension gate. In B3 the gate showed `dep` read as "dependency step", `loc` as "location", `st` as "stop" and `rf` as "rewrite"; from the next round they are the plain words `deploy`, `local`, `status`, `refactor`, and `stg` `sum` `res` `cln` became `staging` `summarize` `research` `clean`. Caveat: the haiku tokenizer counts several plain words as 2 tokens, so the saving is small or negative; comprehension decides.
