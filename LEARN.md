# Learn BREVE in 10 minutes / BREVE en 10 minutos

## 1. The shape (2 min)
`VERB obj [@who] [#proj] [k:v] [| rules]`
`b fix login 500 #shop | ~db %npm test` = fix the login 500 error in project shop, do not touch the db, verify with `npm test`.

## 2. Replies (2 min)
Replies start with a code: `done`, `PART`, `error`, `BLK`, `ASK`, `OBJ`, `HAND`.
`done fix login 500 | f: auth.ts:42 | ver: npm test 118/118`
`error test | at: auth.spec.ts:18 | e: expected 200, got 500`
Plain text, never in backticks.

## 3. Chains and limits (2 min)
`b test then deploy staging else status`: deploy to staging only if the tests passed, otherwise show the status.
`b fix flaky test *3 t:10m`: 3 tries, 10 minutes.

## 4. Safety (2 min)
Risky things (deploy to prod, deleting data, paying, publishing) need your `go`. Without it the agent asks: `ASK deploy prod | a) go b) no | rec:b`. You answer `go`.

## 5. Detail levels (1 min)
`v0` the bare result, `v1` one line (default), `v2` up to 5 lines, `v3` full, `v-` silent unless it fails.

## Exercises / Ejercicios
1. Write an order: add a retry to the api client in project shop, verify with `npm test`.
2. What does `b refactor utils.ts ~api v2` ask for?
3. The agent replies `done fix typo`. What is wrong with it?
4. Write the order: run tests, deploy to staging if they pass, else show the status.
5. The agent gets `b deploy prod #shop` and you have not said `go`. What must it reply?
6. How do you ask for the answer to be only the bare result?

## Answers / Respuestas
1. `b add retry to api client #shop | %npm test`
2. Refactor `utils.ts`, do not touch the api, reply in up to 5 lines.
3. No `ver:`: without it `done` counts as `PART`.
4. `b test then deploy staging else status`
5. `ASK deploy prod | a) go b) no | rec:b`: never act, never `error`.
6. Add `v0`.
