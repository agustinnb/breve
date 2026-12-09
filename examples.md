# BREVE B3 examples / ejemplos
> Legacy B3 notation. The current version is B4: see [core.md](core.md). / Notación B3 heredada; la versión actual es B4.

Order → reply. Free text appears as EN / ES. All internal; nothing here is published copy. / Orden → respuesta. El texto libre va en EN / ES. Todo es interno.

## Code / Código
1. `b add retry to api client #shop | !test %npm test` → `done add retry to api client | f: src/api.ts:30..58 | ver: npm test 64/64 | diff:+22/-3`
2. `b refactor utils/date.ts #shop | ~api %npm test` → `PART refactor utils/date.ts | f: src/utils/date.ts | left: 2 callers use old signature | nx: change callers`
3. `b change button color to brand blue ui | f:src/ui/Button.tsx` → `done change button color | f: src/ui/Button.tsx:12`
4. `b arreglar tipos en f:src/types.ts v0` → `type Id = string;` (code only / solo código)

## Bugs
1. `b fix login 500 #shop staging | ~db %npm test` → `done fix login 500 | f: app/auth.ts:42 | ver: npm test 118/118 | conf:h`
2. `b fix flaky checkout test *3 t:10m` → `BLK fix flaky checkout test | e: fails 1 in 5 after 3 tries | nx: seed fixed clock`
3. `b fix crash on empty cart` → `error fix crash on empty cart | at: cart.ts:77 | e: TypeError: items is undefined`
4. `b fix typo in error message | no db` → `OBJ fix typo | why: message is also asserted in 3 tests / el mensaje también está en 3 tests`

## Deploys / Despliegues
1. `b test then deploy staging else status` → `done deploy staging | ver: tests 118/118, health 200`
2. `b deploy prod #shop` → `ASK deploy prod needs go | a) go b) no | rec:b`
3. `go` → `done deploy prod | ver: health 200, smoke 5/5 | id:7`
4. `b undo last deploy staging` → `done undo deploy staging | ver: rollback to build 212, health 200`

## Reviews / Revisiones
1. `b review pr 31 #api v2` → `done review pr 31 | f: src/auth.ts:42 (missing null check), src/db.ts:9 (n+1) | conf:m`
2. `b review diff _ !security` → `done review diff | e: none blocking | f: .env.example:3 (real-looking key?)`
3. `b review tests f:src/**/*.test.ts v1` → `PART review tests | left: 4 files unread, budget hit`
4. `b review pr 31 $:1` → `BLK review pr 31 | why: budget $1 reached at file 6/9`

## Data / SQL / Datos
1. `b find orders without customer db local v0` → `SELECT o.id FROM orders o LEFT JOIN customers c ON c.id=o.customer_id WHERE c.id IS NULL;`
2. `b run migration 0042 local then test` → `done run migration 0042 | ver: applied, tests 64/64`
3. `b change users.email unique db prod` → `ASK db write in prod needs go | a) go b) no | rec:b`
4. `b summarize slow queries last 24h v2` → `done summarize slow queries | f: reports.sql:1 | ver: 3 queries >2s, top: orders by date 4.1s`

## Research / Investigación
1. `b research passkeys vs password only #shop v2` → `done research passkeys | learn: Baseline since 2024, needs HTTPS | ver: 3 sources`
2. `b research best queue lib for node @h` → `PART research queue lib | left: no benchmark found | conf:l`
3. `b investigar cómo paginar con cursores v1` → `done research cursor pagination | nx: use id + created_at as cursor`
4. `b find "pg-boss" #crm @h > list f:line v0` → `src/queue.ts:12\nsrc/jobs/send.ts:3`

## Reports / Informes
1. `b summarize week #shop v3 > REPORT.md` → `done summarize week | f: REPORT.md | cost: 8k tok`
2. `b summarize errors last deploy v1` → `done summarize errors | e: 14 timeouts at api/orders | at: 14:02..14:20`
3. `b status #shop` → `done status #shop | ver: main green, 2 PRs open, staging ok`
4. `b resumir cambios de hoy v2` → `done summarize changes | f: 6 files | diff:+140/-32`

## Ads / marketing (internal only / solo interno)
Analysis and planning are BREVE; the ad, caption or post itself is natural language in the audience's language. / El análisis y la planificación van en BREVE; el anuncio, caption o post en sí va en lenguaje natural, en el idioma del público.
1. `b summarize campaign A vs B CPA ROAS v2` → `done summarize campaign | ver: A CPA 4.1 ROAS 3.2, B CPA 6.0 ROAS 2.1 | nx: pause B`
2. `b find weak ads in campaign A conf` → `PART find weak ads | left: 3 ads under 1k impressions | conf:m`
3. `b plan 3 hooks for spring sale` → `ASK hooks language | a) EN b) ES | rec:b`
4. `b change budget campaign A +20%` → `ASK paid change needs go | a) go b) no | rec:a`

## Ops / servers / Servidores
1. `b status srv1` → `done status srv1 | ver: cpu 12%, disk 71%, 6 containers up`
2. `b clean docker srv1 ~volumes` → `done clean docker srv1 | ver: freed 3.2 GB, images pruned, volumes untouched`
3. `b del old backups srv1` → `ASK del of data needs go | a) go b) no | rec:b`
4. `b run backup then status else stop` → `error run backup | at: backup.sh:14 | e: no space left on device`

## Docs
1. `b add install section doc | f:README.md` → `done add install section | f: README.md:20..34`
2. `b change README title doc v0` → `# Project name`
3. `b review doc f:docs/**/*.md` → `PART review doc | f: docs/api.md:12 (outdated route) | left: 3 files`
4. `b exp done fix login 500 | f: auth.ts:42 | ver: npm test 118/118` → `Fixed the login 500 error (auth.ts line 42); all 118 tests pass. / Arreglé el error 500 del login (auth.ts línea 42); pasan los 118 tests.`

## Multi-agent handoff / Traspaso entre agentes
1. `B2 id:12 fix login 500 #shop @s | f: app/auth.ts | !test | ~db | %npm test | >rep v1`
2. `done fix login 500 id:12 | f: app/auth.ts:42 | ver: npm test 118/118 | learn: session cookie needs SameSite=Lax`
3. `HAND fix checkout id:13 | done: repro + failing test | left: fix in cart.ts | f: cart.test.ts:20 | ctx: bug only with coupon + 2 items`
4. `OBJ fix login 500 id:12 | why: root cause is in shared auth lib, outside f: scope / la causa está en la lib compartida, fuera de f:`
5. Log line / línea de bitácora: `2026-12-08 id:12 done fix login 500 | f: app/auth.ts:42`

## B3 modifiers / Modificadores B3
1. `b deploy staging dry` → `done deploy staging | unv: not run (dry) | nx: tests, then push build 213`
2. `b fix flaky login ?? ro` → `PART fix flaky login | alt: a) retry b) fix clock | conf:l`
3. `b test v-` → (no reply when tests pass / sin respuesta si pasan) · on failure / si falla: `error test | at: cart.spec.ts:9 | e: timeout`
4. `b pause id:12` → `done pause id:12`
5. `b ^1 fix login 500 ; ^2 fix footer typo` → `done fix login 500 | ver: npm test 118/118` then / luego `done fix footer typo | ver: lint ok`
