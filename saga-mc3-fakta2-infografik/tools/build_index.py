# Builds index.html: scene sub-compositions back to back + voice/music/SFX tracks.
import re, sys
TPL = sys.argv[1]
TOTAL = 39.4
SCENES = [("hook",0.0),("gear",4.62),("kelebihan",11.90),("contoh",15.96),("saga",21.36),("cta",30.48),("outro",34.37)]
VOICE = 36.85
BG = 35.0
HEADER = (4.62, 29.75)
DUR = {"whoosh":0.57,"whoosh-short":0.57,"pop":0.72,"ping":1.3,"click-soft":0.37,"key-press":0.43,
       "impact-bass-1":2.1,"impact-bass-2":2.55,"sparkle":1.8,"riser":10.0,"whoosh-cinematic":5.5}
SFX = []
def s(name, t, vol, dur=None, fade=None): SFX.append((name, t, vol, dur, fade))
# hook: 4AT card, CVT card, VS slam, "Apa beza"
s("whoosh",0.0,0.42); s("whoosh-short",0.14,0.28); s("pop",0.2,0.4); s("click-soft",0.5,0.6)
s("whoosh-short",1.68,0.28); s("pop",2.1,0.4)
s("impact-bass-2",2.55,0.4); s("click-soft",2.56,0.85)
s("ping",3.06,0.28); s("sparkle",3.1,0.14)
# cuts between scenes
for name,t in SCENES[1:-1]: s("whoosh",t-0.08,0.38)
# gear: tiles shift 1-2-3-4, fixed chip, CVT card, pulleys, labels, "tak ada gear tetap"
s("pop",4.70,0.36); s("click-soft",5.04,0.6)
for t in (5.92,6.18,6.46,6.72): s("key-press",t,0.55)
s("pop",6.66,0.36)
s("whoosh-short",7.17,0.26); s("pop",7.80,0.38); s("pop",7.92,0.3); s("pop",8.07,0.3)
s("pop",9.22,0.36); s("pop",9.82,0.36)
s("impact-bass-1",10.48,0.3); s("click-soft",10.49,0.8); s("whoosh-short",10.62,0.2)
# kelebihan: two benefit cards
s("pop",12.08,0.38); s("whoosh-short",12.10,0.22); s("ping",13.10,0.28); s("sparkle",13.12,0.18)
s("pop",13.80,0.38); s("whoosh-short",14.25,0.2); s("whoosh-short",14.95,0.22); s("ping",15.34,0.28)
# contoh: Axia, Myvi, D-CVT slam, Bezza, 4AT slam
s("pop",16.08,0.38); s("pop",16.72,0.38)
s("impact-bass-1",18.18,0.3); s("click-soft",18.19,0.8); s("click-soft",18.31,0.7)
s("pop",19.46,0.38); s("impact-bass-1",20.68,0.3); s("click-soft",20.69,0.8)
# saga: title, MC3, car drive-in, table rows, 4AT pills, premium, CVT
s("pop",21.48,0.36); s("click-soft",21.98,0.7); s("whoosh-short",21.66,0.3)
s("pop",23.28,0.38); s("click-soft",24.29,0.6); s("click-soft",24.91,0.6)
s("impact-bass-1",26.28,0.28); s("pop",26.30,0.36); s("pop",26.40,0.3)
s("whoosh-short",28.25,0.24); s("click-soft",28.29,0.7)
s("impact-bass-2",29.88,0.38); s("click-soft",29.89,0.85); s("sparkle",29.92,0.22)
# cta: checklist, button, typed "SEMAK", send
s("pop",30.60,0.38); s("click-soft",31.14,0.75); s("click-soft",32.26,0.75); s("click-soft",32.54,0.75)
s("impact-bass-1",32.08,0.3); s("pop",32.09,0.4); s("pop",32.38,0.34); s("ping",32.43,0.26)
s("whoosh-short",32.88,0.24)
for t in (33.37,33.43,33.49,33.55,33.61): s("key-press",t,0.5)
s("click-soft",33.72,0.8); s("ping",33.78,0.28); s("pop",34.03,0.38); s("sparkle",34.05,0.2)
# outro: logo closing
s("whoosh-cinematic",34.22,0.3,3.0,0.4); s("impact-bass-1",34.62,0.4); s("pop",35.85,0.3); s("pop",36.49,0.3); s("sparkle",37.37,0.25,1.3)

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
