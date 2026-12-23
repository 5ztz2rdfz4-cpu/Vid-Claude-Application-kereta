#!/bin/bash
# lihat.sh <bm|en> <masa,masa,...> <nama> : bingkai -> satu helaian work/<nama>.jpg
cd "$(dirname "$0")/.." ; O=$PWD/work/s_$3; (cd $1; npx --yes hyperframes@0.9.103 snapshot --at "$2" --no-end --keep -o $O >$O.log 2>&1 || tail -5 $O.log)
python3 - $O $PWD/work/$3.jpg "$2" <<'P'
import sys; from PIL import Image, ImageDraw
O,out,ts=sys.argv[1:]; im=[]
for t in ts.split(","): 
    i=Image.open(f"{O}/at-{float(t):g}s.png").convert("RGB").resize((432,768),Image.LANCZOS); ImageDraw.Draw(i).text((8,4),t,fill=(0,255,120)); im.append(i)
c=min(6,len(im)); r=-(-len(im)//c); s=Image.new("RGB",(c*436,r*772)); [s.paste(i,((k%c)*436,(k//c)*772)) for k,i in enumerate(im)]; s.save(out,quality=88)
P
