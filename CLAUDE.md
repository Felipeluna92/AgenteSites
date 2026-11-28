# AgenteSites

Este repositório é a casa do **Super Site Builder** — um agente do Claude Code que cria sites
completos, de nível premiado, do briefing ao deploy.

## Como trabalhar aqui

- Qualquer pedido para criar, redesenhar ou melhorar um site → delegue ao agente
  `super-site-builder` (`.claude/agents/super-site-builder.md`) ou siga o mesmo fluxo você mesmo.
- O fluxo é conduzido pela skill `chief-of-staff`; a identidade visual vive em `DESIGN.md`
  (skill `design-md`) e nada visual é codificado fora dele.
- Cada site novo vai em `sites/<nome-do-projeto>/`, com seus próprios `DESIGN.md`,
  `docs/BRIEF.md` e `docs/REPORT.md`.
- Nada é "pronto" sem prova: build, lint, typecheck, screenshots em 390/768/1280/1440 px e
  Lighthouse rodados de verdade.
- Responda em português do Brasil.

## Prévia rápida (modo econômico)

Para abordar um cliente, use `/previa-site <negócio, ramo, cidade>`: uma página estática curta,
feita com o padrão completo da `design-taste-frontend` (fotos reais, marca do cliente, momentos
animados, gate) + mensagem de abordagem. Economiza em escopo, nunca em qualidade. Se o cliente
fechar, use `/criar-site` para o site completo.

## Skills instaladas (`.claude/skills/`)

| Skill | Origem |
| --- | --- |
| `chief-of-staff` | própria deste repo — orquestração e barra de qualidade |
| `design-md` | própria, baseada na especificação google-labs-code/design.md (Apache-2.0) |
| `find-skills` | vercel-labs/skills (MIT) |
| `agent-browser` | vercel-labs/agent-browser (Apache-2.0) — requer `npm i -g agent-browser && agent-browser install` |
| `design-taste-frontend` | Leonxlnx/taste-skill (MIT) |
| `shadcn` | shadcn-ui/ui (MIT) |
| `frontend-design` | anthropics/skills (ver LICENSE.txt) |

## Plugin Superpowers (`.claude/settings.json`)

O plugin [obra/superpowers](https://github.com/obra/superpowers) (MIT) é habilitado para o projeto
via marketplace `obra/superpowers-marketplace`: brainstorming, writing-plans, TDD,
systematic-debugging, verification-before-completion, code review, worktrees e mais. Ao abrir o
projeto, o Claude Code pede para confiar e instalar o plugin — aceite.

## MCP (`.mcp.json`)

- `mobbin` — referências reais de UI. Autentique com `/mcp` → mobbin → Authenticate (precisa de
  conta Mobbin).
- `shadcn` — busca e instala componentes de registries shadcn.
