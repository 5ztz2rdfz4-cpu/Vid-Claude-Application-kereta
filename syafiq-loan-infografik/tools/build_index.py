# Builds index.html: scene sub-compositions back to back + voice/music/SFX tracks.
import re, sys
TPL = sys.argv[1]
TOTAL = 39.9
SCENES = [("hook",0.0),("kawan",9.80),("sebab",15.95),("kesimpulan",27.80),("cta",31.95),("outro",35.55)]
VOICE = 38.23
BG = 36.2
DUR = {"whoosh":0.57,"whoosh-short":0.57,"pop":0.72,"ping":1.3,"click-soft":0.37,"key-press":0.43,
       "impact-bass-1":2.1,"impact-bass-2":2.55,"sparkle":1.8,"riser":10.0,"whoosh-cinematic":5.5}
SFX = []
def s(name, t, vol, dur=None, fade=None): SFX.append((name, t, vol, dur, fade))
# hook: headline, Syafiq card, salary counter, loan processing riser, DITOLAK stamp
s("whoosh",0.0,0.45); s("pop",0.48,0.4); s("click-soft",1.72,0.6)
s("whoosh-short",3.25,0.28); s("ping",4.25,0.3); s("sparkle",4.27,0.16)
s("whoosh-short",5.28,0.32); s("pop",5.46,0.4)
s("riser",6.0,0.22,3.25,0.25)
s("impact-bass-2",9.22,0.42); s("click-soft",9.24,0.9)
# cuts between scenes
for name,t in SCENES[1:-1]: s("whoosh",t-0.08,0.4)
# kawan: columns, VS, bar grows, LULUS
s("pop",9.88,0.38); s("pop",10.12,0.38); s("impact-bass-1",10.55,0.28)
s("whoosh-short",11.50,0.26); s("ping",13.65,0.28)
s("pop",14.32,0.45); s("ping",14.34,0.32); s("sparkle",14.36,0.22)
# sebab: three numbered cards
s("pop",16.22,0.42); s("whoosh-short",16.55,0.22); s("impact-bass-1",17.90,0.3); s("click-soft",17.92,0.7)
s("pop",19.10,0.4); s("pop",20.53,0.4)
s("whoosh-short",21.62,0.3); s("pop",21.82,0.42)
for i,t in enumerate((22.40,22.56,22.72,22.88,23.04)): s("click-soft" if i in (2,4) else "pop", t, 0.8 if i in (2,4) else 0.3)
s("whoosh-short",24.38,0.3); s("pop",24.57,0.42); s("pop",25.05,0.36)
s("pop",25.99,0.42); s("click-soft",26.70,0.7)
# kesimpulan: GAJI BESAR != LULUS, four tiles
s("whoosh-short",27.93,0.3); s("whoosh-short",28.38,0.3)
s("impact-bass-2",29.30,0.36); s("click-soft",29.31,0.85)
for i in range(4): s("pop",30.10+i*0.14,0.36)
s("sparkle",31.10,0.2)
# cta: checklist ticks, typed "SEMAK", button
s("pop",32.07,0.4); s("whoosh-short",32.20,0.26)
for t in (32.70,33.00,33.30): s("click-soft",t,0.8)
s("pop",33.56,0.4)
for t in (34.41,34.47,34.53,34.59,34.65): s("key-press",t,0.5)
s("impact-bass-1",34.15,0.32); s("pop",34.17,0.42); s("ping",34.79,0.3); s("click-soft",35.09,0.8); s("sparkle",35.12,0.22)
# outro: logo closing
s("whoosh-cinematic",35.40,0.3,3.0,0.4); s("impact-bass-1",35.80,0.4); s("pop",37.03,0.3); s("pop",37.85,0.3); s("sparkle",38.55,0.25,1.3)

tpl = open(TPL + "/index.html").read()
head = tpl[: tpl.index("<body>")]
head = head.replace("--maroon: #8c1d2c;\n        --navy: #1d2a55;\n", "")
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
comp("header", 9.80, 25.75, 2, 4)
lines.append("\n      <!-- karaoke captions -->")
comp("captions", 0, 35.55, 3, 5, "captions")
lines.append('\n      <!-- voice (denoised, EQ\'d, compressed, -15 LUFS; filler lines cut, pauses tightened) -->')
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
