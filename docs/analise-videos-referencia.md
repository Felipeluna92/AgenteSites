# Análise dos 7 vídeos de referência ("Websites in 2026")

Fonte: 7 vídeos verticais (TikTok/Reels) mostrando sites rodando num notebook/monitor, com a mão no
trackpad rolando a página. Analisados quadro a quadro (1 quadro/s + quadros-chave em alta).

## Os 7 sites

| # | Site (concept) | Nicho | Cena-assinatura | Paleta | Tipografia | Preço citado |
|---|---|---|---|---|---|---|
| 1 | Agrumea (conservas) | Alimento artesanal | Potes de vidro flutuando e girando em volta do cursor; arco vermelho com texto curvo "CONSERVE" atrás; tooltip segue o mouse | Branco + vermelho tomate + cores dos rótulos | Serifa clássica no logo, texto curvo em caixa alta | — |
| 2 | Tesla Roadster | Automotivo | Esboço a traço → carro renderizado; faixa vermelha com specs em marquee; carro voa, cai em cena com a frota; o "T" vermelho vira linha e desenha "TESLA" letra a letra; foguete decola → fumaça → Terra com Tesla/SpaceX | Branco + vermelho Tesla + preto | Sans técnica, caixa alta, specs mono | — |
| 3 | Canon EOS 60D | Produto/câmera | "Canon" em serifa gigante deslizando recortado; câmera gira em fundo laranja; vista explodida com 78 peças ("INSIDE"); peças voltam ("TOGETHER"); a lente vira o "o" do logo "eos" | Laranja + ciano + preto | Serifa display gorda (wordmark) + ciano pixel/display + cartões de vidro com serifa itálica | — |
| 4 | VIGA Construction | Construtora | Loader 0→100; guindaste baixa a viga "I" que forma o logo VIGA; caminhão da marca; câmera entra na caçamba → túnel branco → obra em timelapse (estrutura → prédio pronto) → apartamento vazio → operário de colete; trator "HEAVY LIFTING"; frota "OWN FLEET. OWN CREWS."; números grandes; desenho técnico de viga; CTA "GOT SOMETHING HEAVY TO RAISE?" | Laranja segurança + preto + branco + azul do céu | Grotesk condensada caixa alta, números mono | US$ 6.000 |
| 5 | Ateliê de moda (alfaiataria) | Moda/luxo | Modelos caminhando em fila com mancha de pincel; "Made slowly, by hand." sobre vídeo de agulha; tecido revelado dentro de um ARCO (máscara) que troca de cor/textura; mesa de croquis; depoimento de cliente 60+; provador | Off-white + marrom/caramelo + preto | Serifa Didone/editorial itálica + sans fina | US$ 3.000 |
| 6 | Azul (companhia aérea) | Turismo/aviação | Vídeo do jato nas nuvens "VIAJAR É SER FELIZ"; câmera entra no nariz do avião → cabine executiva → "Seu espaço. Seu conforto." → cama; depois o site vira um site normal de reservas (cards de destinos, ofertas) | Azul + branco + dourado da cabine | Serifa elegante nas frases + sans no sistema de reservas | — |
| 7 | Initiale (capinhas personalizadas) | E-commerce/produto | Capinha com monograma "S." gira, aproxima até preencher a tela ("Printed to the very edge"), vira leque ("One case. Endless you."), explode em chuva de capinhas, mosaico infinito, volta a uma só; fundo muda rosa → azul → salmão | Pastéis por cena + cores fortes das capas | Didone para monogramas + sans pequena e discreta | US$ 7.500 |

## O que todos têm em comum (o "segredo")

1. **Uma cena-assinatura em vídeo, controlada pela rolagem.** Não é 3D em tempo real: é vídeo
   pré-renderizado (hoje gerado por IA: Kling, Veo, Seedance, Runway) fatiado em quadros e pintado
   num canvas conforme a rolagem — a técnica das páginas de produto da Apple. Sinais: movimento
   perfeitamente suave para frente e para trás, iluminação "de estúdio" constante, transformações
   impossíveis em 3D simples (prédio crescendo, tecido mudando, câmera entrando no caminhão).
2. **Storyboard, não seções.** Cada site conta UMA história do produto: montar/desmontar (Canon,
   VIGA), nascer (Tesla: esboço → carro), ser feito (moda: agulha, tecido), chegar (Azul: entrar
   no avião). As seções são capítulos dessa história.
3. **O logo participa da história.** O "I" da viga é o logo VIGA; a lente é o "o" de eos; o "T"
   desenha TESLA; o monograma "S." é a própria capinha. O fim da animação "assina" a marca.
4. **Tipografia como elemento visual.** Palavras gigantes atrás do produto ("CREATE", "INSIDE",
   "TOGETHER", "HEAVY LIFTING"), letras recortadas, frases curtas em serifa itálica ("Made
   slowly, by hand."). Pouquíssimo texto por tela.
5. **Cor de marca chapada e corajosa.** Laranja inteiro (Canon, VIGA), vermelho (Tesla), pastéis
   por cena (Initiale). Fundo liso = o produto "flutua" e a transição entre cenas é limpa.
6. **Interface discreta por cima.** Menu mínimo em pílula, rótulos mono pequenos, contador "1/6",
   cartões de vidro, faixa de dados. A UI nunca compete com a cena.
7. **Loader com contador** (VIGA 0→100) — necessário porque os quadros pesam; vira parte do show.
8. **Depois do espetáculo, o site funciona.** Azul termina num site de reservas normal; VIGA termina
   em números, serviços e CTA. Wow em cima, conversão embaixo.

## O que isso exige (ferramentas)

| Etapa | Ferramenta | Situação aqui |
|---|---|---|
| Direção de marca, conceito, storyboard | skill `direcao-de-marca` | ✅ instalada |
| Moodboard, storyboard visual, layout | **Figma** (MCP conectado; também **Figma Weave** para rodar modelos de imagem/vídeo dentro do Figma) | ✅ conectado |
| Imagens-chave do produto/cena | **ElevenLabs** (GPT Image 2.5, Gemini 3 Pro Image, Seedream 5.5 com fundo transparente, Flux 3) | ✅ conectado |
| Vídeo entre quadros-chave | **ElevenLabs** vídeo: Kling 3 Pro / Kling 4, Veo 3.1, Seedance 2.5, Runway Gen-4.5 | ✅ conectado (gasta créditos) |
| Fatiar vídeo em quadros WebP | **ffmpeg** + `site-cinematico/scripts/frames.sh` | ✅ testado |
| Cena controlada pela rolagem | **GSAP + ScrollTrigger** + canvas (`site-cinematico/assets/scroll-sequence.html`) | ✅ testado |
| Rolagem suave "pesada" | **Lenis** (npm `lenis`) | instalar no projeto quando usar |
| Texto que se monta, logo desenhado | GSAP SplitText (gratuito desde 2025) ou SVG `stroke-dashoffset` | disponível via npm |
| 3D de verdade (quando precisar girar com o mouse) | Three.js / React Three Fiber, ou Spline | opcional |
| QA visual, desempenho | Playwright, `chrome-devtools`, Lighthouse, `core-web-vitals` | ✅ instalados |
| Publicar | **Vercel** (conectado) | ✅ |

## O que falta / limites honestos
- **Créditos de vídeo**: cada clipe de 5–10 s custa bem mais que uma imagem. Uma cena-assinatura
  completa costuma levar 2–4 clipes + algumas tentativas. Sempre estimar antes.
- **Consistência entre clipes** é o ponto difícil: usar o último quadro de um clipe como primeiro
  do próximo e manter fundo/luz idênticos no prompt.
- **Peso**: 120–180 quadros WebP ≈ 4–8 MB por cena. Precisa de loader, versão celular e
  carregamento progressivo.
- **Marcas reais**: os vídeos são concepts com marcas famosas (Tesla, Canon, Azul). Para clientes,
  só a marca do próprio cliente.
