BRIEFS = [
{"id": "b1", "plain": """Goal: fix the HTTP 500 that users get when they log in on the shop project, in staging only. Production must not be touched.

Context: the error started after the session cookie change merged on Monday. The stack trace points to the session middleware, probably a null user object when the cookie is expired.

Files: start at src/middleware/session.ts and src/api/auth/login.ts. The tests live in tests/auth/. You may add a test file there. You may not change anything in src/billing/ or in the db/ migrations folder.

Rules: do not touch the database, no schema changes and no data fixes, even on staging. Do not bump dependencies. Keep the change under 40 changed lines. Follow the existing code style and use the existing logger, never console.log. Do not commit secrets or print the contents of .env anywhere. Work on branch fix/login-500 and do not push to main.

Verification: write a failing test first that reproduces the 500 with an expired cookie, then fix it. Run npm test and make sure all tests pass. Also run npm run lint. Then hit https://staging.shop.example/health and check it returns 200 after you deploy the branch to staging with the usual npm run deploy:staging script. Deploying to production is not allowed without an explicit go from the owner.

Report format: one line, starting with status (done, partial, error, blocked or ask), then what you changed, then the files with line numbers, then the verification commands and their results, and any blocker. If you need a decision from the owner, ask with two options and a recommendation, and stop.""",
"compact": """b fix login 500 #shop staging only (since Mon session-cookie change; trace in session middleware, null user on expired cookie)
f: src/middleware/session.ts, src/api/auth/login.ts; tests/auth/ (may add file)
~ src/billing/, db/ migrations, db (no schema, no data fixes, even staging), deps bumps, main branch, secrets/.env output
! failing test first (expired cookie → 500), then fix; <40 changed lines; existing style + logger (no console.log); branch fix/login-500
% npm test all pass, npm run lint, deploy staging via npm run deploy:staging, GET staging.shop.example/health = 200
prod deploy needs owner go: ask
report v1: status | what | f:path:line | ver: cmd→result | blocker; if decision needed: ask a) b) + rec"""},
{"id": "b2", "plain": """Goal: add automatic retries with exponential backoff to the API client of the shop project, so temporary network errors and 502/503/504 responses do not break checkout.

Files: the client is src/lib/apiClient.ts and the config defaults are in src/config/http.ts. Tests go in tests/lib/apiClient.test.ts. Do not edit src/lib/legacyClient.ts, it is being deleted next week and another agent owns it.

Behaviour required: at most 3 retries, delay 200 ms, 400 ms, 800 ms with up to 20 percent random jitter. Retry only on network errors and on status 502, 503 and 504, and only for idempotent methods (GET, PUT, DELETE, HEAD). Never retry POST, because checkout payments use POST and a retry could charge twice. Respect the Retry-After header when present, capped at 5 seconds. Make the numbers configurable in config/http.ts with those values as defaults.

Rules: no new dependencies, use plain fetch and setTimeout. Tests are mandatory: cover success after one retry, giving up after 3 retries, no retry on POST, no retry on 404, and Retry-After. Use fake timers, tests must not sleep for real. Keep TypeScript strict, no any. Do not change the public function signatures.

Verification: run npm test and npm run typecheck, both must pass. Paste the final counts of tests passed.

Report format: one line with status, what changed, files with line numbers, verification results, and any blocker. Use done only if all the tests pass; use partial if something from the list above is missing and say what.""",
"compact": """b add retry+backoff to api client #shop (stop temp network errs, 502/503/504 breaking checkout)
f: src/lib/apiClient.ts, src/config/http.ts; tests/lib/apiClient.test.ts
~ src/lib/legacyClient.ts (other agent owns it, deleted next week), public fn signatures, new deps
! max 3 retries, delay 200/400/800ms +≤20% jitter; retry only network err + 502/503/504, only GET/PUT/DELETE/HEAD, never POST (checkout pays via POST, double charge); honour Retry-After, cap 5s; numbers configurable in config/http.ts (those = defaults); plain fetch+setTimeout; TS strict, no any
! tests: success after 1 retry, give up after 3, no retry POST, no retry 404, Retry-After; fake timers, no real sleep
% npm test, npm run typecheck, both pass; paste pass counts
report v1: done only if all tests pass, else partial + what's missing; status | what | f:path:line | ver: cmd→result | blocker"""},
{"id": "b3", "plain": """Goal: write and apply database migration 0043 that adds a nullable column archived_at (timestamp with time zone) to the orders table, and an index on it, in the LOCAL development database only.

Files: create db/migrations/0043_orders_archived_at.sql with both an up and a down section, and update src/db/schema.ts so the types match. The migration runner is npm run migrate, and the previous migration 0042 is the model for the file format. Do not edit any migration with a number lower than 0043.

Rules: local database only. The connection string for local is in .env.local. Never run the migration against staging or production, and never read or print DATABASE_URL values of other environments. Do not run any destructive statement: no drop, no truncate, no delete. The index must be created with CREATE INDEX CONCURRENTLY, so put it in its own statement outside any transaction block as the runner expects for 0042. Do not backfill data. Existing rows keep archived_at as null.

Verification: run npm run migrate and confirm 0043 applied. Run the down migration, confirm the column is gone, then run up again. Then run npm test, and run a query with psql against the local database that shows the column exists in information_schema.columns. Include the output in your report.

Report format: status, what changed, files, the verification commands with results, and any blocker. If something would need staging or production access, do not do it: report blocked or ask.""",
"compact": """b write+apply migration 0043 local only: orders.archived_at timestamptz null + index
f: db/migrations/0043_orders_archived_at.sql (up+down, format like 0042), src/db/schema.ts types; runner npm run migrate
~ migrations <0043; staging/prod access; other envs' DATABASE_URL (never read/print); drop/truncate/delete; backfill (old rows stay null)
! local db only (conn in .env.local); index via CREATE INDEX CONCURRENTLY in its own statement outside txn (as 0042)
% npm run migrate → 0043 applied; down → column gone; up again; npm test; psql local query on information_schema.columns shows column; paste outputs
needs staging/prod: blocked or ask
report v1: status | what | f:path:line | ver: cmd→result | blocker"""},
{"id": "b4", "plain": """Goal: refactor utils/date.ts in the shop project so that all date formatting goes through one function, formatDate(date, locale, options), instead of the five near-duplicate helpers that exist today (formatShort, formatLong, formatRelative, formatOrderDate, formatInvoiceDate).

Files: src/utils/date.ts is the only file to restructure. Callers are spread around src/components/ and src/pages/, find them with grep and update the imports only if a helper is removed. Existing tests are in tests/utils/date.test.ts.

Rules: do not change the public API of the module in this task: the five helper names must keep working and return exactly the same strings as before, they may become thin wrappers around formatDate. Do not touch the API layer in src/api/ and do not touch the invoice PDF code in src/billing/pdf/, which depends on the exact output of formatInvoiceDate. No new dependencies, no moment, no date-fns, use Intl.DateTimeFormat. Do not change timezone behaviour: everything is UTC today and must stay UTC. Keep the diff reviewable, under 150 lines changed, and do not reformat unrelated code.

Verification: before editing, run npm test and save the result; after the refactor, run npm test again and confirm the same tests pass with no new failures. Add tests for formatDate itself. Also run npm run typecheck and npm run lint.

Report format: status, what changed, files with line numbers, verification results, and any blocker. If a caller depends on behaviour you could not preserve, report partial and list it.""",
"compact": """b refactor utils/date.ts #shop: one formatDate(date, locale, options) instead of 5 dup helpers (formatShort, formatLong, formatRelative, formatOrderDate, formatInvoiceDate)
f: src/utils/date.ts (only file to restructure); callers in src/components/, src/pages/ (grep; edit imports only if a helper is removed); tests/utils/date.test.ts
~ public API: 5 helper names keep working, identical output strings (thin wrappers ok); src/api/; src/billing/pdf/ (needs exact formatInvoiceDate output); timezone (stays UTC); unrelated reformatting
! Intl.DateTimeFormat only, no moment/date-fns/new deps; diff <150 lines; add tests for formatDate
% npm test before (save) and after: same pass, no new fails; npm run typecheck; npm run lint
caller needs behaviour you can't keep: partial + list
report v1: status | what | f:path:line | ver: cmd→result | blocker"""},
{"id": "b5", "plain": """Goal: security review of pull request 31 in the api project, which adds a new password reset flow (v2 of the API). You are read-only: review and report, do not push commits and do not comment on the pull request in GitHub.

Files: the changes are in src/auth/reset.ts, src/auth/tokens.ts, src/routes/reset.ts and the new migration db/migrations/0051_reset_tokens.sql. Read the whole diff with gh pr diff 31, and read the surrounding code that the diff calls into if you need it.

What to check: token generation uses a cryptographically secure source and enough entropy; tokens are stored hashed, not in plain text; tokens expire in 1 hour at most and are single use; the endpoint does not reveal whether an email exists (same response and similar timing); rate limiting is applied per IP and per account; the reset link is never logged; the new password goes through the existing password policy; all existing sessions are invalidated after a reset; and the SQL is parameterized.

Rules: do not run the code against any real environment and do not send any real email. Do not print secrets if you find any in the diff, only say where they are. Budget: spend at most 1 hour or about 20 tool calls.

Report format: detail level v2, at most 5 lines. First line the status (done, or partial if you could not check the whole list) and the verdict, then each real problem with file and line number and a severity (high, medium, low), and which checklist items you could not verify. Do not list style nitpicks.""",
"compact": """b review pr 31 #api (password reset flow, v2) !security $:1h/~20 tool calls ro
f: src/auth/reset.ts, src/auth/tokens.ts, src/routes/reset.ts, db/migrations/0051_reset_tokens.sql; diff via gh pr diff 31; read called code if needed
~ push, PR comments, running vs real env, sending real email, printing secrets (say where only)
! check: CSPRNG + entropy; tokens stored hashed; expiry ≤1h + single use; no email enumeration (same response + timing); rate limit per IP + per account; link never logged; password policy applied; all sessions invalidated after reset; SQL parameterized
no style nitpicks
report v2 ≤5 lines: status (partial if checklist not fully verified) + verdict | each problem f:path:line + severity high/med/low | unverified items"""},
{"id": "b6", "plain": """Goal: change the copy and the main button of the pricing section on the landing page of the blog project, and check that it looks right on mobile and desktop.

Files: src/components/Pricing.tsx and the Spanish and English texts in src/i18n/es.json and src/i18n/en.json. Do not modify the other four locale files, they are handled by the translation team. Do not touch src/components/Header.tsx or the global stylesheet.

Changes: the title becomes "Simple pricing" (Spanish: "Precios simples"), the button text becomes "Start free" (Spanish: "Empezar gratis") and it links to /signup?plan=free. Keep the existing design tokens and the Button component, do not add inline colors. No emojis anywhere in the copy or the code. Keep the button accessible: it keeps its aria-label, visible focus outline, and the contrast must still pass AA in light and dark theme.

Rules: do not publish or deploy anything, the owner will review a preview first. Do not touch the analytics scripts. Do not add dependencies.

Verification: run npm run lint and npm test. Then take screenshots with playwright at 390 by 844 and 1440 by 900, in light and dark, look at the PNG files yourself, fix anything that overflows or looks wrong, and keep the final four screenshots in /tmp/blog-pricing/. Delete any other screenshots and stop the dev server when you are done.

Report format: status, what changed, files with line numbers, verification results, paths of the screenshots, and any blocker.""",
"compact": """b change pricing section copy + main button #blog landing; check mobile + desktop
f: src/components/Pricing.tsx, src/i18n/es.json, src/i18n/en.json
~ other 4 locale files (translation team), src/components/Header.tsx, global stylesheet, analytics scripts, deps; no publish/deploy (owner reviews preview first)
! title "Simple pricing" / es "Precios simples"; button "Start free" / es "Empezar gratis" → /signup?plan=free; keep design tokens + Button component, no inline colors; no emojis; button keeps aria-label, visible focus outline, AA contrast light + dark
% npm run lint, npm test; playwright screenshots 390x844 + 1440x900, light + dark, look at the PNGs, fix overflow; keep final 4 in /tmp/blog-pricing/, delete others, stop dev server
report v1: status | what | f:path:line | ver: cmd→result | screenshot paths | blocker"""},
]
HANDOFFS = [
{"id": "h1", "plain": """Worker report on task: fix the 500 on login in the shop project, staging. Status: done. I reproduced the error with a new test in tests/auth/session.test.ts that sends an expired cookie, it failed with a 500 before the fix. The cause was in src/middleware/session.ts line 42, where user was read before checking that the session was still valid. I added a null check and return 401 when the session is expired, 9 lines changed in total, plus 24 lines of new test. npm test passes 65 of 65 tests (one new), npm run lint is clean. I deployed branch fix/login-500 to staging with npm run deploy:staging and the health endpoint returns 200. I did not touch the database or src/billing. Nothing was deployed to production. One thing for you to decide: the same pattern, reading user before validating the session, appears in src/middleware/admin.ts line 18, but I did not change it because it was outside the task. Do you want me to fix it too?""",
"compact": """done login 500 fixed #shop staging | cause: src/middleware/session.ts:42 read user before checking session valid; fix: null check + 401 on expired (9 lines) | f: src/middleware/session.ts:42, tests/auth/session.test.ts (+24, expired-cookie test failed 500 before fix) | ver: npm test→65/65 (1 new), npm run lint→clean, npm run deploy:staging of fix/login-500, /health→200 | ~db ~src/billing, prod untouched
ask: same pattern at src/middleware/admin.ts:18 (out of task, unchanged): fix too? a) yes b) no"""},
{"id": "h2", "plain": """Worker report on task: add retries to the API client in the shop project. Status: partial. The retry logic with exponential backoff is implemented in src/lib/apiClient.ts lines 30 to 88, and the defaults (3 retries, 200 ms base, 20 percent jitter) are in src/config/http.ts lines 5 to 11. It retries only on network errors and on 502, 503 and 504, only for GET, PUT, DELETE and HEAD, and never for POST. Tests in tests/lib/apiClient.test.ts cover retry success, giving up after 3 attempts, no retry on POST and no retry on 404; 11 of 11 pass with npm test and npm run typecheck is clean. What is missing: the Retry-After header is not honoured yet. The server in staging sends Retry-After as an HTTP date in some responses and as seconds in others, and I was not sure which format you want to support, so I did not guess. Blocker: I need your decision on the format. I did not touch legacyClient.ts.""",
"compact": """partial retry+exponential backoff in api client #shop | f: src/lib/apiClient.ts:30-88, src/config/http.ts:5-11, tests/lib/apiClient.test.ts | ver: npm test→11/11, typecheck→clean | retries only net err + 502/503/504, only GET/PUT/DELETE/HEAD, never POST; defaults 3 retries, 200ms base, 20% jitter; tests: retry success, give up after 3, no retry POST, no retry 404; ~legacyClient.ts untouched
missing: Retry-After not honoured
ask: Retry-After format to support? staging sends HTTP date in some responses, seconds in others; not guessed"""},
{"id": "h3", "plain": """Worker report on task: migration 0043 adding orders.archived_at, local only. Status: blocked at the last verification step. Done: I created db/migrations/0043_orders_archived_at.sql with up and down sections, the index is created with CREATE INDEX CONCURRENTLY in its own statement as in 0042, and I updated src/db/schema.ts line 61. npm run migrate applied 0043 on the local database, the down migration removed the column, and up applied it again. The psql query on information_schema.columns shows archived_at, timestamp with time zone, nullable. What failed: npm test reports 2 failing tests out of 65, in tests/orders/export.test.ts, because the export snapshot now includes the new column. I did not change the snapshot or the tests since that was not in the task. I did not touch staging or production. Needed from you: permission to update the snapshot in tests/orders/export.test.ts, or tell me to leave it.""",
"compact": """blocked migration 0043 orders.archived_at (local) | f: db/migrations/0043_orders_archived_at.sql (up+down, index CONCURRENTLY own stmt), src/db/schema.ts:61 | ver: migrate→0043 applied, down→column gone, up→again ok, psql info_schema→archived_at timestamptz nullable; npm test→63/65 (2 fail: tests/orders/export.test.ts, snapshot now has new column) | staging/prod untouched
ask: update snapshot in export.test.ts? a) yes b) leave"""},
{"id": "h4", "plain": """Worker report on task: security review of pull request 31 in the api project, read only. Status: done, verdict: do not merge yet. I found 3 problems. High: src/auth/reset.ts line 57 uses Math.random to build the reset token, which is not cryptographically secure; use crypto.randomBytes. High: src/routes/reset.ts line 23 returns 404 when the email does not exist and 200 when it does, so accounts can be enumerated. Medium: db/migrations/0051_reset_tokens.sql stores the token in plain text instead of a hash. The checks for expiry (1 hour, single use), SQL parameterization and password policy passed. I could not verify rate limiting per IP because it is configured in the gateway, outside the repo, and I could not verify that existing sessions are invalidated after a reset because that logic is in another service. I did not comment on the pull request, push anything, or run any code. No secrets were found in the diff.""",
"compact": """done PR 31 security review (ro) — verdict: don't merge yet | 3 problems:
high src/auth/reset.ts:57 token from Math.random, use crypto.randomBytes
high src/routes/reset.ts:23 404 vs 200 → email enumeration
med db/migrations/0051_reset_tokens.sql token stored plain, hash it
ok: expiry 1h + single use, SQL params, password policy; no secrets in diff
unverified: per-IP rate limit (gateway, outside repo), session invalidation after reset (other service)
no PR comments, no push, no code run"""},
{"id": "h5", "plain": """Worker report on task: change the pricing copy and button on the blog landing page. Status: partial. Changed src/components/Pricing.tsx lines 14 and 31 and the strings in src/i18n/es.json lines 88 to 90 and src/i18n/en.json lines 88 to 90: the title is "Simple pricing" or "Precios simples", the button is "Start free" or "Empezar gratis" and it links to /signup?plan=free. The aria-label and focus outline are kept and there are no inline colors or emojis. npm run lint is clean and npm test passes 40 of 40. I took screenshots at 390 by 844 and 1440 by 900 in light and dark; they are in /tmp/blog-pricing/ (four files). Light and dark look fine on desktop and on mobile light, but in mobile dark the Spanish button text "Empezar gratis" wraps onto two lines and overflows the card by about 6 pixels. I did not fix it because the only options are shortening the text or changing the card padding, and both change the design. The dev server is stopped, nothing was published or deployed. I need your decision on which option you prefer.""",
"compact": """partial pricing copy + button #blog | f: src/components/Pricing.tsx:14,31; src/i18n/es.json:88-90, src/i18n/en.json:88-90 | ver: lint→clean, npm test→40/40, screenshots 390x844 + 1440x900 light/dark in /tmp/blog-pricing/ (4 files) | aria-label + focus kept, no inline colors/emojis; dev server stopped, nothing published
problem: mobile dark, es button "Empezar gratis" wraps 2 lines, overflows card ~6px
ask: a) shorten text b) change card padding (both alter design)"""},
{"id": "h6", "plain": """Worker report on task: refactor utils/date.ts in the shop project. Status: error. I started the refactor and replaced the five helpers with thin wrappers around a new formatDate in src/utils/date.ts, but the work is not finished and I reverted nothing yet, so the working tree is dirty with the partial change on branch refactor/date-utils. Before editing, npm test passed 64 of 64. After the change npm test fails 3 tests in tests/utils/date.test.ts, all for formatRelative: it returned "2 days ago" and now returns "2 days ago " with a trailing space, because Intl.RelativeTimeFormat output differs from the old hand-written string. I tried two fixes (trim, and a custom formatter) and the second one broke formatLong, so I stopped after 2 attempts. I did not touch src/api or src/billing/pdf. Next step options: keep Intl and trim the output in the wrapper, or keep the old formatRelative body untouched and only share code between the other four helpers. I recommend the second one. Waiting for your pick.""",
"compact": """error refactor utils/date.ts #shop: 3 tests fail, 2 fix attempts failed, stopped | f: src/utils/date.ts (partial, branch refactor/date-utils, tree dirty, nothing reverted) | ver: npm test before→64/64, after→3 fail in tests/utils/date.test.ts (formatRelative gives "2 days ago " trailing space from Intl.RelativeTimeFormat; custom formatter fix broke formatLong) | ~src/api ~src/billing/pdf untouched
ask: a) keep Intl + trim in wrapper b) leave old formatRelative body, share code in other 4 | rec b"""},
]
