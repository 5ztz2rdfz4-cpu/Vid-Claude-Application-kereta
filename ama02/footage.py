# Adds real footage cards to a built HyperFrames project. Usage: python3 ama02/footage.py <project_dir>   (run after ads.py / bb.py)
# Reads <project_dir>/footage.json, written by spec.py: [{src, t, d, x, y, w, h, look: gold|white, rings: [{cx, cy, r, t, tx}]}] with times in absolute seconds.
# <video> tags go straight under the root: HyperFrames does not play videos that sit inside a timed wrapper.
import sys, os, json, shutil, re
P = os.path.abspath(sys.argv[1]); HERE = os.path.dirname(os.path.abspath(__file__)); F = json.load(open(P + "/footage.json")); I = P + "/index.html"
s = open(I).read(); s = re.sub(r"<!--FT-->.*?<!--/FT-->\n?", "", s, flags=re.S); s = re.sub(r"/\*FT\*/.*?/\*/FT\*/", "", s, flags=re.S); os.makedirs(P + "/assets/video", exist_ok=True)
rows, js, last = [], [], {}
LOOK = {"gold": ("border:4px solid rgba(226,184,104,.95);box-shadow:0 30px 70px rgba(0,0,0,.6),0 0 60px rgba(212,168,86,.2)", 34, "#f3dca4"), "white": ("border:12px solid #fff;box-shadow:0 0 0 7px #0e1117,0 26px 0 4px rgba(14,17,23,.28)", 38, "#ffcb1f")}
for k, c in enumerate(F):
    f = c["src"] + ".mp4"; shutil.copy(os.path.join(HERE, "footage", f), P + "/assets/video/" + f); css, r, col = LOOK[c.get("look", "gold")]; t, d = c["t"], c["d"]
    box = f'left:{c["x"]}px;top:{c["y"]}px;width:{c["w"]}px;height:{c["h"]}px'
    rows.append(f'      <video id="ft{k}" class="clip" src="assets/video/{f}" muted playsinline data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{70+k%2}" style="position:absolute;{box};object-fit:cover;border-radius:{r}px;z-index:3"></video>')
    b = 12 if c.get("look") == "white" else 4; bx = f'left:{c["x"]-b//2}px;top:{c["y"]-b//2}px;width:{c["w"]+b}px;height:{c["h"]+b}px'
    rows.append(f'      <div id="ft{k}f" class="clip" data-start="{t:.3f}" data-duration="{d:.3f}" data-track-index="{72+k%2}" style="position:absolute;{bx};box-sizing:border-box;{css};border-radius:{r+b//2}px;z-index:3"></div>')
    for j, g in enumerate(c.get("rings", [])):
        q = f"ft{k}r{j}"; D = t + d - g["t"]
        rows.append(f'      <div id="{q}" class="clip" data-start="{g["t"]:.3f}" data-duration="{D:.3f}" data-track-index="{74+k%2}" style="position:absolute;left:{g["cx"]-g["r"]}px;top:{g["cy"]-g["r"]}px;width:{2*g["r"]}px;height:{2*g["r"]}px;z-index:3"><div id="{q}i" style="position:absolute;inset:0;border-radius:50%;border:9px solid {col};box-shadow:0 0 0 4px rgba(0,0,0,.55),0 0 34px {col}"></div></div>')
        js.append(f'tl.fromTo("#{q}i",{{scale:2.4,opacity:0}},{{scale:1,opacity:1,duration:.28,ease:"power4.in"}},{g["t"]:.3f});tl.fromTo("#{q}i",{{scale:1}},{{scale:1.12,duration:.3,yoyo:true,repeat:{max(1,int((D-.35)/.3))},ease:"sine.inOut",immediateRender:false}},{g["t"]+.3:.3f});')
i = re.search(r"[ ]*<audio ", s).start(); s = s[:i] + "<!--FT-->\n" + "\n".join(rows) + "\n<!--/FT-->\n" + s[i:]
if 'const tl' not in s: s = s.replace('window.__timelines["main"]=gsap.timeline({paused:true});', 'const tl=gsap.timeline({paused:true});window.__timelines["main"] = tl;')
m = 'window.__timelines["main"] = tl;'; assert m in s; s = s.replace(m, "/*FT*/" + "".join(js) + "/*/FT*/" + m); open(I, "w").write(s); print("footage", len(F), "clips,", len(js), "rings")
