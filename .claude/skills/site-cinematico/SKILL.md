---
name: site-cinematico
description: Cria sites "cinematográficos" no nível dos cases virais de 2026 (produto que gira, explode em peças, câmera que voa para dentro da cena, logotipo que se desenha) — vídeo gerado por IA convertido em sequência de quadros e controlado pela rolagem (scroll-scrubbing em canvas), com tipografia editorial e textos que entram em sincronia. Use quando o usuário pedir site "como os vídeos do TikTok", "site com animação de produto", "efeito Apple", "scroll que mexe o produto", "site premium/cinematográfico", ou quando a direção de marca pedir um momento-assinatura em movimento.
argument-hint: <marca/produto e a "cena" desejada>
---

# Site cinematográfico (vídeo controlado pela rolagem)

Pedido: $ARGUMENTS

Análise completa dos 7 vídeos de referência: `docs/analise-videos-referencia.md`.

## A técnica em uma frase
Não é 3D em tempo real: é **vídeo pré-renderizado (gerado por IA) fatiado em quadros** e desenhado
num `<canvas>` cujo quadro atual depende da posição da rolagem; por cima, tipografia e cartões que
entram em "beats". O resultado parece um filme que o visitante dirige com o dedo.

## Pipeline (siga nesta ordem)

1. **Direção primeiro** — `direcao-de-marca`: conceito, paleta, tipos. Defina a **cena-assinatura**
   (1 por página, no máximo 3 cenas no site inteiro):
   - *Produto*: gira → aproxima → explode em peças → remonta (Canon, Initiale, Agrumea).
   - *Câmera*: voa para dentro de algo e sai noutro lugar (VIGA: caminhão → obra → apartamento).
   - *Desenho → real*: esboço a traço vira render (Tesla), ou o logo se monta com objetos.
   - *Matéria*: tecido, líquido, luz — transformação lenta (ateliê de moda).
   - *Lugar*: travelling por um ambiente real (Azul: avião → cabine → cama).
2. **Quadros-chave (imagens)** — gere 3–6 imagens-chave da cena com o MESMO enquadramento, luz e
   fundo (estúdio limpo, fundo liso da cor da marca, sem texto/logo). ElevenLabs
   (`gpt-image-2.5-sunburst`, `gemini-3-pro-image` para manter consistência entre quadros,
   `bytedance-seedream-5.5` para fundo transparente) ou Figma Weave (`weave_find_model`).
   Fotos reais do cliente entram como referência (`connect_from`).
3. **Vídeo entre quadros-chave** — ElevenLabs `creative_generate_video` ligando a imagem de
   partida (e a final, quando o modelo aceitar): `kling-3-pro`/`kling-4` (movimento de produto,
   4K), `veo-3.1-generate-001` (câmera cinematográfica), `bytedance-seedance-v2.5` (padrão,
   consistência), `runway-gen4-5`. Prompt: câmera FIXA ou movimento único e lento, fundo liso,
   sem cortes, 5–10 s, sem texto. Faça `estimate_only` antes e confirme o gasto com o usuário.
   Um clipe por "trecho" da cena; encadeie usando o último quadro de um como início do próximo.
4. **Fatiar** — `scripts/frames.sh video.mp4 assets/seq/cena1 24 1600 72` → WebP desktop + versão
   celular (`m/`). Alvo: 90–180 quadros e ≤ 8 MB por cena no desktop, ≤ 3 MB no celular.
   Para objetos que "flutuam" sobre a página (potes, câmera), gere com fundo transparente ou da
   mesma cor exata do fundo da seção.
5. **Montar** — parta de `assets/scroll-sequence.html` (testado): seção alta (`400–600vh`),
   palco `position:sticky`, canvas com *cover*, GSAP ScrollTrigger `scrub`, beats com
   `data-at/data-out`, loader com contador 0–100 enquanto os quadros carregam.
   Num projeto Next.js, porte o mesmo código para um componente cliente (`"use client"`).
   Complementos que aparecem nos vídeos:
   - **Lenis** (rolagem suave) — o "peso" de luxo da rolagem.
   - **Texto que se monta**: letras deslizando/recortadas (Canon), logo desenhado traço a traço
     (Tesla) — SVG `stroke-dashoffset` ou GSAP SplitText.
   - **Máscaras**: imagem revelada por forma (arco do ateliê) com `clip-path`.
   - **Cartões de vidro** com serifa itálica + texto pequeno + "1/6" (Canon).
   - **Faixa de dados** em marquee: "0–60 MPH 1.9s · TOP SPEED 250+" (Tesla), números grandes
     contadores (VIGA "38 · 11 · 6 · 4,812").
   - **Mouse parallax** leve nos objetos soltos (Agrumea).
   - **Troca de cor de fundo por cena** (Initiale: rosa → azul → salmão).
6. **Celular** — mesma cena com quadros menores, seção mais curta (`300vh`), textos abaixo do
   produto; nunca esconda a cena-assinatura no celular, mas corte cenas secundárias.
7. **Prova** — prints em 390/768/1280/1440 em 3 pontos de cada cena; Lighthouse; peso total da
   página. Se LCP > 2,5 s: primeiro quadro como `<img>` com `fetchpriority="high"`, resto adiado.
   `prefers-reduced-motion`: mostrar só o quadro final, sem scrub.

## Regras
- Uma ideia por cena. O movimento conta a história do produto (montar, abrir, revelar, chegar),
  não é enfeite.
- Nada de marcas de terceiros (os vídeos de referência usam Tesla/Canon/Azul como *concept*);
  para clientes, só a marca do cliente.
- Pessoas e produtos gerados por IA são ilustrativos — nunca como clientes/pacientes reais.
- Sempre pedir aprovação de custo antes de gerar vídeos (créditos).
