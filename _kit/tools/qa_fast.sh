#!/bin/bash
# qa_fast.sh <project_dir> <out.jpg> [t1,t2,...]   contact sheet like qa.sh, but the frames are captured by 3 processes at once (N=frames, W=thumb width, C=columns)
P=$(realpath "$1"); O=$(realpath -m "$2"); D=$(mktemp -d); T=$3
[ -z "$T" ] && T=$(python3 -c "
import re; e=float(re.search(r'data-composition-id=\"main\"[^>]*data-duration=\"([0-9.]+)\"',open('$P/index.html').read()).group(1)); n=${N:-24}; print(','.join(f'{.3+i*(e-.6)/(n-1):.2f}' for i in range(n)))")
cd "$P" || exit 1
for g in 0 1 2; do L=$(python3 -c "print(','.join('$T'.split(',')[$g::3]))"); [ -n "$L" ] && (npx --yes hyperframes@0.9.103 snapshot --at "$L" --no-end -o $D/$g >$D/log$g 2>&1 || tail -5 $D/log$g) & done; wait
python3 - "$D" "$O" ${W:-300} ${C:-8} <<'PY'
import sys,glob,re
from PIL import Image,ImageDraw
fs=[f for f in glob.glob(sys.argv[1]+"/**/*.png",recursive=True) if "contact" not in f]; g=lambda f: float(re.findall(r"(\d+(?:\.\d+)?)s?\.png",f)[-1]); fs.sort(key=g); w=int(sys.argv[3]); h=w*16//9; c=min(int(sys.argv[4]),len(fs)) or 1; r=-(-len(fs)//c); S=Image.new("RGB",(c*w,r*h))
for i,f in enumerate(fs): im=Image.open(f).convert("RGB").resize((w,h)); ImageDraw.Draw(im).text((6,6),str(g(f)),fill=(0,255,0)); S.paste(im,(i%c*w,i//c*h))
S.save(sys.argv[2],quality=88); print(len(fs),"frames ->",sys.argv[2])
PY
rm -rf $D
