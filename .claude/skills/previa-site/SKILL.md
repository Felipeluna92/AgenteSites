---
name: previa-site
description: Modo econômico — cria uma prévia/apresentação de site (uma página HTML só, para abordar um cliente) gastando o mínimo de tokens, mais uma mensagem curta de abordagem. Use quando o usuário pedir "prévia", "apresentação", "amostra", "mockup", "demo para o cliente" ou "algo rápido para mostrar", em vez do site completo.
argument-hint: <nome do negócio, ramo, cidade, cores/Instagram se tiver>
model: sonnet
---

# Prévia de site (modo econômico)

Objetivo: em **um único arquivo** `sites/<slug>/previa.html`, uma página bonita o suficiente para o
cliente dizer "quero". Pedido: $ARGUMENTS

## Regras de economia (obrigatórias)

- **Não** carregue outras skills, não use subagentes, não pesquise na web, não use Mobbin, não
  escreva BRIEF/PLAN/REPORT, não instale nada, não crie projeto Next.js.
- **Não pergunte nada**: assuma o que faltar (nome, cores, textos) e siga.
- Escreva o arquivo **de uma vez**, com uma única chamada Write. Nada de reler o arquivo.
- HTML + CSS inline em `<style>`, **sem JavaScript** (no máximo 10 linhas, só se indispensável).
  Fonte: 1 família do Google Fonts. Ícones: SVG inline simples. Imagens: só se o usuário passar
  links; senão use blocos de cor/gradiente sutil e tipografia forte — nunca imagens quebradas.
- Alvo: **até ~250 linhas**.

## Conteúdo (só isto)

1. Topo: logo em texto + 1 botão.
2. Hero: título forte e específico do negócio, subtítulo de uma linha, CTA principal
   (ex.: "Agendar pelo WhatsApp").
3. 3 diferenciais ou serviços (cards).
4. Faixa de prova/confiança (localização, horário ou "atendimento em X") — nada de depoimento
   inventado.
5. CTA final + rodapé com contato.

Um selo discreto no rodapé: "Prévia de proposta — ilustrativa".

## Padrão visual mínimo

Uma cor de destaque coerente com o ramo, fundo claro ou escuro (não os dois), muito respiro,
títulos grandes (`clamp()`), cantos e espaçamentos consistentes (variáveis CSS em `:root`),
responsivo de 320 px a 1440 px sem rolagem horizontal, contraste legível. Nada de gradiente roxo
genérico nem emojis como ícones.

## Conferência (barata)

Se houver Node com Playwright disponível, tire **uma** screenshot a 390 px e **uma** a 1280 px
(deviceScaleFactor 1) e corrija só problemas visíveis. Se não houver, pule.

## Entrega

Responda em poucas linhas, em português:
- caminho do arquivo (e como abrir: duplo clique no `previa.html`);
- uma **mensagem de abordagem** pronta para WhatsApp/Instagram (máx. 4 linhas, tom humano,
  sem promessas exageradas).
Se o usuário quiser um link, ofereça publicar na Vercel em uma linha.
