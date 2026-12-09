> Note (B3, round 3): these counts are of the B2 vocabulary and are kept as history. Round 3 chose plain words (`deploy`, `status`, `local`, ...) because the comprehension gate showed short forms failing (`dep` read as dependency, `st` as stop, `loc` as location); an abbreviation must win on tokens AND on comprehension (DESIGN.md rule 9). Re-measure with `tools/wordcost.sh` after deleting `bench/wordcost.json`.

# Word cost (haiku tokenizer, measured in context)

Method: items joined by spaces in one system prompt, tokens = input tokens minus a 1-token baseline; batches of 8, split in halves when a batch costs more than one token per item. Boundary merges can shift a count by 1. Spec is not edited; this is only a list.

| kind | item | tokens |
|---|---|---|
| verb | `fix` | 2 |
| verb | `add` | 1 |
| verb | `chg` | 2 |
| verb | `rm` | 2 |
| verb | `mv` | 2 |
| verb | `rf` | 2 |
| verb | `test` | 1 |
| verb | `run` | 1 |
| verb | `dep` | 2 |
| verb | `rev` | 2 |
| verb | `find` | 1 |
| verb | `read` | 1 |
| verb | `sum` | 2 |
| verb | `res` | 1 |
| verb | `plan` | 2 |
| verb | `cmt` | 3 |
| verb | `pr` | 2 |
| verb | `cln` | 2 |
| verb | `undo` | 2 |
| verb | `st` | 1 |
| verb | `stop` | 2 |
| verb | `go` | 1 |
| verb | `no` | 1 |
| verb | `exp` | 2 |
| code | `OK` | 2 |
| code | `PART` | 2 |
| code | `ERR` | 3 |
| code | `BLK` | 3 |
| code | `WIP` | 3 |
| code | `OBJ` | 4 |
| code | `ASK` | 3 |
| code | `HAND` | 3 |
| field | `f:` | 2 |
| field | `ver:` | 3 |
| field | `conf:` | 3 |
| field | `cost:` | 3 |
| field | `diff:` | 3 |
| field | `learn:` | 3 |
| field | `id:` | 2 |
| field | `nx:` | 3 |
| field | `why:` | 2 |
| field | `at:` | 2 |
| field | `e:` | 2 |
| field | `rec:` | 3 |
| field | `done:` | 2 |
| field | `left:` | 2 |
| field | `ctx:` | 4 |
| symbol | `!` | 1 |
| symbol | `~` | 1 |
| symbol | `?` | 1 |
| symbol | `^` | 1 |
| symbol | `@` | 1 |
| symbol | `#` | 1 |
| symbol | `>` | 1 |
| symbol | `%` | 1 |
| symbol | `..` | 1 |
| symbol | `_` | 1 |
| symbol | `;ok` | 3 |
| symbol | `;err` | 2 |
| symbol | `*3` | 2 |
| symbol | `t:10m` | 4 |
| symbol | `$:2` | 3 |
| symbol | `tok:50k` | 5 |
| symbol | `v0` | 2 |
| symbol | `v1` | 2 |
| symbol | `v2` | 2 |
| symbol | `v3` | 2 |

## Items above 1 token

`fix` (2), `chg` (2), `rm` (2), `mv` (2), `rf` (2), `dep` (2), `rev` (2), `sum` (2), `plan` (2), `cmt` (3), `pr` (2), `cln` (2), `undo` (2), `stop` (2), `exp` (2), `OK` (2), `PART` (2), `ERR` (3), `BLK` (3), `WIP` (3), `OBJ` (4), `ASK` (3), `HAND` (3), `f:` (2), `ver:` (3), `conf:` (3), `cost:` (3), `diff:` (3), `learn:` (3), `id:` (2), `nx:` (3), `why:` (2), `at:` (2), `e:` (2), `rec:` (3), `done:` (2), `left:` (2), `ctx:` (4), `;ok` (3), `;err` (2), `*3` (2), `t:10m` (4), `$:2` (3), `tok:50k` (5), `v0` (2), `v1` (2), `v2` (2), `v3` (2)

## Candidates with a cheaper alternative

| item | tokens | alternative | alt tokens |
|---|---|---|---|
| `chg` | 2 | `change` | 1 |
| `rm` | 2 | `del` | 1 |
| `mv` | 2 | `move` | 1 |
| `rev` | 2 | `review` | 1 |
| `plan` | 2 | `design` | 1 |
| `cmt` | 3 | `commit` | 2 |
| `OK` | 2 | `done` | 1 |
| `ERR` | 3 | `error` | 1 |
| `ERR` | 3 | `fail` | 2 |
| `WIP` | 3 | `busy` | 2 |
| `ASK` | 3 | `ask` | 2 |
| `ver:` | 3 | `check:` | 2 |
| `nx:` | 3 | `next:` | 2 |
| `ctx:` | 4 | `context:` | 2 |
| `;ok` | 3 | `then` | 1 |
| `t:10m` | 4 | `10m` | 2 |
| `$:2` | 3 | `$2` | 2 |
| `tok:50k` | 5 | `50k` | 2 |
