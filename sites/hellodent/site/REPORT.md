# Relatório — prévia HelloDent

**Arquivo:** `sites/hellodent/site/index.html` (estático, abre com duplo clique ou em qualquer hospedagem).

## O que foi feito
- Estrutura do prompt "02 · Landing page para clínica e profissional de saúde" (curso), com a paleta trocada
  pela da marca (preto + amarelo HelloDent) e o conceito "sorriso como projeto sob a luz certa" (`CONCEITO.md`).
- Seções: hero com foto de paciente (recorte diagonal no computador, foto em cima no celular) e linha de luz · letreiro de tratamentos · 01 Especialidade (50/50) ·
  02 Tratamentos (seção fixada com rolagem horizontal no desktop) · 03 "Qual é o seu caso?" (mensagem pronta
  no WhatsApp) · 04 Consultório (colagem com as fotos reais) · 05 Avaliações (5,0 gigante) · 06 Onde fica ·
  fechamento · rodapé "cartão de retorno" · botão flutuante de WhatsApp.
- Motion: entrada do hero, linha de LED que acende com a rolagem, transição de cor entre seções, parallax,
  botões magnéticos (até 5px), cursor com rótulo "VER" sobre imagens, tudo desligado com
  `prefers-reduced-motion`. GSAP e fontes ficam na pasta `assets` (sem depender de internet).

## Checagens (rodadas de verdade)
- Prints em 1440×900 e 390×844, rolando a página inteira: sem rolagem horizontal, sem erros no console.
- Lighthouse (celular, servidor local sem compressão): Desempenho 88 · Acessibilidade 100 ·
  Boas práticas 100 · SEO 100. O desempenho tende a subir hospedado na Vercel (compressão + CDN).

## Honestidade de conteúdo
- Fotos do consultório: reais. Implante e pessoas: geradas por IA e marcadas "Imagem ilustrativa".
- Nenhum depoimento, nome de dentista ou credencial inventado. A seção de avaliações leva ao Google.

## Pendências para o site final
- Trocar o logotipo em texto pelo arquivo oficial da logo.
- Nome, CRO e foto do(a) dentista responsável (seção "Sobre o profissional" do prompt do curso).
- 3 depoimentos reais do Google (com permissão) e fotos de antes/depois autorizadas pelos pacientes.
