# Contexto do projeto (para continuar depois de /clear)

Última atualização: 30/11/2026. Branch de trabalho: `ccr-ea7e5f22-rv4l9e` (repo felipeluna92/agentesites).
Responda sempre em português do Brasil.

## O que é este repositório
Um "super agente" do Claude Code para criar sites profissionais para negócios locais
(agente `super-site-builder` + skills em `.claude/skills/`). Ver `CLAUDE.md`.

### Comandos/skills próprios mais usados
- `/gerar-prompt-site` — gera o briefing no formato padrão (o da My Pets Special) em `sites/<slug>/PROMPT.md`.
- `/direcao-de-marca` — framework do curso (prompt 01) + estrutura para saúde (prompt 02).
- `/previa-site` — prévia curta para abordar cliente; padrão mínimo em
  `.claude/skills/previa-site/references/padrao-conceito.md` (análise do site do Marcinho).
- `/site-cinematico` — vídeo por IA → quadros WebP → canvas controlado pela rolagem
  (técnica dos 7 vídeos de referência; análise em `docs/analise-videos-referencia.md`;
  scripts `frames.sh` e `trocar-fundo.py`).
- Também instaladas: design-taste-frontend, frontend-design, impeccable, shadcn, design-md,
  web-design-guidelines, seo-audit, core-web-vitals/performance, chrome-devtools, agent-browser,
  21st-ui, find-skills; plugin Superpowers.

## Preferências do usuário (aprendidas)
- Quer resultado **profissional e nada genérico**; critica quando parece template.
- Prefere **fotos reais** do cliente a imagens geradas por IA.
- **Pergunte antes de gastar créditos** (ElevenLabs) — mostre estimativa; ele às vezes recusa.
- **Não usar Refero** (não vai pagar) — foi removido de tudo.
- Linguagem: usar "pet", nunca "bicho".
- Muitas vezes acessa pelo **celular**: publicar prévias como Artifact (link privado) para ele ver.
- No PC (Windows, usuário "diego"): Claude Code instalado em `C:\Users\diego\.local\bin`
  (PATH ajustado); projeto em `C:\Users\diego\agentesites`; pode precisar de `git pull`.
- Nunca inventar preços, depoimentos, nomes, números; o que faltar vira `[CONFIRMAR]`.

## Clientes / sites

### HelloDent Odontologia — `sites/hellodent/site/`
- Clínica em Rua São José, 835, Centro, Piracicaba/SP. Google 5,0 (290). WhatsApp do Instagram
  (19) 99318-3228 — **o Google Maps mostra outro número: (19) 97825-3627 (a confirmar)**.
- Prévia publicada: https://claude.ai/artifact/7tL17gHvGdNMLTcG4V7PhA (privada).
- Estado: todo o preto trocado por **bege** (#e8ddcb) e texto café (#2a231e) a pedido do usuário;
  a marca real é preto+amarelo — a versão preta está no histórico do git (antes do commit "replace black with warm beige").
- Hero com paciente (IA, "Imagem ilustrativa"); cena cinematográfica do implante se montando
  (Kling 3 Pro, 121 quadros em `assets/seq/implante/`, fundo re-chaveado para bege);
  tratamentos como lista editorial (Protocolo e Próteses só tipografia); "Qual é o seu caso?" → WhatsApp.
- Pendências: logo oficial (hoje texto), nome/CRO do dentista, depoimentos reais, telefone certo.
  Relatório em `sites/hellodent/site/REPORT.md`. Lighthouse celular ~91/100/100/100.

### My Pets Special - Banho e Tosa — `sites/mypets-special/`
- Pet shop, Rua Inácio da Cunha Caldeira, 631, Vila Fátima, Piracicaba/SP. WhatsApp (19) 98421-2417.
  Seg–sex 9h–20h, sáb 8h–14h. Instagram @mypetsspecial. Google 4,9 (129). Cores da marca: azul e dourado.
- Prévia publicada: https://claude.ai/artifact/NpRiD6dGk5QFmg6LRC1wcX (privada; mapa aparece em branco
  só no visualizador do Claude).
- Um único `index.html` (briefing do usuário seguido à risca). Acento azul #1d4f91 (única cor de ação),
  dourado #c99a2e só decorativo, DM Serif Display + Nunito Sans.
- Conceito: **"O toque final"** — pets saem do banho com laço/gravata/colar/presilha (visto nas fotos reais).
- Fotos reais do cliente em `fotos/` (EXIF removido): Lulu de gravatinha (hero), Cocker de colar de uva
  e pretinho de gravata de Natal (polaroides), `og-pet-pos-banho.jpg`.
- **Figma**: biblioteca "My Pets Special — Biblioteca" (equipe Principal):
  https://www.figma.com/design/NptnAxTKj127rJ7uteF3ff — variáveis com nomes do CSS, estilos de texto,
  17 ícones próprios (azul + detalhe dourado, incl. laço), Botão (3 estilos × 2 tamanhos), chip de ícone,
  selo de avaliação, selo da marca "M" com patinha (provisório). SVGs exportados em `assets/figma/`
  e usados no sprite do site. (Downloads de figma.com são bloqueados na nuvem: exportar via
  `node.exportAsync({format:'SVG_STRING'})` dentro do use_figma.)
- Pendências em `sites/mypets-special/PENDENCIAS.md`: preços por porte [CONFIRMAR], tipos de tosa,
  planos, domingo, se acessórios são inclusos, autorização dos tutores para as fotos, logo oficial,
  fotos opcionais de equipe/espaço. Lighthouse celular 98/100/100/100.

## Ambiente / ferramentas
- Nuvem: rede liberada para Instagram (bloqueia sem login), Google Maps (funciona), ElevenLabs, YouTube.
- ElevenLabs conectado (imagens e vídeo: Kling 3 Pro com start/end frame, ~3.400 créditos/5 s sem áudio).
- Figma conectado (conta com várias equipes; usar "Principal").
- Vercel conectado (ainda não publicamos nenhum site lá — oferecer quando o usuário quiser link público).
- MCPs no `.mcp.json`: mobbin (precisa conta), shadcn, chrome-devtools, 21st (precisa chave em
  TWENTY_FIRST_API_KEY no PC).
- Testes: servidor local `python3 -m http.server`, prints com Playwright (pré-instalado),
  Lighthouse via `npx lighthouse@12` com o Chromium do Playwright.

## Próximos passos sugeridos
- My Pets: receber preços/confirmacões e substituir os [CONFIRMAR]; publicar na Vercel quando aprovado.
- HelloDent: decidir bege vs preto; confirmar telefone; logo oficial.
