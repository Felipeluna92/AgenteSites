#!/usr/bin/env bash
# Converte um vídeo (gerado por IA ou filmado) em sequência de quadros WebP para scroll.
# Uso: frames.sh <video.mp4> <pasta-saida> [fps=24] [largura=1600] [qualidade=72]
# Gera <pasta-saida>/0001.webp ... e imprime o total de quadros (use em data-frames).
# Também gera uma versão menor para celular em <pasta-saida>/m/ (largura 900).
set -euo pipefail
IN="$1"; OUT="$2"; FPS="${3:-24}"; W="${4:-1600}"; Q="${5:-72}"
mkdir -p "$OUT/m"
ffmpeg -v error -y -i "$IN" -vf "fps=$FPS,scale=$W:-2:flags=lanczos" -c:v libwebp -quality "$Q" -compression_level 6 "$OUT/%04d.webp"
ffmpeg -v error -y -i "$IN" -vf "fps=$FPS,scale=900:-2:flags=lanczos" -c:v libwebp -quality "$((Q-6))" -compression_level 6 "$OUT/m/%04d.webp"
N=$(ls "$OUT"/*.webp | wc -l)
SIZE=$(du -sh "$OUT" | cut -f1)
echo "frames=$N  tamanho=$SIZE  ->  data-frames=\"$N\" data-src=\"$OUT/\""
