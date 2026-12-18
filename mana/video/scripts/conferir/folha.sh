#!/bin/bash
# uso: folha.sh chave  -> folha-<chave>.jpg com 18 quadros
S=/tmp/claude-0/-home-claude/0d76ec6e-c8d9-5dc6-8e05-2c900b91bd0d/scratchpad/ck; f=$1; V=/home/claude/aprontamidia/mana/videos/oracao/$f.mp4
d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $V); rm -f $S/q*.jpg
for i in $(seq 0 17); do t=$(python3 -c "print(round($i*($d-0.6)/17,1))"); ffmpeg -v error -y -ss $t -i $V -frames:v 1 -vf "scale=270:480,drawtext=text='$t':x=4:y=4:fontsize=20:fontcolor=yellow:box=1:boxcolor=black@0.6" $S/q$(printf %02d $i).jpg; done
python3 -c "
from PIL import Image;import glob
fs=sorted(glob.glob('$S/q*.jpg'));n=9;im=Image.new('RGB',(270*n,480*2))
[im.paste(Image.open(f),((i%n)*270,(i//n)*480)) for i,f in enumerate(fs)];im.save('$S/folha-$f.jpg',quality=82)"
