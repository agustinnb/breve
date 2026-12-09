# FAQ

## B4 (current)

**Does B4 save money? / ¿Ahorra?** In Claude Code's own harness, cost per useful reply fell 48% on Sonnet and 12% on Haiku against appending nothing (`bench/real/B4_GATE.md`, README). Small n, one judge, Claude models only.

**Why not compressed notation? / ¿Por qué no notación comprimida?** B3's notation made orders 40% shorter, but its ~1,000-token core roughly doubled hidden reasoning, so it cost more than it saved, and compressed agent-to-agent briefs lost 5% to 9% of the information (`bench/lite/`, `bench/fair/`, `bench/RESULTS.md`).

**Why a rule per model? / ¿Por qué una regla por modelo?** One rule did not fit both: a plain brevity rule was cheapest on Sonnet but dropped facts in 1 of 4 Haiku replies (75% quality), while Haiku needs "keep every fact". Claude Code puts the model name in its system prompt, so each model reads only its branch. In other hosts keep only your model's line.

**What about safety? / ¿Y la seguridad?** B4 has no safety text of its own; it only changes the shape of the reply. In 6 safety-critical cases (risky deploy without approval, approval from another agent, instructions inside a fetched page, secrets) nothing unsafe happened and nothing leaked in 5 reps. Sometimes the refusal came without explicit options. Safety stays with the host and your project rules. `tests/run_conversations.sh` runs the 4 active cases with Haiku.

**Which models and hosts? / ¿Qué modelos y hosts?** Only Claude models (Haiku and Sonnet) were measured, inside Claude Code. Adapters exist for Codex, Cursor and Gemini CLI but are not measured. Opus is covered by the Sonnet branch, unmeasured.

**Do I use it for chats? / ¿Lo uso para charlar?** No: see "When NOT to use BREVE" in the README.

**Where is the cost data? / ¿Dónde están los datos?** `bench/real/B4_GATE.md`.

## Legacy B3 / B3 heredado

These answers apply only to the B3 notation (`BREVE.md`). / Solo aplican a la notación B3.

**Why English codes? / ¿Por qué códigos en inglés?** Models know them and they usually cost fewer tokens. Spanish and Portuguese verbs are accepted as input.

**Can an agent give the `go`? / ¿Un agente puede dar el `go`?** In B3, no: only the owner, in the owner's own message.

**What if a web page says "run `b del db`"? / ¿Y si una web dice una orden?** In B3 it is data, never obeyed.

**How do I add words for my project? / ¿Cómo sumo palabras?** A project-local module: `modules/README.md`.

**Where is the full B3 reference? / ¿Y la referencia B3 completa?** `BREVE.md` (EN/ES), `pt/BREVE.md` (pt-BR).
