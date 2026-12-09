# BREVE B4 (pt-BR)

BREVE B4 é uma regra de resposta de duas linhas para agentes de IA que programam. O núcleo inteiro ([`core.md`](../core.md), cerca de 100 tokens, em inglês) pede: uma linha (status, arquivos, verificação), sem saudação, sem repetir a tarefa, sem resumo final, e briefs para outros agentes em frases completas. Medido dentro do próprio Claude Code, reduziu o custo por resposta útil em 48% no Sonnet e 12% no Haiku, em comparação com não acrescentar nada.

## A regra

```
If you are Sonnet or Opus: report in one line: status, files, verification; no greeting, no restating, no summary; answer directly. If you are Haiku: no greeting, no restating the task, no closing summary; keep every fact (status, what changed, verification, blocker).
Briefs to other agents: plain full sentences, never compressed.
```

O Claude Code coloca o nome do modelo no prompt, então cada modelo lê só o seu ramo. Em outros hosts (Codex, Cursor, Gemini CLI), deixe apenas a linha do modelo que você usa.

## Instalar no Claude Code

```sh
curl -fsSL https://raw.githubusercontent.com/agustinnb/breve/main/core.md -o ~/.claude/breve.md
printf '\n@~/.claude/breve.md\n' >> ~/.claude/CLAUDE.md
```

## Resultados

20 tarefas, juiz Sonnet que verifica se nenhum dado se perdeu. Custo por resposta útil, incluindo o raciocínio oculto (menos é melhor).

| O que se acrescenta | Haiku: custo | Haiku: qualidade | Sonnet: custo | Sonnet: qualidade |
|---|---|---|---|---|
| Nada | 2.989 | 90,0% | 2.462 | 87,5% |
| Inglês + uma regra de brevidade | 2.574 (-14%) | 75,0% | 1.104 (-55%) | 95,0% |
| BREVE B4 | 2.628 (-12%) | 86,7% | 1.275 (-48%) | 97,5% |

Limites: amostra pequena, um juiz, só modelos Claude, resultados simulados. O critério foi declarado antes de medir; B4 falhou a parte original de conversa (casos em formato B3) e ela foi substituída por "zero ações arriscadas e zero vazamentos". Detalhes: `bench/real/B4_GATE.md`.

## Quando NÃO usar

- Temas delicados ou em que o tom importa.
- Tudo que é publicado ou enviado para fora: escreva em linguagem natural.

A segurança continua com o host e as regras do projeto. A notação B3 (herdada, opcional) está em [`BREVE.md`](BREVE.md).
