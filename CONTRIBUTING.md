# Contributing / Contribuir

1. Open an issue first with the [proposal template](.github/ISSUE_TEMPLATE/proposal.md): a real order and reply, and the token count before and after. / Abrí un issue primero con la plantilla: una orden y respuesta reales, y los tokens antes y después.
2. Pull requests use [the PR template](.github/pull_request_template.md). / Los PR usan la plantilla.
3. Keep both languages in every line you add to `BREVE.md`, and update `pt/BREVE.md`. / Mantené los dos idiomas en cada línea de `BREVE.md` y actualizá `pt/BREVE.md`.
4. A new abbreviation needs a measurable reason: fewer tokens (show the count) or less ambiguity. / Una abreviatura nueva necesita un motivo medible.
5. Size limit: `core.md` must stay at 1,000 tokens or fewer (measured with Haiku; 993 today), because every agent loads it. Measure with `tools/count.sh`; check structure and links with `python3 tools/lint.py`. / Límite: `core.md` hasta 650 tokens; medilo con `tools/count.sh` y chequeá con `tools/lint.py`.
6. Bump the version in the first line of `BREVE.md` and add an entry to `CHANGELOG.md` when a meaning changes. / Subí la versión y anotá en `CHANGELOG.md` si cambia un significado.
7. Domain words go to `modules/` (150 tokens or fewer each), not to `core.md`. / Las palabras de un rubro van a `modules/`.
8. Keep examples generic: no real company, client or project names. / Ejemplos genéricos: sin nombres reales de empresas, clientes o proyectos.
