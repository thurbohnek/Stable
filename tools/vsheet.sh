#!/bin/bash
# vsheet.sh video.mp4 out.jpg t1 t2 ...
v=$1;o=$2;shift 2;i=0;fs=""
for t in "$@";do ffmpeg -loglevel error -y -ss $t -i $v -frames:v 1 -vf scale=360:640 /tmp/vs_$i.png;fs="$fs /tmp/vs_$i.png";i=$((i+1));done
python3 -c "
import sys;from PIL import Image
ims=[Image.open(f) for f in sys.argv[2:]];W=Image.new('RGB',(360*len(ims),640))
[W.paste(m,(i*360,0)) for i,m in enumerate(ims)];W.save(sys.argv[1],quality=85)" $o $fs
