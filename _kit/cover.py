# 3:4 cover (1080x1440) on the fixed cover template (plate.png from cover_kit): white title, gold capsule, navy capsule, object on the floor.
# Usage: python3 _kit/cover.py <project_dir>   (reads COVER dict from spec.py) -> renders/<slug>-cover.png
import sys, os, json, shutil, subprocess, html as H
KIT = os.path.dirname(os.path.abspath(__file__)); P = os.path.abspath(sys.argv[1]); slug = os.path.basename(P)
SP = {}; exec(open(os.path.join(P, "spec.py")).read(), SP); C = SP["COVER"]
cd = os.path.join(P, "cover"); os.makedirs(cd, exist_ok=True)
shutil.copy(os.path.join(KIT, "base/cover/plate.png"), cd)
objs = C["objs"]  # list of {"img": path (transparent PNG/WebP cutout), "x":, "y":, "w":}
oh = ""
for j, o in enumerate(objs):
    b = f"obj{j}" + os.path.splitext(o["img"])[1]; shutil.copy(o["img"], os.path.join(cd, b))
    sw = o["w"] * 0.95
    oh += (f'<div class=sh style="left:{o["x"]+o["w"]*0.03:.0f}px;top:{o["y"]+o.get("h",o["w"]*0.5)*0.86:.0f}px;width:{sw:.0f}px;height:{o["w"]*0.11:.0f}px;opacity:.8"></div>'
           f'<img class=car src="{b}" style="left:{o["x"]}px;top:{o["y"]}px;width:{o["w"]}px;{o.get("style","")}">')
t, pill, sub = (H.escape(C[k]) for k in ("title", "pill", "sub"))
ts, ps, ss = C.get("ts", 132), C.get("ps", 100), C.get("ss", 46)
doc = f'''<!doctype html><meta charset=utf-8><link href="https://fonts.googleapis.com/css2?family=Montserrat:ital,wght@1,800;1,900&display=block" rel="stylesheet"><style>
*{{margin:0;box-sizing:border-box}}body{{width:1088px;height:1446px;overflow:hidden;position:relative;background:url(plate.png);font-family:Montserrat;font-style:italic;font-weight:900}}
.car{{position:absolute;filter:contrast(1.06) saturate(1.18) brightness(1.1)}}
.sh{{position:absolute;background:#020814;filter:blur(16px);border-radius:50%}}
.title{{position:absolute;left:0;top:0;width:1088px;height:700px;transform:rotate(-4.2deg);transform-origin:50% 60%}}
.t{{position:absolute;white-space:nowrap;line-height:1;left:50%;transform:translateX(-50%)}}
.w{{background:linear-gradient(180deg,#fff 30%,#e9ecf2 60%,#b9bfcc 100%);-webkit-background-clip:text;color:transparent}}
.pill{{position:absolute;left:50%;transform:translateX(-50%)}}
</style><body>
{oh}
<div class=title>
 <div class="t fit" data-max="1000" style="top:262px;font-size:{ts}px;letter-spacing:-5px;color:#7d8594;text-shadow:0 1px #8d94a3,1px 2px #8d94a3,1px 3px #7d8594,2px 4px #6d7585,2px 5px #5c6474,3px 6px #4b5364,0 12px 14px rgba(0,8,35,.75),0 4px 30px rgba(0,8,35,.55)">{t}</div>
 <div class="t w fit" data-max="1000" style="top:262px;font-size:{ts}px;letter-spacing:-5px;padding:0 12px">{t}</div>
 <div class=pill id=p1 style="top:402px;width:930px;height:170px;border-radius:46px;background:linear-gradient(180deg,#ffd75a 0,#ffe68a 18%,#fdc021 55%,#f3a50c 100%);border:3px solid #fff0b4;box-shadow:0 3px 0 #c98207,0 6px 0 #a96a04,0 18px 30px rgba(0,8,35,.6),0 0 30px rgba(255,200,60,.45),inset 0 -8px 18px rgba(190,110,0,.35)"></div>
 <div class="t fit" data-max="860" style="top:429px;font-size:{ps}px;letter-spacing:-4.5px;color:#071c46;text-shadow:0 2px 0 rgba(255,240,180,.75)">{pill}</div>
 <div class=pill id=p2 style="top:560px;width:780px;height:80px;border-radius:30px;background:linear-gradient(180deg,#0d2450,#04102c);border:4px solid #ffc42e;box-shadow:0 0 16px rgba(255,190,40,.55),0 14px 22px rgba(0,8,35,.6)"></div>
 <div class="t fit" data-max="720" style="top:577px;font-size:{ss}px;font-weight:800;letter-spacing:-.6px;color:#fff;text-shadow:0 3px 4px rgba(0,0,0,.6)">{sub}</div>
 <svg style="position:absolute;left:470px;top:636px" width=340 height=40 viewBox="0 0 340 40"><path d="M0 36C90 10 200 2 340 10 220 10 110 18 0 36Z" fill="#ffc42e"/></svg>
 <svg style="position:absolute;left:820px;top:205px" width=120 height=120 viewBox="0 0 120 120"><g stroke="#d48a08" stroke-width="1.5" fill="#ffc933"><path d="M14 8l26 2-12 52-17-2z"/><path d="M66 30l22 14-36 36-12-9z"/><path d="M108 72l6 17-46 14-3-9z"/></g></svg>
</div>
<script>document.fonts.ready.then(()=>{{document.querySelectorAll('.fit').forEach(e=>{{let m=+e.dataset.max,f=parseFloat(getComputedStyle(e).fontSize);while(e.getBoundingClientRect().width>m&&f>30){{f-=2;e.style.fontSize=f+'px';}}}});
const a=document.querySelectorAll('.fit');a[0].style.fontSize=a[1].style.fontSize;document.body.dataset.ok=1;}});</script></body>'''
open(os.path.join(cd, "cover.html"), "w").write(doc)
js = f'''const {{chromium}}=require('playwright');(async()=>{{const b=await chromium.launch();const p=await b.newPage({{viewport:{{width:1088,height:1446}}}});
await p.goto('file://{cd}/cover.html');await p.waitForFunction(()=>document.body.dataset.ok);await p.waitForTimeout(400);await p.screenshot({{path:'{cd}/raw.png'}});await b.close();}})();'''
open(os.path.join(cd, "shot.cjs"), "w").write(js)
subprocess.run(f'cd /tmp && node "{cd}/shot.cjs"', shell=True, check=True)
out = os.path.join(P, "renders", slug + "-cover.png"); os.makedirs(os.path.dirname(out), exist_ok=True)
subprocess.run(f'ffmpeg -nostdin -loglevel error -y -i "{cd}/raw.png" -vf scale=1080:1440:flags=lanczos "{out}"', shell=True, check=True)
from PIL import Image; print(out, Image.open(out).size)
