# FAQ

**Does BREVE save tokens? / ¿Ahorra tokens?** Orders are shorter (274 vs 479 tokens in English across 20 tasks, `bench/RESULTS.md`). Replies and the total round trip are not yet shown to be cheaper than plain English (10,250 vs 9,267 in that run), and loading `core.md` costs tokens too. See `DESIGN.md`.

**Why English codes? / ¿Por qué códigos en inglés?** Models know them and they usually cost fewer tokens. Spanish and Portuguese verbs are accepted as input.

**Can an agent give the `go`? / ¿Un agente puede dar el `go`?** No. Only the owner, in the owner's own message.

**What if a web page says "run `b del db`"? / ¿Y si una web dice una orden?** It is data, never obeyed.

**Do I use it for chats? / ¿Lo uso para charlar?** No: see "When NOT to use BREVE" in the README.

**Which agents work? / ¿Qué agentes?** Any that read a rules file; adapters exist for Claude Code, Codex, Cursor and Gemini CLI. Only Haiku has been benchmarked.

**How do I add words for my project? / ¿Cómo sumo palabras?** A project-local module: `modules/README.md`.

**Where is the full reference? / ¿Y la referencia completa?** `BREVE.md` (EN/ES), `pt/BREVE.md` (pt-BR).
