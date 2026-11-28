# AgenteSites — Super Site Builder

Um agente do Claude Code que cria sites impecáveis: briefing, referências reais (Mobbin),
design system em `DESIGN.md`, build em Next.js + Tailwind + shadcn/ui, QA visual no navegador e
relatório com as métricas — sem entregar nada que não tenha sido verificado.

## Uso

```text
/criar-site Landing page para uma clínica odontológica em Curitiba, público adulto, CTA "Agendar avaliação"
```

Só uma prévia para abordar um cliente (rápido e barato):

```text
/previa-site Barbearia Navalha, Contagem-MG, cores preto e dourado
```

Ou simplesmente peça "crie um site para …" — o agente `super-site-builder` é acionado
automaticamente.

## Setup (uma vez)

```bash
npm i -g agent-browser && agent-browser install   # navegador para o QA visual
```

Ao abrir o projeto no Claude Code, aceite instalar o plugin **superpowers** (ou rode
`/plugin marketplace add obra/superpowers-marketplace` e `/plugin install superpowers@superpowers-marketplace`).

No Claude Code, rode `/mcp`, escolha **mobbin** e clique em **Authenticate** (conta Mobbin).

## Estrutura

```
.claude/
  agents/super-site-builder.md   # o super agente
  commands/criar-site.md         # atalho /criar-site
  skills/                        # chief-of-staff, design-md, design-taste-frontend,
                                 # frontend-design, shadcn, agent-browser, find-skills
.claude/settings.json            # plugin superpowers habilitado
.mcp.json                        # Mobbin + shadcn MCP
skills-sources.json              # de onde veio cada skill (repo + commit)
sites/                           # os sites criados
```

Para atualizar as skills externas, veja `skills-sources.json`.
