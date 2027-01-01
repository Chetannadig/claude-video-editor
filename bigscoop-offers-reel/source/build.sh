#!/bin/bash
# build.sh OUTNAME VOICEKEY [HM]   frames (3 parallel browsers) -> motion blur -> video + sound
cd "$(dirname "$0")"; O=$1; K=$2; export HM="$3" SUB=1 OUT=fr_$1; mkdir -p fr_$O bl_$O
node shot.js fx >/dev/null; python=../t/bin/python; $python audio.py $K $O.wav
N=$(node -e "const s=require('./sfx.json');console.log(Math.round(s.S.end*30))")
for s in 0 1 2; do node shot.js range $s $N 3 & done; wait
$python - $O $N <<'P'
import sys,os,numpy as np;from PIL import Image;from multiprocessing import Pool
O,N=sys.argv[1],int(sys.argv[2])
def go(i):
    f=[f'fr_{O}/{i:04d}_{k}.jpg' for k in range(8)]; f=[x for x in f if os.path.exists(x)]; d=f'bl_{O}/{i:04d}.jpg'
    if len(f)==1: 
        if os.path.lexists(d): os.unlink(d)
        os.link(f[0],d); return
    a=sum(np.asarray(Image.open(x).convert('RGB'),np.float32) for x in f)/len(f); Image.fromarray((a+.5).astype('uint8')).save(d,quality=95)
with Pool(3) as p: p.map(go,range(N))
P
ffmpeg -y -v error -framerate 30 -i bl_$O/%04d.jpg -i $O.wav -vf "format=yuv420p" -c:v libx264 -preset slow -crf 17 -maxrate 14M -bufsize 28M -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -ar 48000 -shortest -movflags +faststart $O.mp4
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,r_frame_rate -of compact $O.mp4
