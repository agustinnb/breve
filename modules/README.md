# Modules / Módulos
> Legacy B3 notation, optional and not recommended for cost. The current core is B4: [`core.md`](../core.md). / Notación B3 heredada, opcional; el núcleo actual es B4.
Short vocabulary packs, loaded only when a project does that kind of work; each is 150 tokens or fewer. / Paquetes cortos de vocabulario, se cargan solo si el proyecto hace ese tipo de trabajo; cada uno tiene 150 tokens o menos.

Load / Cargar: in the project's `CLAUDE.md` (or `AGENTS.md`, `GEMINI.md`) add one import line per module. / en el `CLAUDE.md` del proyecto, una línea de import por módulo:
```
@~/.claude/breve/modules/dev.md
@~/.claude/breve/modules/data.md
```
Copy the files first / copiar antes: `mkdir -p ~/.claude/breve/modules && curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/modules/dev.md -o ~/.claude/breve/modules/dev.md`

Modules / Módulos: `dev` `data` `ops` `marketing` `sales` `support` `finance` `design` `media` `privacy-legal`.

Project-local module and aliases / Módulo local y alias propios: create `.breve/local.md` in the project, one line per alias or field (`alias: deploy-all = dep stg & dep prod`, `field: sku: product code`), and import it the same way. Local lines add to BREVE; they never override `core.md` safety. / crear `.breve/local.md` en el proyecto, una línea por alias o campo, e importarlo igual. Lo local suma a BREVE; nunca cambia la seguridad de `core.md`.
