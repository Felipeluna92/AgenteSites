# Site de {NOME} — direção de marca e briefing

Você é um designer e desenvolvedor sênior de sites para negócios locais. Crie um site de uma página, extremamente profissional, para **{NOME}** ({NICHO} · {BAIRRO}, {CIDADE}, {UF}). Siga este documento como a direção de marca do projeto: cada decisão visual e cada texto devem vir daqui.

## Contexto e objetivo

- **Negócio:** {NOME} — {NICHO}, {BAIRRO}, {CIDADE}, {UF}.
- **Para quem é o site:** {PÚBLICO — quem procura e o que quer resolver}.
- **Objetivo único:** fazer quem chegou pelo Google entender em 5 segundos o que {NOME} faz e tocar em **"{CTA}"**. Toda seção empurra para esse botão.

## Essência

- **Promessa:** {PROMESSA em uma frase, com o resultado para o cliente}.
- **Personalidade:** {3 adjetivos + como fala com o cliente}.
- **Direção visual:** {NOME DA DIREÇÃO} — {uma frase sobre a sensação}.

## Voz e escrita

- Fale com o cliente por **você**. Frases curtas, palavras do dia a dia, números concretos (preço, prazo, horário).
- Diga o resultado para o cliente, não adjetivos sobre o negócio. Sem emoji, sem exclamação em série, sem "incrível", "único", "excelência".
- Títulos em frase normal (só a primeira letra maiúscula).

| Escreva assim | Evite |
| --- | --- |
| {exemplo concreto do nicho} | {clichê do nicho} |
| {exemplo concreto do nicho} | {clichê do nicho} |

## Referências visuais (Refero Styles)

Herde **princípios**, nunca a identidade (logo, nome, textos, imagens) dessas marcas.

1. **{Estilo 1}** — https://styles.refero.design/style/{uuid}
   - Por quê: {o que ele tem em comum com este cliente}.
   - Herdar: {princípio 1}; {princípio 2}; {princípio 3}.
2. **{Estilo 2}** — https://styles.refero.design/style/{uuid}
   - Por quê: {…}.
   - Herdar: {…}.
3. **{Estilo 3, opcional}** — …

## Direção visual

- **Cores da marca do cliente (prioridade):** {cores}. Monte a paleta a partir delas, mantendo os papéis abaixo e o contraste mínimo.
- **Paleta** (use como variáveis CSS):
  - `--bg: {hex}` — fundo da página
  - `--surface: {hex}` — cartões e blocos
  - `--text: {hex}` — texto principal
  - `--muted: {hex}` — texto secundário
  - `--accent: {hex}` — botões, links e destaques (é a ÚNICA cor de ação)
  - `--on-accent: {hex}` — texto sobre o acento
- Proporção: ~70% fundo e superfícies, ~20% texto, ~10% acento. Contraste mínimo 4.5:1 para texto.
- **Tipografia (Google Fonts):** títulos em **{fonte display}**, texto em **{fonte texto}**. Escala fluida com `clamp()`.
- **Cantos:** {raio}. **Detalhes:** {texturas, formas, tratamento de fotos — vindos das referências}.
- **Ícones:** Lucide (SVG inline, traço), na cor `--muted` ou `--accent`.
- **Fotos:** {o que existe de foto real}. Espaços sem foto: `<img>` apontando para `fotos/nome-descritivo.jpg` com comentário dizendo qual foto vai em cada lugar.

## Estrutura da página

1. **Abertura** — Nome, a promessa, nota no Google e botão de {CTA}.
2. **{Serviços/Produtos}** — {lista}, com preço quando houver.
3. **{Diferenciais}** — {só os informados, em versão concreta}.
4. **Avaliações** — Nota e número de avaliações do Google.
5. **Endereço e horários** — Endereço, horários e mapa.
6. **Rodapé** — nome, endereço, WhatsApp, Instagram, horários.

Omita qualquer seção cujos dados não foram informados abaixo, em vez de preencher com texto genérico.

## Dados do negócio

- Nome: {NOME}
- Categoria: {NICHO}
- Cidade: {CIDADE}, {UF} · Bairro: {BAIRRO}
- Endereço: {ENDEREÇO}
- WhatsApp: {link wa.me com mensagem pronta}
- Horários: {HORÁRIOS}
- Instagram: {@perfil (link)}
- Avaliações no Google: {nota (nº)}
- Serviços e preços: {lista — o que faltar: [CONFIRMAR]}
- Diferenciais: {lista}

**Nunca invente** preços, depoimentos, prêmios, anos de mercado, números de clientes ou registros profissionais. O que faltar vira placeholders entre colchetes, ex.: [CONFIRMAR].

## Requisitos técnicos

- Um único arquivo `index.html` com CSS próprio no `<style>` (sem frameworks, sem dependências além do Google Fonts) e JavaScript mínimo, só se necessário.
- Mobile-first: perfeito em 375px; nada de rolagem horizontal; alvos de toque ≥ 44px.
- Botão fixo de WhatsApp no canto inferior direito em todas as telas, com o texto "{CTA}" no desktop e só o ícone no celular.
- SEO local: `<title>` "{NOME} | {NICHO} em {CIDADE}", meta description de até 155 caracteres com cidade e serviço principal, `lang="pt-BR"`, um único `<h1>`, headings em ordem.
- Dados estruturados schema.org no `<head>` com o `@type` certo para o nicho ({PetStore, Dentist, Restaurant, BeautySalon, AutoRepair, LocalBusiness…}).
- Open Graph (título, descrição, imagem) e favicon em SVG com a inicial do negócio na cor do acento.
- Mapa: `<iframe>` do Google Maps com `loading="lazy"` e botão "Como chegar".
- Acessibilidade: contraste ≥ 4.5:1, foco visível, `alt` descritivo em todas as imagens, navegação por teclado.
- Desempenho: imagens com `loading="lazy"` e dimensões definidas, fontes com `display=swap`, nada de bibliotecas pesadas.

## Checklist de qualidade

- [ ] Parece feito por um estúdio, não por um gerador: hierarquia clara, respiro generoso, alinhamentos consistentes.
- [ ] Os princípios das referências do Refero aparecem no resultado (sem copiar identidade).
- [ ] Sem degradê azul-roxo, sem neon, sem emoji, sem ícones 3D, sem cartões com borda colorida à esquerda.
- [ ] Nenhum "lorem ipsum" nem texto genérico; todo texto fala deste negócio.
- [ ] O botão de {CTA} aparece na primeira tela e no final.
- [ ] Funciona e fica bonito no celular antes do desktop.

## Entrega

1. O arquivo `index.html` completo, pronto para publicar (Vercel ou qualquer hospedagem estática).
2. Logo abaixo, uma lista curta do que o dono precisa enviar ou confirmar (fotos, preços, placeholders marcados).
