# Builds index.html: scene sub-compositions back to back + voice/music/SFX tracks.
import re, sys
TPL = sys.argv[1]
TOTAL = 39.9
SCENES = [("hook",0.0),("amir",6.30),("hafiz",13.45),("jawapan",22.62),("cta",29.40),("outro",35.50)]
VOICE = 35.6
DUR = {"whoosh":0.57,"whoosh-short":0.57,"pop":0.72,"ping":1.3,"click-soft":0.37,"key-press":0.43,
       "impact-bass-1":2.1,"impact-bass-2":2.55,"sparkle":1.8,"riser":10.0,"whoosh-cinematic":5.5}
SFX = []
def s(name, t, vol, dur=None, fade=None): SFX.append((name, t, vol, dur, fade))
# hook
s("whoosh",0.0,0.5); s("whoosh-short",0.70,0.3); s("pop",0.84,0.35); s("pop",1.60,0.4)
s("ping",2.24,0.32); s("sparkle",2.26,0.18)
s("whoosh-short",3.50,0.32); s("whoosh-short",3.62,0.32)
s("impact-bass-2",4.36,0.36); s("click-soft",4.38,0.85)
s("impact-bass-1",5.04,0.4); s("sparkle",5.08,0.2); s("pop",5.60,0.35)
# cuts between scenes
for name,t in SCENES[1:-1]: s("whoosh",t-0.08,0.42)
# persona scenes: card, name, chips, car, label + pick stamp, three benefit tiles, bump
for base, T in ((6.30, dict(name=0.50, chips=[1.36,2.02], car=3.20, carName=3.78, tiles=[4.24,4.88,5.90], end=7.15)),
                (13.45, dict(name=0.86, chips=[1.82,2.42], car=3.66, carName=4.20, tiles=[5.10,6.20,7.26], end=9.17))):
    s("whoosh-short",base+0.06,0.3); s("pop",base+T["name"],0.45)
    for c in T["chips"]: s("pop",base+c,0.38)
    s("whoosh-short",base+T["car"],0.34); s("ping",base+T["carName"],0.3); s("click-soft",base+T["carName"]+0.06,0.8)
    for t in T["tiles"]: s("pop",base+t,0.42); s("click-soft",base+t+0.3,0.6)
    s("sparkle",base+T["end"]-0.55,0.18)
# jawapan
s("pop",22.78,0.4); s("whoosh-short",22.84,0.28); s("whoosh-short",22.94,0.28)
s("ping",23.64,0.32); s("pop",23.76,0.4)
s("whoosh-short",24.20,0.3); s("whoosh-short",24.92,0.26); s("whoosh-short",25.52,0.26)
s("impact-bass-2",26.22,0.32); s("click-soft",26.22,0.9); s("sparkle",26.26,0.22)
s("whoosh-short",27.58,0.3); s("pop",27.72,0.45); s("impact-bass-1",27.94,0.34); s("click-soft",28.12,0.8)
# cta
s("pop",29.50,0.4); s("whoosh-short",29.60,0.3); s("pop",29.95,0.4); s("pop",30.50,0.45)
s("ping",31.48,0.3)
for t in (31.50,31.58,31.66,31.74,32.14,32.20,32.46,32.54,32.62,32.70): s("key-press",t,0.5)
s("ping",32.44,0.3); s("click-soft",32.90,1.0)
s("impact-bass-1",33.22,0.35); s("sparkle",33.26,0.25); s("pop",33.60,0.45); s("click-soft",34.52,0.9)
# outro
s("whoosh-cinematic",35.40,0.3,3.0,0.4); s("impact-bass-1",35.75,0.4); s("pop",36.50,0.3); s("pop",36.90,0.3); s("sparkle",37.90,0.25)

tpl = open(TPL + "/index.html").read()
head = tpl[: tpl.index("<body>")]
head = head.replace("--maroon: #8c1d2c;\n        --navy: #1d2a55;\n", "")
lines = []
def comp(cid, start, dur, track, z, kind="graphics"):
    lines.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html"\n'
                 f'        data-start="{start}" data-duration="{dur}" data-track-index="{track}" data-track-kind="{kind}"\n'
                 f'        data-width="1080" data-height="1920" style="z-index:{z}"></div>')
lines.append("      <!-- persistent dark background -->")
comp("bg", 0, VOICE, 0, 1)
lines.append("\n      <!-- scenes, back to back -->")
for i,(cid,st) in enumerate(SCENES):
    en = SCENES[i+1][1] if i+1 < len(SCENES) else TOTAL
    comp(cid, st, round(en-st,2), 1, 6 if cid=="outro" else 3)
lines.append("\n      <!-- brand header (scene 2 to CTA) -->")
comp("header", 6.30, 29.15, 2, 4)
lines.append("\n      <!-- karaoke captions -->")
comp("captions", 0, 35.5, 3, 5, "captions")
lines.append('\n      <!-- voice (denoised, EQ\'d, compressed, -15 LUFS; long pauses tightened) -->')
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
