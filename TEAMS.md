# BREVE for teams / BREVE en equipos

Several people and several agents share one project.

- **One owner per decision.** `go` counts only from a human's own message; define in the project who may give it for each risky action (deploy, spend, publish).
- **Ids.** Every task has `id:`; replies carry it; `stop id:` and `undo id:` act on one task.
- **Shared log.** `BREVE-LOG.md`: one line per task, claim and lock lines (`lock f:`), unanswered `ASK` resurface.
- **Roles.** Orchestrator, worker, reviewer; the reviewer is never the maker. `OBJ` against `OBJ`: orchestrator or owner decides.
- **Policies to write down** in the project rules: who can `go`, which models for which work, budget per task (`$:` `tok:`), which actions are always logged, where secrets live (named, never copied).
- **Onboarding.** New people read `LEARN.md` first; until they do, answer them in plain language (see "When NOT to use BREVE").
- **Modules.** Import only the ones the team needs; keep project aliases in `.breve/local.md`.
