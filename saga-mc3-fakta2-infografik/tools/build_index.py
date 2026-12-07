# Builds index.html: scene sub-compositions back to back + voice/music/SFX tracks.
import os, re, sys
TPL = sys.argv[1]
TOTAL = 39.9
SCENES = [("hook",0.0),("enjin",7.70),("platform",14.25),("varian",18.20),("waranti",23.92),("servis",28.56),("cta",34.18),("outro",36.55)]
VOICE = 36.77
BG = 37.0
HEADER = (7.70, 28.85)
DUR = {"whoosh":0.57,"whoosh-short":0.57,"pop":0.72,"ping":1.3,"click-soft":0.37,"key-press":0.43,
       "impact-bass-1":2.1,"impact-bass-2":2.55,"sparkle":1.8,"riser":10.0,"whoosh-cinematic":5.5}
SFX = []
def s(name, t, vol, dur=None, fade=None): SFX.append((name, t, vol, dur, fade))
def at(scene, t): return dict(SCENES)[scene] + t
# hook: headline slam, car in, chip pulse, part-1 ticks, flip to part 2, tile 5, red tip
s("impact-bass-2",0.0,0.42); s("whoosh",0.02,0.36); s("click-soft",0.04,0.8)
s("whoosh-short",0.42,0.28); s("pop",0.88,0.32)
for i in range(5): s("pop",2.42+i*0.08,0.26)
s("ping",2.85,0.2)
s("whoosh-short",3.86,0.26); s("click-soft",4.02,0.7)
s("impact-bass-1",4.78,0.3); s("click-soft",4.79,0.8)
for i in range(5): s("key-press",4.96+i*0.07,0.45)
s("pop",5.9,0.4); s("sparkle",5.92,0.16)
s("pop",5.96,0.42)
s("riser",5.6,0.16,2.1,0.3)
# cuts between scenes
for name,t in SCENES[1:-1]: s("whoosh",t-0.1,0.38)
# fakta number badges
for name in ("enjin","platform","varian","waranti","servis"): s("pop",at(name,0.05),0.4); s("click-soft",at(name,0.06),0.6)
# enjin: icon draw, BARU, 1.5L, i-GT, gauge sweep, 118 hp
s("whoosh-short",at("enjin",0.68),0.22); s("pop",at("enjin",1.85),0.36); s("click-soft",at("enjin",1.86),0.7)
s("impact-bass-1",at("enjin",2.3),0.28); s("pop",at("enjin",2.31),0.36)
s("click-soft",at("enjin",3.68),0.7); s("whoosh-short",at("enjin",4.3),0.22)
s("riser",at("enjin",4.6),0.18,1.45,0.2)
s("impact-bass-2",at("enjin",6.02),0.36); s("ping",at("enjin",6.04),0.26); s("sparkle",at("enjin",6.05),0.16)
# platform: scan, AMA stamp, owned check
s("whoosh-cinematic",at("platform",0.72),0.18,1.3,0.3); s("click-soft",at("platform",1.6),0.6)
s("impact-bass-1",at("platform",2.2),0.3); s("click-soft",at("platform",2.21),0.85)
s("pop",at("platform",2.86),0.34); s("ping",at("platform",3.26),0.28); s("sparkle",at("platform",3.28),0.16)
# varian: car in, table rows, highlights, 4AT pills, premium, CVT
s("whoosh-short",at("varian",0.42),0.26); s("pop",at("varian",0.9),0.34)
s("whoosh-short",at("varian",1.2),0.22)
s("click-soft",at("varian",1.91),0.65); s("click-soft",at("varian",2.49),0.65)
s("pop",at("varian",3.74),0.38); s("pop",at("varian",3.84),0.32)
s("click-soft",at("varian",4.37),0.65)
s("impact-bass-1",at("varian",5.25),0.3); s("pop",at("varian",5.26),0.38); s("sparkle",at("varian",5.28),0.16)
# waranti: shield, 5, ATAU slam, odometer, note
s("whoosh-short",at("waranti",0.6),0.26); s("pop",at("waranti",1.3),0.4)
s("whoosh-short",at("waranti",1.98),0.26); s("impact-bass-1",at("waranti",2.12),0.28); s("click-soft",at("waranti",2.13),0.8)
for i in range(8): s("key-press",at("waranti",2.66+i*0.14),0.32)
s("ping",at("waranti",3.8),0.28); s("sparkle",at("waranti",3.82),0.16)
s("pop",at("waranti",2.95),0.26)
# servis: hot tag, track, 1,000 pin, strike, drive, 10,000 pin, result, check
s("pop",at("servis",0.48),0.38); s("whoosh-short",at("servis",0.9),0.24); s("pop",at("servis",1.3),0.3)
s("pop",at("servis",2.0),0.36); s("click-soft",at("servis",2.72),0.85); s("whoosh-short",at("servis",2.72),0.22)
s("whoosh",at("servis",3.05),0.3)
s("impact-bass-2",at("servis",3.58),0.36); s("pop",at("servis",3.59),0.4)
s("whoosh-short",at("servis",3.95),0.22); s("pop",at("servis",4.05),0.34)
s("ping",at("servis",5.1),0.3); s("sparkle",at("servis",5.12),0.18)
# cta: headline, tiles, highlight run, comment box, typing, send
s("pop",at("cta",0.06),0.36)
for i in range(5): s("pop",at("cta",0.3+i*0.06),0.22)
for i in range(5): s("click-soft",at("cta",0.84+i*0.1),0.5)
s("whoosh-short",at("cta",1.45),0.24)
for i in range(6): s("key-press",at("cta",1.83+i*0.06),0.45)
s("click-soft",at("cta",2.2),0.8); s("ping",at("cta",2.24),0.24)
# outro: logo closing
s("whoosh-cinematic",at("outro",-0.15),0.3,2.8,0.4); s("impact-bass-1",at("outro",0.36),0.4)
s("pop",at("outro",0.78),0.28); s("pop",at("outro",1.1),0.28); s("sparkle",at("outro",2.25),0.25,1.1)

tpl = open(TPL + "/index.html").read()
head = tpl[: tpl.index("<body>")]
if ".fx-head" not in head:
    head = head.replace("    </style>\n  </head>", open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "fx_head.css")).read() + "    </style>\n  </head>")
lines = []
def comp(cid, start, dur, track, z, kind="graphics"):
    lines.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html"\n'
                 f'        data-start="{start}" data-duration="{dur}" data-track-index="{track}" data-track-kind="{kind}"\n'
                 f'        data-width="1080" data-height="1920" style="z-index:{z}"></div>')
lines.append("      <!-- persistent dark background -->")
comp("bg", 0, BG, 0, 1)
lines.append("\n      <!-- scenes, back to back -->")
for i,(cid,st) in enumerate(SCENES):
    en = SCENES[i+1][1] if i+1 < len(SCENES) else TOTAL
    comp(cid, st, round(en-st,2), 1, 6 if cid=="outro" else 3)
lines.append("\n      <!-- brand header (scene 2 to CTA) -->")
comp("header", HEADER[0], HEADER[1], 2, 4)
lines.append("\n      <!-- karaoke captions -->")
comp("captions", 0, SCENES[-1][1], 3, 5, "captions")
lines.append('\n      <!-- voice (denoised, EQ\'d, compressed, -15 LUFS; stutter/filler lines cut, pauses tightened) -->')
lines.append(f'      <audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="{VOICE}"\n        data-track-index="10" data-volume="1"></audio>')
lines.append('      <!-- music bed (ducked under the voice) -->')
lines.append(f'      <audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0" data-duration="{TOTAL}"\n        data-track-index="11" data-volume="1" data-timeline-role="music"></audio>')
lines.append('      <!-- sound effects -->')
lane_end = {}
for i,(n,t,v,d,f) in enumerate(SFX):
    d = d or DUR[n]
    lane = next(k for k in range(12, 40) if lane_end.get(k, -1) <= t)
    lane_end[lane] = t + d
    fa = f' data-fade-out="{f}"' if f else ""
    lines.append(f'      <audio id="sfx-{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.2f}" data-duration="{d}" data-track-index="{lane}" data-volume="{v}"{fa}></audio>')
body = f'''<body>
    <div
      id="root"
      data-composition-id="main"
      data-start="0"
      data-duration="{TOTAL}"
      data-width="1080"
      data-height="1920"
    >
{chr(10).join(lines)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
'''
open("index.html","w").write(head + body)
print(len(SFX), "sfx")
