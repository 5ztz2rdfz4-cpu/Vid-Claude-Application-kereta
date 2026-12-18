# Builds index.html: scene sub-compositions back to back + voice/music/SFX tracks.
import os, re, sys
TPL = sys.argv[1]
TOTAL = 39.9
SCENES = [("hook",0.0),("gear",4.30),("enjin",8.28),("ecoidle",13.46),("jimat",19.64),("laris",25.68),("cta",31.31),("outro",35.9)]
VOICE = 35.23
BG = 36.2
HEADER = (4.30, 31.6)
DUR = {"whoosh":0.57,"whoosh-short":0.57,"pop":0.72,"ping":1.3,"click-soft":0.37,"key-press":0.43,
       "impact-bass-1":2.1,"impact-bass-2":2.55,"sparkle":1.8,"riser":10.0,"whoosh-cinematic":5.5}
SFX = []
def s(name, t, vol, dur=None, fade=None):
    ms = {"riser": round(2.85 - (dur or 1.0), 2)}.get(name)
    SFX.append((name, t, vol, dur, fade, ms))
def at(scene, t): return dict(SCENES)[scene] + t
# hook: headline slam, car in, tag, strike-through on "Tapi", tiles, tile 5 + tooltip
s("impact-bass-2",0.0,0.42); s("whoosh",0.02,0.36); s("click-soft",0.04,0.8)
s("whoosh-short",0.42,0.28); s("pop",0.88,0.3)
s("riser",1.4,0.14,1.3,0.3)
s("impact-bass-1",2.66,0.32); s("whoosh-short",2.64,0.3); s("click-soft",2.68,0.85)
s("pop",2.8,0.34)
for i in range(5): s("pop",3.0+i*0.07,0.24)
s("pop",3.42,0.36); s("ping",4.04,0.22); s("sparkle",4.05,0.15)
# cuts between scenes
for name,t in SCENES[1:-1]: s("whoosh",t-0.1,0.36)
# fakta number badges
for name in ("gear","enjin","ecoidle","jimat","laris"): s("pop",at(name,0.05),0.4); s("click-soft",at(name,0.06),0.6)
# gear: shifter, knob to D, D-CVT slam, smooth line, bukan 4AT strike
s("pop",at("gear",0.5),0.32); s("click-soft",at("gear",1.4),0.6); s("click-soft",at("gear",1.8),0.9)
s("impact-bass-1",at("gear",2.06),0.3); s("pop",at("gear",2.07),0.36)
s("whoosh-short",at("gear",2.25),0.2)
s("pop",at("gear",3.02),0.3); s("whoosh-short",at("gear",3.48),0.24); s("click-soft",at("gear",3.5),0.9)
# enjin: icon, 3 cylinders, badge, 1.0L, gauge sweep, 67 hp
s("pop",at("enjin",0.6),0.3)
for i in range(3): s("pop",at("enjin",1.36+i*0.1),0.3)
s("click-soft",at("enjin",1.68),0.7)
s("impact-bass-1",at("enjin",2.18),0.28); s("pop",at("enjin",2.19),0.34)
s("click-soft",at("enjin",2.86),0.6); s("whoosh-short",at("enjin",3.3),0.22)
s("riser",at("enjin",3.6),0.17,1.1,0.2)
s("impact-bass-2",at("enjin",4.7),0.34); s("ping",at("enjin",4.72),0.24); s("sparkle",at("enjin",4.73),0.15)
# ecoidle: icon, SE, AV, ECO IDLE, traffic light sequence, engine auto off
s("pop",at("ecoidle",0.5),0.3); s("pop",at("ecoidle",1.42),0.36); s("pop",at("ecoidle",1.98),0.36)
s("impact-bass-1",at("ecoidle",2.94),0.28); s("whoosh-short",at("ecoidle",2.94),0.22)
s("whoosh-short",at("ecoidle",3.5),0.2)
s("click-soft",at("ecoidle",3.66),0.6); s("click-soft",at("ecoidle",3.98),0.6); s("click-soft",at("ecoidle",4.46),0.85); s("pop",at("ecoidle",4.5),0.26)
s("impact-bass-2",at("ecoidle",5.6),0.3); s("pop",at("ecoidle",5.72),0.36); s("sparkle",at("ecoidle",5.74),0.15)
# jimat: official stamp, pump draw, counter + car drive, 27.4 km pin
s("impact-bass-1",at("jimat",1.3),0.24); s("click-soft",at("jimat",1.31),0.85)
s("pop",at("jimat",2.0),0.3); s("whoosh-short",at("jimat",2.1),0.2); s("whoosh-short",at("jimat",3.0),0.2)
s("riser",at("jimat",3.0),0.15,0.85,0.2)
for i in range(8): s("key-press",at("jimat",3.84+i*0.14),0.3)
s("impact-bass-2",at("jimat",4.98),0.34); s("ping",at("jimat",5.0),0.26); s("sparkle",at("jimat",5.02),0.15); s("pop",at("jimat",5.03),0.32)
# laris: 5 pulse, date chip, rows, rank 3 punch, badge, number-1 tease
s("pop",at("laris",0.55),0.3); s("click-soft",at("laris",0.96),0.6)
s("whoosh-short",at("laris",1.7),0.2); s("whoosh-short",at("laris",1.94),0.24)
s("impact-bass-1",at("laris",3.24),0.3); s("pop",at("laris",3.25),0.38)
s("pop",at("laris",4.08),0.38); s("click-soft",at("laris",4.09),0.8)
s("ping",at("laris",4.9),0.2)
# cta: headline, podium rise, mystery disc, comment typing, send, esok chip
s("pop",at("cta",0.06),0.34)
for t in (0.3,0.5,0.9): s("pop",at("cta",t),0.26)
s("impact-bass-1",at("cta",1.9),0.3); s("pop",at("cta",1.92),0.36); s("sparkle",at("cta",1.95),0.15)
s("whoosh-short",at("cta",2.28),0.24)
for i in range(7): s("key-press",at("cta",2.52+i*0.08),0.42)
s("click-soft",at("cta",3.16),0.8); s("pop",at("cta",3.13),0.34); s("ping",at("cta",3.2),0.22)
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
for i,(n,t,v,d,f,ms) in enumerate(SFX):
    d = d or DUR[n]
    lane = next(k for k in range(12, 40) if lane_end.get(k, -1) <= t)
    lane_end[lane] = t + d
    fa = f' data-fade-out="{f}"' if f else ""
    if ms: fa += f' data-media-start="{ms}"'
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
