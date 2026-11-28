# 02 · Landing page para clínica e profissional de saúde

> Prompt original do curso. Use como **checklist de estrutura e conversão** para nichos de saúde
> (odontologia, estética, fisioterapia, psicologia, nutrição, médicos). A identidade visual vem da
> direção de marca (paleta, tipos e conceito do cliente), não da paleta-exemplo abaixo. Usado na
> prévia HelloDent (`sites/hellodent/site`).

Crie uma landing page one-page para uma clínica ou profissional de saúde (o exemplo é odontologia, mas adapte para a sua área), seguindo rigorosamente esta estrutura, tom de voz e sistema de design:

## 1. IDENTIDADE VISUAL E DESIGN TOKENS

Tipografia:
- Títulos (H1, H2, headlines): Poppins, peso 800, H1 entre 48 e 56px, com quebra de linha estratégica destacando uma palavra-chave em cor de destaque.
- Corpo (parágrafos, menu, textos gerais): Inter, peso regular/medium.

Paleta de cores (substituível):
- Cor primária/marca (vibrante, usada em CTAs secundários, badges, ícones, texto de destaque): tom magenta/vinho intenso (ex.: rgb(165, 0, 106)).
- Cor de ação principal (botões de conversão, CTA de WhatsApp): verde vibrante estilo WhatsApp (ex.: rgb(37, 211, 102)), sempre em pílula (border-radius: 999px).
- Fundo neutro: branco puro, com blocos alternados em tom pastel suave da cor primária para criar respiro visual entre seções.
- Texto principal: quase-preto com leve tom de marca (ex.: rgb(43,27,38)), nunca preto puro.
- Elementos de destaque: bloco cheio na cor primária com texto branco, contraste forte.

Formas e estilo:
- Botões em formato pílula para todos os CTAs.
- Cards com cantos arredondados (16-20px), bordas finas sutis ou sombra leve.
- Faixa diagonal no hero dividindo texto e imagem, dando dinamismo.
- Ícones dentro de chips pequenos com fundo suave da cor primária.
- Badges de contexto (pills pastel com texto em maiúsculas, ex.: "MAIS DE 25 ANOS NA CIDADE") no topo de seções.

## 2. ESTRUTURA DE SEÇÕES (ordem exata)

Header fixo:
- Logo + nome à esquerda (nome em destaque + subtítulo pequeno em caixa alta com a especialidade).
- Menu horizontal central com 4 âncoras.
- Telefone visível à direita antes do botão.
- Botão CTA verde de WhatsApp sempre visível.

Hero:
- Badge de contexto (autoridade/tempo de mercado + localização).
- H1 grande em 2-3 linhas, última frase em cor de destaque (a promessa emocional central).
- Parágrafo de subtítulo (2-3 linhas) com 1-2 palavras-chave em negrito, reforçando humanização.
- Dois CTAs lado a lado: principal verde preenchido ("Agende sua consulta") + secundário outline ("Ver tratamentos").
- Prova social abaixo dos botões: estrelas + nota + número de avaliações do Google, anos de experiência, credencial.
- Imagem grande do profissional à direita, com recorte diagonal de fundo pastel.
- Dois cards flutuantes sobre a imagem com ícone + micro-texto de diferencial.

Seção de Especialidade principal:
- Bloco full-width 50/50: esquerda fundo cor da marca com texto branco; direita foto do ambiente.
- Badge pill clara sobre o fundo escuro.
- H2 anunciando a especialidade core.
- Parágrafo curto + lista de 3 benefícios com check em círculo.
- CTA verde ao final da seção.

Grid de Serviços:
- Título centralizado + subtítulo.
- Grid 3x2 de cards, cada um com ícone em chip, título e descrição de 1-2 linhas.
- Um card (o carro-chefe) destacado com fundo cheio na cor da marca e link "Saiba mais →"; os outros 5 neutros.

Sobre o Profissional:
- Fundo pastel. Foto grande à esquerda, texto à direita.
- Badge + Nome + subtítulo de especialidade em cor de destaque.
- Dois parágrafos: formação/técnica/experiência e filosofia de atendimento.
- Linha de 3 métricas rápidas.
- CTA final.

Depoimentos:
- Fundo pastel, título + subtítulo emocional.
- Grid de 3 cards brancos: 5 estrelas, citação em itálico entre aspas, nome + fonte em negrito na cor da marca.

Contato:
- Duas colunas: card branco com endereço, telefone e horário (cada um com ícone) + card cheio na cor da marca com CTA grande de WhatsApp.

Footer:
- Fundo escuro minimalista: nome + tagline + copyright.

Elemento fixo: botão flutuante de WhatsApp no canto inferior direito, visível em toda a rolagem.

## 3. ESTRATÉGIAS DE UI/UX

- Hierarquia de conversão dupla: em cada seção principal, um CTA verde (ação imediata) e um CTA outline (exploração).
- Prova social distribuída: nota do Google e depoimentos em múltiplos pontos, não apenas uma vez.
- Redução de fricção: copy combatendo objeções do nicho (medo, dor, insegurança), com palavras como "calma", "respeito", "sem receio".
- Canal de conversão único: todos os CTAs levam ao WhatsApp, não a formulário — ideal para negócio local.
- Diferenciação visual por prioridade: o card do serviço principal com cor cheia dentro de uma grade neutra.
- Alternância de fundo entre seções (branco / pastel / cor cheia / pastel / escuro) para criar ritmo.
- Formas diagonais no hero quebrando a rigidez dos blocos retangulares.
- Copy em fórmula PAS: dor implícita → solução → prova → ação.
- Cards flutuantes sobre a foto do hero funcionando como selos de leitura rápida.
- Mobile-first: botões grandes, pill-shaped, alto contraste, textos curtos.

## 4. O QUE SUBSTITUIR

Nome do profissional/marca, especialidade/nicho, localização, tempo de experiência, credenciais, lista de serviços (6 itens + 1 destaque), depoimentos reais, dados de contato e a paleta (mantendo a lógica: 1 cor de marca forte + 1 cor de ação + neutros).

Entregue como um único arquivo HTML completo, com CSS inline e sem dependências externas.

## 5. MOTION DIRECTION

Adicione esta camada de motion à implementação — sutil, nunca exagerada:

- **Botões e CTAs:** ao passar o mouse, o botão se desloca de 2 a 5px em direção ao cursor. Não exagere no deslocamento.
- **Cursor (desktop apenas):** cursor customizado sutil, cresce levemente sobre elementos interativos. Sobre elementos com imagem/reveal, pode mostrar um rótulo pequeno como "VER" ou "EXPLORAR". Extremamente discreto.
- **Transições entre seções:** transições de cor disparadas por scroll, nunca troca abrupta. A transição deve parecer intencional.
- **Seção fixada (pinned):** GSAP ScrollTrigger para fixar uma seção (ex.: grid de tratamentos) enquanto o conteúdo se move horizontalmente; ao final, a rolagem vertical normal retoma.
- **Reduzir movimento:** com prefers-reduced-motion, remova parallax, movimento de cursor, transforms grandes e smooth scrolling. Mantenha apenas transições sutis de opacidade.

## 6. REGRA CRÍTICA DE IMPLEMENTAÇÃO — NÃO TOME ATALHOS

Não reduza o design para Hero + 3 cards + depoimentos + footer. Não substitua interações customizadas por hover genérico. Não substitua layouts editoriais por grids de cards idênticos. Não remova parallax por ser mais difícil. Não remova as interações GSAP. Não simplifique o collage de imagens. Não centralize tudo. Não torne toda seção simétrica. Não use imagens placeholder se os assets estiverem disponíveis. Não crie copy genérica de IA. Não abuse de cards arredondados, sombras ou gradientes decorativos. Não crie elementos de UI desnecessários.

Todo elemento visual precisa ter uma razão de existir. O resultado final deve parecer desenhado, não montado — como o site de uma agência premiada, não uma landing page genérica de IA gerada às pressas.

## Prompts de imagem do curso (odontologia)

Use como base e **adapte à paleta e ao clima da marca** (na HelloDent: fundo escuro, luz dourada,
madeira e mármore). Quando o cliente tiver fotos reais do consultório, use as reais no lugar dos
prompts de consultório.

1. **Hero — dente + respingo de água:** fotografia publicitária premium, dente dominante com respingo de água extrapolando o quadro, fundo minimalista, luz de estúdio com rim light, macro ultra-realista, sem texto/logo/rosto/mãos/instrumentos, 4:5.
2. **Consultório (vista da cidade):** interior editorial de consultório de luxo, janelas amplas com luz natural, cadeira branca, madeira clara, sem pessoas/texto, 35mm, 4:3.
3. **Paciente — mulher jovem sorrindo:** final dos 20 anos, sorriso natural, pele real com poros e imperfeições, cadeira odontológica, fundo desfocado, luz de janela, 50mm, 4:5.
4. **Paciente — mulher madura sorrindo:** 55–65 anos, sorriso confiante, rugas naturais, sem rejuvenescer, 50mm, 4:5.
5. **Segundo consultório:** sala de tratamento de luxo, cadeira elegante, armários brancos, janelas, luz natural, sem pessoas/texto, 35mm, 4:3.
6. **Biblioteca de tratamentos:** série editorial consistente (implantes, clareamento, ortodontia, facetas, prevenção, estética), pessoas reais, sem cara de banco de imagem, sem texto.

Regras de honestidade deste repositório: imagens de pessoas geradas por IA são marcadas
"Imagem ilustrativa" e nunca apresentadas como pacientes reais nem associadas a depoimentos;
antes/depois só com fotos reais autorizadas.
