---
name: previa-site
description: Cria uma prévia de site de alto nível para abordar um cliente — uma página estática curta (hero + 3 a 5 seções) feita com o padrão completo da skill design-taste-frontend (layouts de hero, momentos animados, paleta do ramo ou da marca, copy de verdade e o gate que reprova página genérica), mais uma mensagem de abordagem. Use quando o usuário pedir "prévia", "apresentação", "amostra", "mockup", "demo para o cliente" ou "algo para mostrar ao cliente", em vez do site completo.
argument-hint: <negócio, ramo, cidade — ou: leia sites/<cliente>/prompt.md>
---

# Prévia de site — curta, mas impressionante

Pedido: $ARGUMENTS

A prévia é a **primeira impressão** que vende o projeto. Ela pode ser curta, nunca genérica.
Se o cliente olhar e pensar "parece template", a prévia falhou. O que se economiza é escopo
(menos seções, sem framework, sem documentação), **nunca qualidade visual**.

## O que NÃO fazer (economia)

- Sem Next.js nem `npm install`: página estática em `sites/<slug>/previa/index.html`.
- Sem BRIEF/PLAN/REPORT, sem Mobbin, sem subagentes, sem perguntas ao usuário — assuma e siga.
- Página curta: hero + 3 a 5 seções + fechamento + rodapé.

## O que É obrigatório (qualidade)

0. **Briefing e referências.** Se ainda não houver `sites/<slug>/PROMPT.md`, gere com
   `/gerar-prompt-site` (inclui referências do Refero Styles). Se houver, siga-o — inclusive os
   princípios das referências.
0. **Conceito primeiro.** Leia `references/padrao-conceito.md` (o padrão mínimo de qualidade) e
   escreva a ficha de conceito de 8 linhas em `sites/<slug>/previa/CONCEITO.md` antes de qualquer
   layout. O conceito manda: quando um hero ou paleta sorteado pela skill de design brigar com o
   conceito ou com a marca do cliente, vence o conceito.
1. **Carregue a skill `design-taste-frontend` e siga a seção "4. The run" dela**, com a pasta
   `sites/<slug>/previa/` como projeto (copie o `assets` da skill para lá e parta do
   `assets/starter.html`). Leia as referências que ela manda ler antes da primeira página.
   - Defina o *kind* certo (clínica, loja, restaurante, salão = `place` ou `service`).
   - **Use a marca do cliente**: logo e cores dele via `start.mjs brand` (não a paleta sorteada).
   - **Use as fotos reais do cliente** (pasta `sites/<slug>/fotos/`) no hero e numa seção de
     estrutura/ambiente. Fotos são o que mais separa uma prévia premium de uma genérica.
   - **Hero e momentos sorteados** pelos scripts da skill (`deal.mjs`, `moments.mjs pick`) —
     1 ou 2 momentos animados (ex.: photo-chapters, word-highlight, picture-develops).
   - Copy escrita antes do layout, com voz própria do negócio, fatos reais (nota no Google,
     endereço, horário, especialidades) e um único CTA principal (normalmente WhatsApp).
2. **Rode o gate da skill** (`gate.mjs`) até `GATE: PASS` ou `GATE: OPEN` (no máximo 3 rodadas),
   e olhe as screenshots de 1440 e 390 px com olho de diretor de arte antes de entregar.
3. **Teste de "genérico"** — refaça o que falhar:
   - Daria para trocar o nome do negócio por outro do mesmo ramo sem mudar nada? → genérico.
   - O hero tem foto real ou composição forte, ou só texto centralizado sobre fundo liso? 
   - Há pelo menos um momento visual memorável ao rolar a página?
   - Os ícones são SVG consistentes (nunca emojis)? A tipografia tem personalidade?
4. Se `sites/<slug>/referencia/` existir (prints ou links de um site que o usuário admira),
   estude-o antes de começar e iguale ou supere o nível dele — sem copiar marca ou texto.

## Entrega

Responda em poucas linhas, em português:
- onde está a página (`sites/<slug>/previa/index.html` — abrir com duplo clique) e a linha
  `GATE:` do resultado;
- uma **mensagem de abordagem** pronta para WhatsApp/Instagram (máx. 4 linhas, tom humano,
  citando algo real do negócio, sem promessas exageradas);
- se quiser um link para mandar ao cliente, ofereça publicar na Vercel em uma linha.
