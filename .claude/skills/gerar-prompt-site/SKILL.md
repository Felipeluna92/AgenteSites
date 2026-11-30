---
name: gerar-prompt-site
description: Gera o prompt/briefing completo de um site de negócio local (formato "Site de <negócio> — direção de marca e briefing") a partir dos dados do cliente, já com referências visuais reais do Refero Styles (styles.refero.design) escolhidas para o nicho. Use quando o usuário pedir "gerar prompt", "montar o briefing", "prompt do site de <cliente>", ou antes de /previa-site e /criar-site quando ainda não houver briefing escrito.
argument-hint: <nome do negócio, nicho, cidade — ou: leia sites/<cliente>/prompt.md>
---

# Gerador de prompt de site (com referências Refero)

Pedido: $ARGUMENTS

Saída: `sites/<slug>/PROMPT.md` no formato de `references/modelo-prompt.md` (o mesmo do briefing
da My Pets Special) + resumo curto em chat. Escreva em português do Brasil.

## 1. Juntar os dados (nunca inventar)
Nome, nicho, cidade/bairro, endereço, WhatsApp (gere o link `wa.me` com mensagem pronta),
horários, Instagram, nota e nº de avaliações do Google, serviços e preços, diferenciais, cores da
marca. Fontes: o que o usuário mandou, prints do Instagram, Google Maps (ver `direcao-de-marca`).
O que faltar vira `[CONFIRMAR]` no prompt — preços, depoimentos, anos de mercado, prêmios e
registros nunca são inventados.

## 2. Buscar referências no Refero Styles
O Refero Styles (styles.refero.design) tem 2.000+ sites reais convertidos em DESIGN.md (paleta
com papéis, tipografia, escala, componentes). Use-o para ancorar a direção visual em produtos
reais em vez de "gosto médio" de IA.

**Caminho oficial — MCP `refero`** (configurado em `.mcp.json`; exige plano pago da Refero e
login via `/mcp` → refero → Authenticate). Siga a skill `refero-design`:
1. `refero_search_styles` com 3–5 consultas de ângulos diferentes:
   - nicho + público: ex. "warm friendly pet grooming local business", "trustworthy dental clinic";
   - estética da direção: ex. "warm cream editorial with rounded cards", "huge serif headlines";
   - cor da marca: ex. "navy and gold premium", "terracotta earthy";
   - uma marca forte parecida, quando fizer sentido.
2. Escolha **2 ou 3** estilos que combinem com a personalidade do cliente (não os mais bonitos
   em geral) e rode `refero_get_style` neles.
3. Extraia **princípios**, não identidade: ritmo de seções, escala tipográfica, papel de cada cor,
   raio/espaçamento, tratamento de fotos, padrão de botões. Nunca copie logo, nome, textos ou
   imagens de outra marca.

**Sem o MCP:** não raspe o site — o `robots.txt` do styles.refero.design bloqueia robôs de IA
(ClaudeBot, Claude-Web, anthropic-ai). Peça ao usuário para abrir styles.refero.design, buscar
pelo nicho/estética e colar aqui **o link e o DESIGN.md** (botão "DESIGN.md" → copiar) de 1–3
estilos que ele gostar. Se ele não puder, siga sem a seção de referências e diga isso no resumo.

## 3. Escrever o prompt
Preencha `references/modelo-prompt.md` inteiro. Regras:
- **Cores do cliente têm prioridade**; a cor de ação é UMA só e precisa de contraste ≥ 4.5:1 com
  o texto do botão. Paleta em variáveis CSS com papéis (bg, surface, text, muted, accent, on-accent).
- Seção **"Referências visuais (Refero Styles)"**: para cada estilo escolhido — nome, link
  (`https://styles.refero.design/style/<uuid>`), uma linha do porquê e 3–5 princípios concretos
  a herdar (ex.: "títulos serifados grandes com entrelinha 1.05", "cartões creme com raio 20px e
  sombra quase nula", "um único acento usado só em ações").
- Estrutura da página só com seções que têm dados; o resto é omitido, não inventado.
- Voz: "você", frases curtas, números concretos, tabela "Escreva assim / Evite" adaptada ao nicho.
- Requisitos técnicos e checklist como no modelo (um `index.html`, mobile-first, WhatsApp fixo,
  SEO local, schema.org do tipo certo para o nicho, mapa, acessibilidade, desempenho).

## 4. Entregar
Salvar `sites/<slug>/PROMPT.md`, mostrar em chat: as referências escolhidas (com links) e a lista
de `[CONFIRMAR]`. Oferecer o próximo passo: `/previa-site leia sites/<slug>/PROMPT.md`.
