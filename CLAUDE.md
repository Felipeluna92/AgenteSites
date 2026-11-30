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

## Direção de marca

Todo site novo começa por `/direcao-de-marca <nicho>`: "vamos construir isso como uma marca, não
como um template" — descoberta, estratégia, direção de arte, prompts de imagem e só depois código.

## Gerar o prompt do site

`/gerar-prompt-site <negócio, nicho, cidade>` monta `sites/<slug>/PROMPT.md` (formato do briefing da
My Pets Special) já com 2–3 referências do Refero Styles e os princípios a herdar.

## Prévia para abordar clientes

Para abordar um cliente, use `/previa-site <negócio, ramo, cidade>`: uma página estática curta,
feita com o padrão completo da `design-taste-frontend` (fotos reais, marca do cliente, momentos
animados, gate) + mensagem de abordagem. Economiza em escopo, nunca em qualidade. Se o cliente
fechar, use `/criar-site` para o site completo.

## Skills instaladas (`.claude/skills/`)

| Skill | Origem |
| --- | --- |
| `chief-of-staff` | própria deste repo — orquestração e barra de qualidade |
| `gerar-prompt-site` | própria — gera o briefing do site no formato padrão, com referências do Refero Styles |
| `refero-design` | referodesign/refero_skill (MIT) — pesquisa de referências reais (styles, screens, flows) via MCP `refero` |
| `site-cinematico` | própria — vídeo gerado por IA controlado pela rolagem (técnica dos vídeos de referência; ver `docs/analise-videos-referencia.md`) |
| `direcao-de-marca` | própria — framework de direção de marca do curso (prompt 01) + estrutura de saúde (prompt 02) |
| `design-md` | própria, baseada na especificação google-labs-code/design.md (Apache-2.0) |
| `find-skills` | vercel-labs/skills (MIT) |
| `agent-browser` | vercel-labs/agent-browser (Apache-2.0) — requer `npm i -g agent-browser && agent-browser install` |
| `design-taste-frontend` | Leonxlnx/taste-skill (MIT) |
| `shadcn` | shadcn-ui/ui (MIT) |
| `frontend-design` | anthropics/skills (ver LICENSE.txt) |
| `impeccable` | pbakaus/impeccable (Apache-2.0) — design, crítica, auditoria e polimento |
| `web-design-guidelines` | vercel-labs/agent-skills — revisão de UI contra as diretrizes de web design |
| `21st-ui` | 21st-dev/magic-mcp (MIT) — componentes e geração de UI pelo 21st MCP (antigo Magic MCP) |
| `seo-audit` | coreyhaines31/marketingskills (MIT) — auditoria de SEO |
| `core-web-vitals`, `performance` | addyosmani/web-quality-skills (MIT) — LCP, INP, CLS e desempenho |
| `chrome-devtools`, `a11y-debugging`, `debug-optimize-lcp` | ChromeDevTools/chrome-devtools-mcp (Apache-2.0) — depuração no Chrome real |

## Plugin Superpowers (`.claude/settings.json`)

O plugin [obra/superpowers](https://github.com/obra/superpowers) (MIT) é habilitado para o projeto
via marketplace `obra/superpowers-marketplace`: brainstorming, writing-plans, TDD,
systematic-debugging, verification-before-completion, code review, worktrees e mais. Ao abrir o
projeto, o Claude Code pede para confiar e instalar o plugin — aceite.

## MCP (`.mcp.json`)

- `mobbin` — referências reais de UI. Autentique com `/mcp` → mobbin → Authenticate (precisa de
  conta Mobbin).
- `shadcn` — busca e instala componentes de registries shadcn.
- `chrome-devtools` — controla um Chrome real (performance, rede, console, acessibilidade). Precisa de
  Node.js e Google Chrome instalados.
- `refero` — Refero (styles.refero.design: 2.000+ sites em DESIGN.md; também telas e fluxos). Exige plano
  pago da Refero; autentique com `/mcp` → refero → Authenticate. Sem ele, cole links/DESIGN.md manualmente
  (o site bloqueia robôs de IA — não raspar).
- `21st` — o 21st MCP (antigo Magic MCP). Precisa de chave gratuita em 21st.dev/mcp, guardada na
  variável de ambiente `TWENTY_FIRST_API_KEY` (nunca cole a chave em arquivo do repositório).
