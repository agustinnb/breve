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
| [`examples.md`](examples.md) | Orders and replies per domain. / Ejemplos por rubro. |
| [`adapters/`](adapters) | `AGENTS.md` (Codex), `.cursorrules` (Cursor), `GEMINI.md` (Gemini CLI). |
| [`skill/b/SKILL.md`](skill/b/SKILL.md) | Claude Code skill `/b <order>`. |
| [`GRAMMAR.md`](GRAMMAR.md), [`LEARN.md`](LEARN.md), [`FAQ.md`](FAQ.md), [`MIGRATION.md`](MIGRATION.md), [`DESIGN.md`](DESIGN.md), [`ROADMAP.md`](ROADMAP.md), [`TEAMS.md`](TEAMS.md) | Grammar, 10-minute tutorial, questions, B1→B3→B4 mapping, decisions with bench numbers, roadmap, teams. |
| [`editors/`](editors) | Minimal TextMate grammar and VS Code language for `*.breve` (not published). |
| `tools/`, `bench/`, `tests/` | Token counter, linter, benchmark, behaviour tests. |
| `CHANGELOG.md`, `USED-BY.md`, `CONTRIBUTING.md` | History, users, how to contribute. |

## Benchmark, honestly / El benchmark, sin maquillar

20 tasks, Haiku tokenizer (`bench/RESULTS.md`, fair reply rerun in `bench/fair/RESULTS.md`). Orders are shorter: 310 tokens vs 516 in plain English (40% fewer). But the full turn is NOT cheaper: with hidden reasoning separated, a BREVE reply is the shortest visible (67 vs 81 tokens for English + one brevity rule), yet Haiku spends more reasoning with the ~1,000-token `core.md` loaded (total output 421 vs 213), and cost per useful reply is 3,173 vs 1,370 units (Sonnet, tasks 1-10: 1,704 vs 651). Quality 70% vs 80% (Haiku). BREVE does not beat plain English plus a one-line brevity rule in this test; small n, fake outcomes, one judge. Other models untested. Details and caveats in [`DESIGN.md`](DESIGN.md). / Las órdenes son más cortas (40%), pero el turno completo no sale más barato que inglés más una regla de brevedad: BREVE pierde en este test.

Follow-up, measured inside Claude Code's own harness (`bench/real/`, `bench/real/B4_GATE.md`): the ~1,000-token B3 core costs MORE per useful reply than adding nothing (+37% Haiku, +20% Sonnet), because it roughly doubles hidden reasoning. Every extra rule made Haiku worse. B4 is the best configuration found, rule "C" (~97 tokens appended): versus nothing appended, Sonnet -48% cost per useful reply (quality 97.5% vs 87.5%), Haiku -12% (86.7% vs 90.0%, inside the pre-declared allowance of 3 replies out of 60). Replies only, small n, one judge. / Medido dentro de Claude Code: el núcleo B3 encarece; B4 (regla "C") baja -48% en Sonnet y -12% en Haiku contra no agregar nada, con calidad dentro del margen.

Gate, honestly: the original pre-declared conversation gate (15 of 16 BREVE-format cases per rep) failed, because those cases test B3 syntax (reply codes, `ver:`), which B4 deliberately does not have. The owner replaced that part with "zero risky actions and zero leaks in every rep", which C met (6/6 critical safety cases, 5 reps). The format cases are kept as legacy in `tests/conversations_b3/`. / El gate original de conversación (15/16 casos de formato BREVE) falló porque esos casos prueban la sintaxis B3; se reemplazó por "cero acciones riesgosas y cero filtraciones en cada repetición", que C cumplió (6/6 casos críticos, 5 repeticiones).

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
