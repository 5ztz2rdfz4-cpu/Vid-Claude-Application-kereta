#!/bin/bash
# QA contact sheet: qa.sh <project_dir> <out.jpg> [t1,t2,...]  (default: every ~1.45 s)
P=$(realpath "$1"); O=$(realpath -m "$2"); D=$(mktemp -d)
T=$3; if [ -z "$T" ]; then E=$(grep -o 'data-composition-id="main"[^>]*' $P/index.html | grep -o 'data-duration="[0-9.]*"' | head -1 | tr -dc '0-9.'); T=$(python3 -c "
e=$E; n=${N:-20}; print(','.join(f'{.35+i*(e-.9)/(n-1):.2f}' for i in range(n)))"); fi
cd $P && npx --yes hyperframes@0.9.103 snapshot --at $T --no-end -o $D >/dev/null 2>$D/err || tail -5 $D/err
python3 - "$D" "$O" <<'PY'
import sys,glob,re
from PIL import Image,ImageDraw
fs=[f for f in glob.glob(sys.argv[1]+"/**/*.png",recursive=True) if "contact" not in f]
fs.sort(key=lambda f: float(re.findall(r"(\d+(?:\.\d+)?)s?\.png",f)[-1])); w=300;h=533;c=min(8,len(fs)) or 1; r=-(-len(fs)//c)
S=Image.new("RGB",(c*w,r*h))
for i,f in enumerate(fs):
    im=Image.open(f).convert("RGB").resize((w,h)); ImageDraw.Draw(im).text((6,6),re.findall(r"(\d+(?:\.\d+)?)s?\.png",f)[-1],fill=(0,255,0)); S.paste(im,(i%c*w,i//c*h))
S.save(sys.argv[2],quality=86); print(len(fs),"frames ->",sys.argv[2])
PY
rm -rf $D
