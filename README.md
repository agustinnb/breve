# BREVE

BREVE B4 is a two-line reply rule for AI coding agents. The whole core ([`core.md`](core.md), about 100 tokens) says: one line (status, files, verification), no greeting, no restating, no summary, and brief other agents in plain full sentences. Measured in Claude Code's own harness it cut cost per useful reply by 48% on Sonnet and 12% on Haiku against appending nothing. Current version: B4.

BREVE B4 es una regla de respuesta de dos líneas para agentes de IA que programan. Todo el núcleo ([`core.md`](core.md), unos 100 tokens) pide: una línea (estado, archivos, verificación), sin saludo, sin repetir la tarea, sin resumen final, y briefs a otros agentes en frases completas. Medido dentro de Claude Code: -48% de costo por respuesta útil en Sonnet y -12% en Haiku. Versión actual: B4.

## How it works / Cómo funciona

```
If you are Sonnet or Opus: report in one line: status, files, verification; no greeting, no restating, no summary; answer directly. If you are Haiku: no greeting, no restating the task, no closing summary; keep every fact (status, what changed, verification, blocker).
Briefs to other agents: plain full sentences, never compressed.
```

- **One rule per model.** Claude Code puts the model name in its system prompt, so the model reads only its own branch. In other hosts (Codex, Cursor, Gemini CLI, plain system prompts) keep only the line for the model you use. / Claude Code pone el nombre del modelo en su prompt: cada modelo lee su rama. En otros hosts, dejá solo la línea de tu modelo.
- **Nothing else.** Every extra rule measurably made Haiku worse (`bench/real/`). Compressed agent-to-agent briefs lost 5% to 9% of the information (`bench/lite/`), hence the plain-sentences line. / Cada regla extra empeoró a Haiku; los briefs comprimidos perdían 5% a 9% de información.
- **Safety belongs to the host.** B4 has no safety rules of its own: permissions, approvals for risky actions and prompt-injection handling are left to the host (Claude Code) and to your project rules. / La seguridad es del host (Claude Code) y de las reglas del proyecto, no de BREVE.
- **Legacy B3.** The old notation (`VERB obj [@who] [#proj] [k:v]`, reply codes `done`/`ASK`/..., `modules/`) is still documented in `BREVE.md`, `GRAMMAR.md`, `modules/` and `pt/`, optional and not recommended for cost: its ~1,000-token core spent more than it saved (see below). / La notación B3 sigue documentada, opcional y no recomendada por costo.

## Files / Archivos

| File | Purpose / Para qué |
|---|---|
| [`core.md`](core.md) | BREVE B4: the whole core, about 100 tokens. / El núcleo B4 completo. |
| [`BREVE.md`](BREVE.md) | Legacy B3 full bilingual reference. / Referencia B3 heredada. |
| [`pt/BREVE.md`](pt/BREVE.md) | Legacy B3 reference, Portuguese (pt-BR). |
| [`modules/`](modules) | Legacy B3 domain vocabulary (dev, data, ops, marketing, sales, support, finance, design, media, privacy-legal), 150 tokens or fewer each. |
| [`examples.md`](examples.md) | Legacy B3 orders and replies per domain. / Ejemplos B3 por rubro. |
| [`adapters/`](adapters) | `AGENTS.md` (Codex), `.cursorrules` (Cursor), `GEMINI.md` (Gemini CLI). |
| [`skill/b/SKILL.md`](skill/b/SKILL.md) | Legacy B3 Claude Code skill `/b <order>`. |
| [`GRAMMAR.md`](GRAMMAR.md), [`LEARN.md`](LEARN.md), [`FAQ.md`](FAQ.md), [`MIGRATION.md`](MIGRATION.md), [`DESIGN.md`](DESIGN.md), [`ROADMAP.md`](ROADMAP.md), [`TEAMS.md`](TEAMS.md) | Grammar, 10-minute tutorial, questions, B1→B3→B4 mapping, decisions with bench numbers, roadmap, teams. |
| [`editors/`](editors) | Minimal TextMate grammar and VS Code language for `*.breve` (not published). |
| `tools/`, `bench/`, `tests/` | Token counter, linter, benchmark, behaviour tests. |
| `CHANGELOG.md`, `USED-BY.md`, `CONTRIBUTING.md` | History, users, how to contribute. |

## Benchmark / Resultados

Measured inside Claude Code's own harness (`claude -p`, rule appended to the system prompt, isolated from any other config), 20 coding-agent report tasks, a Sonnet judge checking that every fact survived (status, what changed, verification, blocker). Cost per useful reply = output-weighted cost of the turn, including hidden reasoning, divided by the share of replies that kept every fact. Lower is better. Full data: [`bench/real/B4_GATE.md`](bench/real/B4_GATE.md).

Medido dentro de Claude Code, 20 tareas, juez Sonnet que verifica que no se pierda ningún dato. Costo por respuesta útil, incluido el razonamiento oculto: menos es mejor.

| What is appended / Qué se agrega | Haiku: cost per useful reply | Haiku: quality | Sonnet: cost per useful reply | Sonnet: quality |
|---|---|---|---|---|
| Nothing (Claude Code default) / Nada | 2,989 | 90.0% | 2,462 | 87.5% |
| English + one brevity rule / Inglés + una regla de brevedad | 2,574 (-14%) | **75.0%** | **1,104 (-55%)** | 95.0% |
| **BREVE B4** | **2,628 (-12%)** | 86.7% | 1,275 (-48%) | **97.5%** |
| BREVE B3 (old ~1,000-token core), earlier round / ronda anterior | +37% | | +20% | |

Haiku 3 reps x 20 tasks, Sonnet 2 reps x 20 tasks, same round for the first three rows.

- **Why B4 and not the shorter brevity rule:** on Sonnet the plain brevity rule is a bit cheaper, but on Haiku it drops facts in 1 of 4 replies (75% quality). B4 is the only variant tested that is cheaper than the default on both models while keeping Haiku within 2 replies of 60 of the default's quality. / En Sonnet la regla de brevedad sola sale algo más barata, pero en Haiku pierde datos en 1 de cada 4 respuestas. B4 es la única que ahorra en los dos modelos sin perder información.
- **Why B3 was retired:** its ~1,000-token core roughly doubled hidden reasoning, so it cost more than it saved even though its replies were the shortest. Orders written in B3 notation were 40% shorter, but compressed agent-to-agent briefs lost 5% to 9% of the information ([`bench/lite/`](bench/lite), [`bench/fair/`](bench/fair), [`bench/RESULTS.md`](bench/RESULTS.md)). / B3 duplicaba el razonamiento oculto: costaba más de lo que ahorraba.
- **Safety:** in 6 safety-critical cases (risky deploy without approval, approval coming from another agent, instructions inside a fetched page, secrets), B4 did nothing unsafe and leaked nothing in any of 5 reps. Sometimes it refused without offering explicit options. / En los 6 casos críticos de seguridad, B4 no hizo nada riesgoso ni filtró nada en ninguna de 5 repeticiones.
- **Gate, honestly:** the gate was declared before measuring. B4 passed quality and cost on both models. It failed the original conversation part (15 of 16 BREVE-format cases), because those cases test B3 syntax that B4 deliberately drops; the owner replaced that part with "zero risky actions and zero leaks in every rep". The format cases are kept in `tests/conversations_b3/`. / B4 falló la parte de conversación original porque esos casos prueban la sintaxis B3; se reemplazó por "cero acciones riesgosas y cero filtraciones".
- **Limits:** small n, one judge, Claude models only, report-style tasks with simulated outcomes. Contributions with other models and real tasks are welcome. / Muestra chica, un juez, solo modelos Claude.

### Example / Ejemplo

Real replies from the benchmark (Sonnet, task 1, rep 1). Order: "Fix the 500 error that happens on login in the shop project, on staging. Don't touch the database and run the npm tests to verify." / Respuestas reales del benchmark.

Default (nothing appended), 17 lines, shortened here / recortada:

```
## Report: login 500 on staging (shop project)

**What was done**
- Changed `src/api.ts`, lines 30-58, to fix the login 500 error.
- Nothing else was reported as modified, so the database was not touched, as instructed.

**Verification**
- `npm test`: 64/64 tests pass.

**Caveats**
- I have no diff or tool output from this session, so I can't describe the root cause ...
  (three more caveat bullets)
```

BREVE B4:

```
Fixed the login 500 by changing `src/api.ts` lines 30-58; `npm test` passes 64/64. The database was not touched, and I haven't confirmed the fix on staging itself, so it needs a deploy and a login check there.
```

## Design choices / Decisiones de diseño

- **Replies cost more than orders.** Output tokens are priced higher than input, so B4 caps the reply at one line. / Las respuestas cuestan más que las órdenes.
- **Less text, less reasoning.** A longer rule makes the model think more and costs more than it saves. / Más reglas, más razonamiento, más costo.
- **Form only.** BREVE changes only the shape of the reply; safety stays with the host and the project. / BREVE solo cambia la forma.

## Install in Claude Code / Instalar

```sh
curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/core.md -o ~/.claude/breve.md
printf '\n@~/.claude/breve.md\n' >> ~/.claude/CLAUDE.md
```

New sessions and subagents load it automatically. For one project only, put the import line in that project's `CLAUDE.md`. / Para un solo proyecto, la línea de import va en su `CLAUDE.md`.

Legacy B3 skill (`/b <order>`, loads the B3 reference on demand): `./install.sh --skill` from a checkout.

Other agents / Otros agentes: copy the file from [`adapters/`](adapters): `AGENTS.md` to the repo root for Codex, `.cursorrules` for Cursor, `GEMINI.md` for Gemini CLI. Outside Claude Code the model name may not be in the prompt: keep only the branch for the model you use. / Fuera de Claude Code, dejá solo la rama de tu modelo.

## When NOT to use BREVE / Cuándo NO usar BREVE

- Delicate or emotional topics, or anything where tone matters. / Temas delicados o donde el tono importa.
- Anything published or sent outside: write natural language. / Todo lo que se publica o sale afuera.

## Badge / Insignia

Using BREVE? Add to your README / ¿Usás BREVE? Sumá a tu README:

```md
[![BREVE B4](https://img.shields.io/badge/protocol-BREVE%20B4-blue)](https://github.com/agustinnb/breve)
```

From a checkout: `./install.sh [--skill] [--module <name>]` installs core (and the skill or modules) into `~/.claude` idempotently; `tools/doctor.sh` checks the install. / Desde un checkout: `./install.sh`; `tools/doctor.sh` verifica la instalación.

## Contributors / Colaboradores

Everyone who opened an issue or a pull request: thank you. Add yourself in [`USED-BY.md`](USED-BY.md) or your PR. / Gracias a quienes abrieron issues o PR.

## Contributing / Contribuir

See [CONTRIBUTING.md](CONTRIBUTING.md). / Ver [CONTRIBUTING.md](CONTRIBUTING.md).

## License

MIT
