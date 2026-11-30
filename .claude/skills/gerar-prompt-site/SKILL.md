---
name: gerar-prompt-site
description: Gera o prompt/briefing completo de um site de negócio local (formato "Site de <negócio> — direção de marca e briefing") a partir dos dados do cliente, com dados reais, [CONFIRMAR] no que faltar e referências visuais quando o usuário mandar. Use quando o usuário pedir "gerar prompt", "montar o briefing", "prompt do site de <cliente>", ou antes de /previa-site e /criar-site quando ainda não houver briefing escrito.
argument-hint: <nome do negócio, nicho, cidade — ou: leia sites/<cliente>/prompt.md>
---

# Gerador de prompt de site

Pedido: $ARGUMENTS

Saída: `sites/<slug>/PROMPT.md` no formato de `references/modelo-prompt.md` (o mesmo do briefing
da My Pets Special) + resumo curto em chat. Escreva em português do Brasil.

## 1. Juntar os dados (nunca inventar)
Nome, nicho, cidade/bairro, endereço, WhatsApp (gere o link `wa.me` com mensagem pronta),
horários, Instagram, nota e nº de avaliações do Google, serviços e preços, diferenciais, cores da
marca. Fontes: o que o usuário mandou, prints do Instagram, Google Maps (ver `direcao-de-marca`).
O que faltar vira `[CONFIRMAR]` no prompt — preços, depoimentos, anos de mercado, prêmios e
registros nunca são inventados.

## 2. Referências visuais (opcional, gratuitas)
Se o usuário mandar sites, prints ou perfis que admira, use-os como referência: extraia
**princípios** (ritmo de seções, escala tipográfica, papel de cada cor, raio/espaçamento,
tratamento de fotos, padrão de botões) — nunca copie logo, nome, textos ou imagens de outra
marca. Sem referências enviadas, a direção vem do próprio cliente e do padrão do repositório
(`.claude/skills/previa-site/references/padrao-conceito.md`); omita a seção de referências.

## 3. Escrever o prompt
Preencha `references/modelo-prompt.md` inteiro. Regras:
- **Cores do cliente têm prioridade**; a cor de ação é UMA só e precisa de contraste ≥ 4.5:1 com
  o texto do botão. Paleta em variáveis CSS com papéis (bg, surface, text, muted, accent, on-accent).
- Seção **"Referências visuais"** só se houver referências: para cada uma — nome, link, uma
  linha do porquê e 3–5 princípios concretos a herdar.
- Estrutura da página só com seções que têm dados; o resto é omitido, não inventado.
- Voz: "você", frases curtas, números concretos, tabela "Escreva assim / Evite" adaptada ao nicho.
- Requisitos técnicos e checklist como no modelo (um `index.html`, mobile-first, WhatsApp fixo,
  SEO local, schema.org do tipo certo para o nicho, mapa, acessibilidade, desempenho).

## 4. Entregar
Salvar `sites/<slug>/PROMPT.md`, mostrar em chat a lista de `[CONFIRMAR]`. Oferecer o próximo passo: `/previa-site leia sites/<slug>/PROMPT.md`.
