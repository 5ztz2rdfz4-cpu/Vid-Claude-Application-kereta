# After _kit/gen.py: serve GSAP and the fonts (Montserrat, Amiri for the Arabic) from the project, no CDN needed.
import os, re, shutil, sys
P = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); V = os.path.join(P, "vendor")
os.makedirs(os.path.join(P, "assets/vendor"), exist_ok=True); os.makedirs(os.path.join(P, "assets/fonts"), exist_ok=True)
shutil.copy(os.path.join(V, "gsap.min.js"), os.path.join(P, "assets/vendor/gsap.min.js"))
for f in os.listdir(os.path.join(V, "fonts")): shutil.copy(os.path.join(V, "fonts", f), os.path.join(P, "assets/fonts", f))
css = open(os.path.join(V, "fonts.css")).read()
f = os.path.join(P, "index.html"); s = open(f).read()
s = re.sub(r'<script src="https://cdn\.jsdelivr\.net/npm/gsap@[^"]+"></script>', '<script src="assets/vendor/gsap.min.js"></script>', s)
if "assets/fonts/" not in s: s = s.replace("<style>", "<style>\n" + css + "\n", 1)
open(f, "w").write(s); print("post ok")
