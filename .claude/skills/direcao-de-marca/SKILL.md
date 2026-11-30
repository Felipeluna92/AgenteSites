---
name: direcao-de-marca
description: Framework de direção de marca do curso — transforma qualquer nicho numa identidade visual digital própria antes de qualquer código. Descoberta por blocos (negócio, posicionamento, objetivo, identidade, conteúdo, referências), estratégia ("esta marca deve parecer como…"), direção de arte (cores, tipografia, fotografia, grid, texturas, motion, transições), prompts de imagem, design tokens, arquitetura do site e auditoria anti-genérico. Use no início de todo site novo ou redesign, quando o usuário informar "Nicho: …", pedir identidade visual, direção de arte, branding do site ou "construir como marca, não como template".
argument-hint: <nicho / nome da marca — ou vazio para começar a descoberta>
---

# Direção de marca (framework do curso)

Pedido: $ARGUMENTS

O texto completo e original do framework está em `references/framework-curso.md` — **leia-o
inteiro antes de começar**. Para nichos de saúde (clínica, dentista, estética, fisio, psicologia),
leia também `references/landing-saude.md` (estrutura e conversão comprovadas para o nicho).

## Como conduzir

1. **Abra com:** "Vamos construir isso como uma marca, não como um template."
2. **Descoberta — perguntas essenciais primeiro** (as 10 do "Primeiro passo"), em uma mensagem
   curta e numerada. Use `AskUserQuestion` quando houver opções claras (posicionamento, objetivo,
   CTA). Os blocos A–F completos só se a resposta deixar lacunas que mudam o resultado.
   - Se o usuário já mandou material (Instagram, Google Maps, fotos, logo, site atual), **extraia
     as respostas dele antes de perguntar** e pergunte só o que faltar.
   - Se ele não souber responder, **recomende** (Fase 2) e siga — nunca trave o projeto.
   - **Pesquisa automática do cliente:** abra o Google Maps no navegador (`agent-browser` ou
     Playwright, viewport de desktop, esperar ~15s) com
     `https://www.google.com/maps/search/?api=1&query=<nome+cidade>` e leia nome, nota, endereço
     com CEP, horário, telefone e site. Sem login o Maps não mostra os textos das avaliações.
     O Instagram bloqueia navegadores de servidor (pede login): na nuvem, peça prints do perfil;
     no PC do usuário, o `chrome-devtools` usa o Chrome dele e pode abrir o perfil logado.
     Se dados divergirem entre fontes (ex.: telefones diferentes), aponte ao usuário em vez de escolher.
   - **Referências do Refero Styles:** antes da direção de arte, busque 3–5 estilos no MCP
     `refero` (`refero_search_styles` → `refero_get_style`, como na skill `refero-design`) por
     nicho, estética e cor da marca; escolha 2–3 e registre os princípios herdados. Sem o MCP,
     peça ao usuário o link + DESIGN.md de estilos que ele goste em styles.refero.design (o site
     bloqueia robôs de IA no robots.txt — não raspe).
3. **Depois das respostas, apresente** os 12 entregáveis: Brand Strategy · Creative Direction ·
   Visual DNA · Color Palette (HEX + onde usar) · Typography (display/body/utility) · Photography
   Direction · Website Architecture (atenção → curiosidade → entendimento → desejo → confiança →
   conversão) · Component System · Image Generation Prompts · Motion Direction · Responsive
   Strategy · Development Plan. Salve como `sites/<slug>/docs/DIRECAO.md` e resuma em chat.
4. **Converta em artefatos do repositório:**
   - Tokens → `sites/<slug>/DESIGN.md` (skill `design-md`, com lint).
   - A frase "Esta marca deve parecer como ___" + vocabulário + elemento do espaço real →
     ficha de conceito (`.claude/skills/previa-site/references/padrao-conceito.md`).
   - Prompts de imagem → gere com o conector de imagem disponível (ElevenLabs) quando o usuário
     pedir/aprovar; nunca gere logos, textos ou UI por IA (Fase 9).
5. **Implementação:** site completo → fluxo do `super-site-builder` (Next.js + TypeScript +
   Tailwind + Framer Motion, que é a stack padrão do framework; componentes e dados em arrays,
   Fases 24–26). Prévia de abordagem → `previa-site` (HTML estático + GSAP).
6. **Auditoria final** (Fases 21, 22 e 28) antes de entregar: teste do logo removido, lista
   anti-genérico, visual/UX/motion/mobile/conversão. Complete com `impeccable critique`,
   `web-design-guidelines`, `seo-audit` e `core-web-vitals`. Reporte o que passou com evidência
   (prints, Lighthouse), não adjetivos.

## Regras deste repositório que valem junto com o framework

- Referências (ex.: o site do Marcinho): extraia princípios, nunca copie identidade, textos ou imagens.
- Nada inventado: depoimentos, números, credenciais e nomes só se forem reais e fornecidos.
- Imagens de pessoas geradas por IA são "Imagem ilustrativa"; antes/depois só reais e autorizados.
- Cada nicho recebe uma direção de arte diferente — não reutilize a estética do projeto anterior.
