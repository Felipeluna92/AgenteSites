# O padrão a bater: site guiado por conceito

Referência: marcinho-estetica.vercel.app (estética automotiva, Piracicaba). É o nível mínimo de
toda prévia. **Estude o método, nunca copie textos, nomes ou identidade dele.**

## Por que ele não é genérico

### 1. Um conceito que nasce do mundo do cliente
Tudo deriva de uma ideia: *o box de lavagem como pista/oficina de precisão*.
- O vocabulário vem do ramo: "box", "volta 01–04" (as etapas viram voltas de pista), "saída do
  box", "Pronto pra rua", "Picape também".
- Os detalhes visuais vêm do ambiente real: a luz hexagonal do teto vira seção ("A luz não
  mente.") e animação (`hex-flicker`, `sweep` de luz); a faixa de zebra de pista (`.kerb`,
  listras amarelo/preto); a cor secundária se chama `pista` (verde).
- O rodapé é um **recibo/ticket** ("Nº 2026", "Serviço: Capricho", "OBRIGADO · VOLTE SEMPRE").

Pergunta-chave: *qual objeto, lugar ou ritual real desse negócio pode virar a linguagem do site?*

### 2. Copy com atitude, curta e local
- Hero por contraste: "Lavado é uma coisa. Caprichado é outra."
- Títulos de 2 tempos: "Preço na mesa. Sem surpresa." / "Quatro voltas. Nenhum atalho." /
  "A luz não mente." / fechamento: "Traz que a gente capricha."
- Subtítulo com fatos concretos (cidade, tipos de veículo, "debaixo da luz").
- Legendas de foto como de revista: "Fiat Pulse · saída do box · sem filtro".
- Nada de "Bem-vindo", "qualidade e excelência", "soluções", "seu sorriso é nossa prioridade".

### 3. Tipografia com personalidade (trio)
- **Display**: sans larga e pesada em CAIXA ALTA (Archivo, `font-stretch:125%`, peso 800,
  `line-height:.85–.9`, `letter-spacing:-.035em`), tamanhos enormes (`clamp(54px,9.4vw,148px)`,
  números até 280px).
- **Acento**: serifada itálica misturada no meio do título (Instrument Serif italic) — uma ou duas
  palavras por título.
- **Rótulos**: monoespaçada em caixa alta com tracking (`.14em`, 12px) para numeração
  ("01 Manifesto", "02 Serviços & preços").
- Corpo: Inter Tight 17px, `line-height:1.55`.

### 4. Paleta curta e com nome
`ink #0d0e0f` / `paper #f1eee6` (off-white quente, não branco) / `signal #f5c518` (o amarelo da
marca) / `pista #0e6a43` (um segundo acento, raro) / `muted` e `fog` para texto secundário.
Textura de **grão** (SVG noise, opacity .07) por cima das áreas escuras. Raio quase zero (2px) e
pílula só nos botões.

### 5. Estrutura editorial numerada
Hero → letreiro (marquee) de serviços → 01 Manifesto (3 princípios numerados) → 02 Serviços &
preços → foto-destaque com legenda → 03 Processo em etapas → 04 O lugar (galeria com legendas) →
05 Avaliações reais do Google → 06 Onde fica (rota, horário, telefone, Instagram) → fechamento
gigante com CTA → rodapé-recibo.

### 6. Uma peça útil e interativa
Seletor de serviço + tipo de carro que **monta a mensagem do WhatsApp pronta** com o preço. A
prévia deve ter pelo menos uma interação que resolve algo real do cliente (escolher
procedimento, simular, agendar, ver antes/depois).

### 7. Movimento com propósito
Marquee infinito de serviços (38s), brilho (`sheen`) passando no botão ao hover, varredura de luz
(`sweep`), sublinhado que cresce nos links, leve zoom em fotos ao hover, entrada do hero.
Tudo desligado com `prefers-reduced-motion`.

### 8. Prova real e contato completo
Nota e número de avaliações do Google no hero, 2 depoimentos **reais** citados, link "Ler
todas →". Endereço completo com CEP, horário, telefone, Instagram, "Abrir rota no Google Maps ↗".
CTA de WhatsApp fixo no mobile (com `safe-area-inset-bottom`).

## Como aplicar a um novo cliente (antes de qualquer código)

Escreva uma **ficha de conceito** de 8 linhas:
1. Conceito em uma frase (o mundo do cliente como linguagem).
2. 6–10 palavras do vocabulário do ramo que vão aparecer nos títulos.
3. 2–3 elementos visuais tirados do espaço real (das fotos dele) que viram detalhe ou animação.
4. Hero por contraste ou afirmação forte (máx. 8 palavras).
5. Títulos das seções numeradas (2 tempos cada).
6. A peça interativa útil.
7. Paleta com nomes próprios (a partir da marca) + o trio tipográfico.
8. O rodapé/fechamento temático (o equivalente ao "recibo").

Exemplo de direção (HelloDent — clínica de implantes, preto e amarelo-limão, madeira ripada,
mármore, luz quente de LED): conceito "o sorriso como projeto de precisão sob a luz"; vocabulário
de planejamento, encaixe, protocolo, raio-x, antes/depois; a faixa de LED vira linha de luz que
percorre a página; peça interativa: "Qual é o seu caso?" (falta um dente / vários / prótese que
incomoda / estética) → mensagem pronta no WhatsApp; rodapé como **ficha clínica/cartão de
retorno**.
