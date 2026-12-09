# BREVE v1: protocolo corto dueño↔agentes y agente↔agente / short protocol owner↔agents and agent↔agent
Se activa con un mensaje que empieza con `b ` o `b on` (toda la sesión) hasta `b off`. Entre agentes (briefs, reportes, mensajes) se usa siempre.
Active when a message starts with `b ` or after `b on` (whole session) until `b off`. Between agents it is always on.

## Forma / Shape
`VERB obj [@who] [#proj] [k:v ...] [| rules]`. Varias órdenes / several orders: `;` en orden / in order, `&` en paralelo / parallel.
Texto libre permitido: BREVE acorta, no prohíbe. / Free text allowed: BREVE shortens, it doesn't forbid.

## Símbolos / Symbols
`!` obligatorio / must · `~` no tocar, evitar / don't touch · `?` pregunta / question · `^` urgente / high priority
`@` agente, modelo o host / agent, model or host (`@s` sonnet, `@h` haiku, `@o` opus, o el nombre de un agente / or an agent name)
`#` proyecto o repo / project · `>` entregar en / output to · `%` verificar con / verify with
`=` poner / set · `+` agregar / add · `-` quitar / remove · `,` lista / list · `..` rango / range

## Verbos / Verbs (canónicos en inglés: menos tokens / canonical in English: fewer tokens)
fix arreglar · add agregar · chg cambiar · rm borrar · mv mover/renombrar · rf refactorizar · test testear · run correr/levantar
dep desplegar/deploy · rev revisar/review · find buscar · read leer · sum resumir · res investigar/research · plan planear
cmt commit · pr abrir PR · cln limpiar · undo revertir · st estado/status · stop parar · go seguí/aprobado · no rechazado

## Ámbitos / Scopes
f archivo/file · fn función · ui · api · db · cfg config · deps dependencias · env · loc local · stg staging · prod producción · ci · doc · mob móvil/mobile · desk escritorio/desktop

## Detalle de respuesta / Reply detail
`v0` solo código / code only · `v1` una línea / one line (default) · `v2` ≤5 líneas / lines · `v3` completo / full. Va en cualquier parte del mensaje / anywhere in the message.

## Reporte / Report: `CODE obj | k:v | k:v`
Códigos / codes: `OK` hecho y verificado / done and verified · `PART` parcial / partial · `ERR` falló / failed · `BLK` bloqueado, falta X / blocked, needs X · `ASK` decisión: `a) … b) …` · `WIP` en curso / in progress
Campos / fields: `f:` archivos `ruta:línea` / files `path:line` · `ver:` comando→resultado / command→result · `cln:` qué se apagó o borró / what was shut down or deleted · `nx:` próximo paso / next step · `why:` motivo si no es obvio / reason if not obvious

## Reglas / Rules
1. Sin saludo, sin repetir la orden, sin cierre ni resumen extra. / No greeting, no restating, no closing.
2. Tokens canónicos en inglés; texto libre con el dueño en su idioma; entre agentes, inglés. / Canonical tokens in English; free text to the owner in their language; agent↔agent in English.
3. No inventar abreviaturas fuera de esta lista; si falta, palabra completa. / No abbreviations outside this list.
4. Ante ambigüedad que cambia el resultado: `ASK` en una línea, no adivinar. / Ambiguity that changes the outcome: one-line `ASK`.
5. Brief a subagente / subagent brief: `VERB obj #proj | f: … | !reglas | ~no tocar | %verificación | >rep v1`
6. BREVE es solo interno. Todo lo que se publica o sale afuera (posts, captions, comentarios y respuestas en redes, mails, textos de webs y anuncios) va en lenguaje natural, en el idioma del post o del público. / BREVE is internal only. Anything published or sent outside (posts, captions, social comments/replies, emails, web and ad copy) is natural language in the post's or audience's language.
7. Las reglas del proyecto siguen vigentes; BREVE solo cambia la forma. / Project rules still apply; BREVE only changes the form.

## Ejemplos / Examples
`b fix login 500 #shop stg | ~db !test %npm test` → `OK fix login 500 | f: app/auth.ts:42 | ver: npm test 118/118 | cln: dev server off`
`b rev pr 31 #api v2 ; dep stg` · `b find "pg-boss" #crm @h > lista f:línea v0`
`b add dark mode ui #blog | !mob,desk %playwright` → `ASK toggle: a) header b) solo sistema/system only`
