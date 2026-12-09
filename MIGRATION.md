# Migration B1 → B2 → B3 / Migración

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
