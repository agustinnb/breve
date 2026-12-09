# Learn BREVE B4 in 2 minutes / BREVE B4 en 2 minutos

(The 10-minute B3 notation tutorial is legacy; see `BREVE.md`. / El tutorial B3 es heredado: ver `BREVE.md`.)

## 1. Install (30 seconds)
```sh
curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/core.md -o ~/.claude/breve.md
printf '\n@~/.claude/breve.md\n' >> ~/.claude/CLAUDE.md
```
New sessions and subagents load it. Outside Claude Code, keep only the line for the model you use (see the README).

## 2. What changes (30 seconds)
You write orders as you always do, in plain language. The agent replies in one line: status, files, verification, with no greeting, no restating of the task and no closing summary. Haiku keeps every fact (status, what changed, verification, blocker). There is no notation to learn: no codes, verbs or fields.

## 3. Briefing other agents (30 seconds)
When an agent briefs another agent (a subagent, a worker), write plain full sentences, never compressed notation. Compressed briefs lost 5% to 9% of the information in the benchmark. A good brief says the goal, the files, what not to touch and how to check the result, each in a normal sentence. Example: "Fix the 500 on login in the shop project. Only touch src/api.ts. Do not change the database. Run npm test and report the result."

## 4. Check it works (30 seconds)
Start a new session, give a small task and read the reply: one line with status, files and verification, and no summary after it. `tools/doctor.sh` checks the install (file present, import line, version line). If the reply is still long, the import line is probably missing or you are in an old session.

## Exercises / Ejercicios
1. Which three things does a one-line reply carry?
2. Why are briefs between agents written in full sentences?
3. You use Codex and the model name is not in the prompt. What do you keep?
4. Does B4 decide whether a deploy to production is allowed?

## Answers / Respuestas
1. Status, files, verification.
2. Compressed briefs lost 5% to 9% of the information.
3. Only the line for the model you use, plus the briefs line.
4. No. Safety stays with the host and your project rules.
