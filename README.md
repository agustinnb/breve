# BREVE

A short, bilingual (English/Spanish) protocol for giving orders to AI coding agents and for agents talking to each other, built to spend fewer tokens without losing clarity. Made for Claude Code, and usable by any agent that reads the dictionary.

Un protocolo corto y bilingüe (español/inglés) para darles órdenes a agentes de IA y para que los agentes hablen entre ellos, pensado para gastar menos tokens sin perder claridad. Hecho para Claude Code; sirve para cualquier agente que lea el diccionario.

The whole dictionary is [`BREVE.md`](BREVE.md), about 1,000 tokens. / El diccionario completo está en [`BREVE.md`](BREVE.md).

## Example / Ejemplo

```
you:   b fix login 500 #shop stg | ~db !test %npm test
agent: OK fix login 500 | f: app/auth.ts:42 | ver: npm test 118/118 | cln: dev server off
```

## Design choices / Decisiones de diseño

- **Replies cost more than orders.** Output tokens are priced several times higher than input, so the biggest saving is in the agent's reply: `v0`–`v3` set how long a reply may be, and replies have a fixed one-line shape. / **Las respuestas cuestan más que las órdenes**: por eso los niveles `v0`–`v3` y el reporte de una línea.
- **No invented codes.** Rare made-up strings often split into more tokens and get misread; redoing a task costs more than any saving. BREVE uses short words and symbols models already know, so it mostly reads correctly even without the dictionary. / **Sin códigos inventados**: se usan palabras y símbolos que los modelos ya conocen.
- **English canonical words.** The same text in English usually uses fewer tokens than in Spanish; free text can be in any language. / **Palabras fijas en inglés**, texto libre en cualquier idioma.
- **Internal only.** Anything published (posts, emails, web copy) stays natural language. / **Solo interno**: lo que se publica va en lenguaje natural.

## Install in Claude Code / Instalar en Claude Code

```sh
curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/BREVE.md -o ~/.claude/breve.md
printf '\n@~/.claude/breve.md\n' >> ~/.claude/CLAUDE.md
```

New sessions and subagents load it automatically. To use it in one project only, put the import line in that project's `CLAUDE.md`. Other agents: paste `BREVE.md` into the system prompt or rules file.

Las sesiones y subagentes nuevos lo cargan solos. Para un solo proyecto, poné la línea de import en el `CLAUDE.md` del proyecto. Otros agentes: pegá `BREVE.md` en su prompt de sistema o archivo de reglas.

## Contributing / Contribuir

Ideas, new verbs, measurements and translations are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md). / Se aceptan ideas, verbos nuevos, mediciones y traducciones.

## License

MIT
