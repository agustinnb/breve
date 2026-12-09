# Migration B3 → B4 / Migración

B4 replaces the whole B3 core with [`core.md`](core.md) (about 100 tokens: a one-line reply rule per model, plus plain-sentence briefs between agents). There are no codes, verbs or fields to translate.

Steps / Pasos:
1. Replace the contents of the file you import (`~/.claude/breve.md` in Claude Code) with the new `core.md`. Install is unchanged: `./install.sh`, or the two lines in the README. Remove any `@~/.claude/breve/modules/*.md` imports; the modules are B3 vocabulary.
2. Outside Claude Code, keep only the line for the model you use.
3. B3 messages (`done`, `ASK`, `ver:`) stay readable, but B4 does not require them. Safety (approvals for risky actions, injected instructions) is left to the host and your project rules.

Why / Por qué: the B3 core cost more per useful reply than appending nothing; B4 cost 48% less on Sonnet and 12% less on Haiku. See `bench/real/B4_GATE.md` and the CHANGELOG.

# Legacy: Migration B1 → B2 → B3

| Item | B1 | B2 | B3 |
|---|---|---|---|
| success code | `OK` | `OK` | `done` |
| failure code | `ERR` | `ERR` (`at:` `e:` required) | `error` (`at:` `e:` required) |
| chain on success / failure | n/a | `;ok` / `;err` | `then` / `else` |
| change | `chg` | `chg` | `change` |
| delete | `rm` | `rm` | `del` |
| move | `mv` | `mv` | `move` |
| review | `rev` | `rev` | `review` |
| deploy / refactor / summarize / research / clean / status | `dep` `rf` `sum` `res` `cln` `st` | same | `deploy` `refactor` `summarize` `research` `clean` `status` (plain words) |
| scopes | `stg` `loc` | same | `staging` `local` |
| new codes | | `OBJ` `HAND` | `NOOP` `ACK` |
| `done` without `ver:` | n/a | n/a | counts as `PART` |
| `v0` | code only | code only | bare result only (no code, no fields) |
| reply wrapped in backticks | allowed | allowed | never |
| `go` | n/a | explicit for risky | only from the owner's own message |
| loaded file | `BREVE.md` | `core.md` (about 795 tokens measured) | `core.md` (1,000 tokens or fewer; 993 measured) |

Steps / Pasos: replace the codes above in your own files and `BREVE-LOG.md`; reinstall `core.md`; import modules you need. Old B2 messages are still readable by agents, but new messages use the B3 codes. / Reemplazar los códigos en tus archivos; reinstalar `core.md`; importar los módulos.
