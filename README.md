# BREVE

A short, bilingual (English/Spanish) protocol for giving orders to AI agents and for agents talking to each other, built to spend fewer tokens without losing clarity. Made for Claude Code; usable by any agent that reads the dictionary. Current version: B3.

Un protocolo corto y bilingüe (español/inglés) para darles órdenes a agentes de IA y para que los agentes hablen entre ellos, pensado para gastar menos tokens sin perder claridad. Versión actual: B3.

## Example / Ejemplo

```
you:   b fix login 500 #shop staging | ~db !test %npm test
agent: done fix login 500 | f: app/auth.ts:42 | ver: npm test 118/118
```

## Files / Archivos

| File | Purpose / Para qué |
|---|---|
| [`core.md`](core.md) | The subset agents always load: 1,000 tokens or fewer (993 measured; B2 was about 795; limit measured with `tools/count.sh`, Haiku tokenizer). / Lo que se carga siempre. |
| [`BREVE.md`](BREVE.md) | Full bilingual reference, load on demand. / Referencia completa. |
| [`pt/BREVE.md`](pt/BREVE.md) | Portuguese (pt-BR) reference. |
| [`modules/`](modules) | Domain vocabulary (dev, data, ops, marketing, sales, support, finance, design, media, privacy-legal), 150 tokens or fewer each. |
| [`examples.md`](examples.md) | Orders and replies per domain. / Ejemplos por rubro. |
| [`adapters/`](adapters) | `AGENTS.md` (Codex), `.cursorrules` (Cursor), `GEMINI.md` (Gemini CLI). |
| [`skill/b/SKILL.md`](skill/b/SKILL.md) | Claude Code skill `/b <order>`. |
| [`GRAMMAR.md`](GRAMMAR.md), [`LEARN.md`](LEARN.md), [`FAQ.md`](FAQ.md), [`MIGRATION.md`](MIGRATION.md), [`DESIGN.md`](DESIGN.md), [`ROADMAP.md`](ROADMAP.md), [`TEAMS.md`](TEAMS.md) | Grammar, 10-minute tutorial, questions, B1→B3 mapping, decisions with bench numbers, roadmap, teams. |
| [`editors/`](editors) | Minimal TextMate grammar and VS Code language for `*.breve` (not published). |
| `tools/`, `bench/`, `tests/` | Token counter, linter, benchmark, behaviour tests. |
| `CHANGELOG.md`, `USED-BY.md`, `CONTRIBUTING.md` | History, users, how to contribute. |

## Benchmark, honestly / El benchmark, sin maquillar

20 tasks, Haiku tokenizer (`bench/RESULTS.md`, fair reply rerun in `bench/fair/RESULTS.md`). Orders are shorter: 310 tokens vs 516 in plain English (40% fewer). But the full turn is NOT cheaper: with hidden reasoning separated, a BREVE reply is the shortest visible (67 vs 81 tokens for English + one brevity rule), yet Haiku spends more reasoning with the ~1,000-token `core.md` loaded (total output 421 vs 213), and cost per useful reply is 3,173 vs 1,370 units (Sonnet, tasks 1-10: 1,704 vs 651). Quality 70% vs 80% (Haiku). BREVE does not beat plain English plus a one-line brevity rule in this test; small n, fake outcomes, one judge. Other models untested. Details and caveats in [`DESIGN.md`](DESIGN.md). / Las órdenes son más cortas (40%), pero el turno completo no sale más barato que inglés más una regla de brevedad: BREVE pierde en este test.

Follow-up, measured inside Claude Code's own harness (`bench/real/`, `bench/real/B4_GATE.md`): the ~1,000-token B3 core costs MORE per useful reply than adding nothing (+37% Haiku, +20% Sonnet), because it roughly doubles hidden reasoning. Every extra rule made Haiku worse. The best configuration found is a short model-conditional reply rule ("C", ~90 tokens): -48% cost per useful reply on Sonnet and -12% on Haiku versus Claude Code's default, quality within judge noise, nothing unsafe in any run. It is not adopted yet as B4. / Medido dentro de Claude Code: el núcleo B3 encarece; lo mejor encontrado es una regla corta condicionada al modelo (-48% Sonnet, -12% Haiku), todavía no adoptada.

## Design choices / Decisiones de diseño

- **Replies cost more than orders.** Output tokens are priced higher than input, so `v0`-`v3` cap reply length and replies have a fixed one-line shape. / Las respuestas cuestan más que las órdenes.
- **No invented codes.** Short words and symbols models already know; rare strings split into more tokens and get misread. / Sin códigos inventados.
- **English canonical words, Spanish accepted as input.** / Palabras canónicas en inglés, español aceptado como entrada.
- **Safety first.** BREVE changes only the form; risky actions always need the human owner's `go`. / BREVE solo cambia la forma.
- **Internal only.** Anything published stays natural language. / Solo interno.

## Install in Claude Code / Instalar

```sh
curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/core.md -o ~/.claude/breve.md
printf '\n@~/.claude/breve.md\n' >> ~/.claude/CLAUDE.md
```

New sessions and subagents load it automatically. For one project only, put the import line in that project's `CLAUDE.md`. / Para un solo proyecto, la línea de import va en su `CLAUDE.md`.

Skill (`/b <order>`, loads the full reference on demand):

```sh
mkdir -p ~/.claude/skills/b
curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/skill/b/SKILL.md -o ~/.claude/skills/b/SKILL.md
curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/BREVE.md -o ~/.claude/skills/b/BREVE.md
```

Other agents / Otros agentes: copy the file from [`adapters/`](adapters): `AGENTS.md` to the repo root for Codex, `.cursorrules` for Cursor, `GEMINI.md` for Gemini CLI. Any other agent: paste `core.md` into its system prompt or rules file.

## When NOT to use BREVE / Cuándo NO usar BREVE

- One-off chats: the savings do not repay the setup. / Charlas sueltas.
- Delicate or emotional topics. / Temas delicados o emocionales.
- Anything where tone matters. / Todo donde el tono importa.
- People new to it: they will not read the replies easily. / Gente que recién lo conoce.
- Anything published or sent outside: write natural language. / Todo lo que se publica o sale afuera.

## Badge / Insignia

Using BREVE? Add to your README / ¿Usás BREVE? Sumá a tu README:

```md
[![BREVE B3](https://img.shields.io/badge/protocol-BREVE%20B3-blue)](https://github.com/agustinnb/breve)
```

From a checkout: `./install.sh [--skill] [--module <name>]` installs core (and the skill or modules) into `~/.claude` idempotently; `tools/doctor.sh` checks the install. / Desde un checkout: `./install.sh`; `tools/doctor.sh` verifica la instalación.

## Contributors / Colaboradores

Everyone who opened an issue or a pull request: thank you. Add yourself in [`USED-BY.md`](USED-BY.md) or your PR. / Gracias a quienes abrieron issues o PR.

## Contributing / Contribuir

See [CONTRIBUTING.md](CONTRIBUTING.md). / Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
