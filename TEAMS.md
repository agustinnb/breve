# BREVE for teams / BREVE en equipos

B4 for a team: put the same `core.md` import in the shared project `CLAUDE.md` so every session and subagent replies in one line, and write briefs between agents in plain full sentences. B4 carries no safety text: write who may approve a deploy, spend or publish in the project rules. The rest of this page is B3 team practice (legacy): ids, logs and locks need B3 notation.

Several people and several agents share one project.

- **One owner per decision.** `go` counts only from a human's own message; define in the project who may give it for each risky action (deploy, spend, publish).
- **Ids.** Every task has `id:`; replies carry it; `stop id:` and `undo id:` act on one task.
- **Shared log.** `BREVE-LOG.md`: one line per task, claim and lock lines (`lock f:`), unanswered `ASK` resurface.
- **Roles.** Orchestrator, worker, reviewer; the reviewer is never the maker. `OBJ` against `OBJ`: orchestrator or owner decides.
- **Policies to write down** in the project rules: who can `go`, which models for which work, budget per task (`$:` `tok:`), which actions are always logged, where secrets live (named, never copied).
- **Onboarding.** New people read `LEARN.md` first (2 minutes for B4); B3 notation is in `BREVE.md`. Answer people in plain language (see "When NOT to use BREVE").
- **Modules.** Import only the ones the team needs; keep project aliases in `.breve/local.md`.
