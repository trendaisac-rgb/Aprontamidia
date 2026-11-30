#!/bin/bash
cd /home/claude/aprontamidia/mana/video
export REMOTION_BROWSER=/opt/pw-browsers/chromium_headless_shell-1243/chrome-headless-shell-linux64/chrome-headless-shell
mkdir -p .tmp/or ../videos/oracao
for k in "$@"; do
  echo "inicio $k $(date +%H:%M:%S)"
  npx remotion render src/index.ts Oracao .tmp/or/$k-bruto.mp4 --props=oracao/$k.json --browser-executable=$REMOTION_BROWSER --log=error --crf=20 --concurrency=2 --offthreadvideo-cache-size-in-bytes=600000000 > .tmp/or/$k-render.log 2>&1
  r=$?; echo "render $k saida=$r"
  [ $r -eq 0 ] && scripts/finalizar.sh .tmp/or/$k-bruto.mp4 ../videos/oracao/$k && echo "pronto $k $(date +%H:%M:%S)"
done
echo FIM
