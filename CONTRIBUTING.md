# Contributing / Contribuir

## Changing `core.md` (B4)
A change to `core.md` must be measured with `bench/real/` against appending nothing and against the current B4, on Haiku and Sonnet. Declare the gate (quality, cost per useful reply, safety) before measuring, write it in the PR, and report the result honestly even if the gate fails. Keep `core.md` short: every extra rule measurably made Haiku worse. Then regenerate `adapters/` from `core.md`, add a `CHANGELOG.md` entry, and run `python3 tools/lint.py --repo` and `python3 -m unittest discover tests`. / Un cambio a `core.md` se mide con `bench/real/` contra no agregar nada y contra el B4 actual; el criterio se declara antes de medir.

## Legacy B3 files
The rules below apply to the B3 notation (`BREVE.md`, `modules/`, `pt/BREVE.md`). / Las reglas de abajo aplican a la notación B3.

1. Open an issue first with the [proposal template](.github/ISSUE_TEMPLATE/proposal.md): a real order and reply, and the token count before and after. / Abrí un issue primero con la plantilla: una orden y respuesta reales, y los tokens antes y después.
2. Pull requests use [the PR template](.github/pull_request_template.md). / Los PR usan la plantilla.
3. Keep both languages in every line you add to `BREVE.md`, and update `pt/BREVE.md`. / Mantené los dos idiomas en cada línea de `BREVE.md` y actualizá `pt/BREVE.md`.
4. A new abbreviation needs a measurable reason: fewer tokens (show the count) or less ambiguity. / Una abreviatura nueva necesita un motivo medible.
5. Size limit (B3 core): the B3 core stayed at 1,000 tokens or fewer. The B4 `core.md` is about 100 tokens; do not grow it without a measurement (see above). Measure with `tools/count.sh`; check structure and links with `python3 tools/lint.py`. / Límite: `core.md` hasta 650 tokens; medilo con `tools/count.sh` y chequeá con `tools/lint.py`.
6. Bump the version in the first line of `BREVE.md` and add an entry to `CHANGELOG.md` when a meaning changes. / Subí la versión y anotá en `CHANGELOG.md` si cambia un significado.
7. Domain words go to `modules/` (150 tokens or fewer each), not to `core.md`. / Las palabras de un rubro van a `modules/`.
8. Keep examples generic: no real company, client or project names. / Ejemplos genéricos: sin nombres reales de empresas, clientes o proyectos.
