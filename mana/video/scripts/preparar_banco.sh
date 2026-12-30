#!/bin/bash
# Refaz o banco de clipes das orações (public/oracao/banco-manha|banco-noite) a partir dos originais do Pexels
# que ficam no Mac do Doug em ~/Downloads/mana-oracoes/<banco>/originais. Rodar NO MAC (device_bash), porque
# os originais são 4K e pesados: sai 1080x1920, 30 fps, 13 s, sem áudio, em <banco>/prontos/<id>.mp4.
# Depois: device_stage_files dos prontos e copiar para public/oracao/<banco>/ no container.
# Desde 30/12/2026 os originais guardados no Mac já são os de 1080 de largura (leves): dá pra trazer com device_stage_files
# e rodar esta mesma linha do ffmpeg no contêiner, salvando direto em public/oracao/<banco>/<id>.mp4 (ver scripts/VOZ.md).
# uso: preparar_banco.sh banco-noite 6670423 13203979 ...
b=$1; shift; cd $HOME/mnt/Downloads/mana-oracoes/$b; mkdir -p prontos
for id in "$@"; do
  [ -s prontos/$id.mp4 ] && continue
  f=$(ls originais/${id}[-_]* 2>/dev/null | head -1); [ -z "$f" ] && { echo "sem $id"; continue; }
  ffmpeg -nostdin -v error -y -t 13 -i "$f" -vf "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,fps=30,format=yuv420p" -an -c:v libx264 -preset veryfast -crf 19 prontos/$id.mp4 && echo "ok $id $(ffprobe -v error -show_entries format=duration -of csv=p=0 prontos/$id.mp4)"
done
