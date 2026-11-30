# Builds index.html: scene sub-compositions back to back + voice/music/SFX tracks.
import re, sys
TPL = sys.argv[1]
TOTAL = 39.6
SCENES = [("hook",0.0),("skip",4.20),("andaian",6.42),("setahun",9.86),("bank",13.68),
          ("tiga",18.62),("mitos",22.40),("cta",27.84),("outro",33.50)]
DUR = {"whoosh":0.57,"whoosh-short":0.57,"pop":0.72,"ping":1.3,"click-soft":0.37,"key-press":0.43,
       "impact-bass-1":2.1,"impact-bass-2":2.55,"sparkle":1.8,"riser":10.0,"whoosh-cinematic":5.5}
SFX = []
def s(name, t, vol, dur=None, fade=None): SFX.append((name, t, vol, dur, fade))
# hook
s("whoosh",0.0,0.5); s("whoosh-short",0.25,0.3)
for t in (0.22,0.42,0.62,0.82): s("key-press",t,0.28)
s("impact-bass-1",1.18,0.4); s("sparkle",1.22,0.2)
s("impact-bass-2",1.88,0.36); s("click-soft",1.92,0.85)
s("whoosh-short",3.05,0.25); s("ping",3.40,0.3)
# cuts between scenes
for name,t in SCENES[1:-1]: s("whoosh",t-0.08,0.42)
# skip
s("pop",4.30,0.4)
for t in (4.98,5.38,5.78): s("whoosh-short",t,0.32)
s("click-soft",5.06,0.8)
# andaian
s("pop",7.37,0.5); s("whoosh-short",8.47,0.28); s("impact-bass-2",9.25,0.34); s("click-soft",9.27,0.8)
# setahun
for i in range(0,12,2): s("key-press",10.16+i*0.12,0.22)
s("whoosh-cinematic",10.12,0.14,1.8,0.5)
s("pop",11.56,0.4); s("pop",12.01,0.4); s("impact-bass-1",12.46,0.3); s("click-soft",12.48,0.8)
# bank
s("whoosh-short",13.90,0.3); s("pop",14.40,0.5); s("pop",15.38,0.4); s("ping",15.73,0.3)
s("click-soft",16.38,0.6)
for t in (16.68,16.84,17.00): s("pop",t,0.35)
s("impact-bass-1",17.30,0.34); s("sparkle",17.32,0.2)
# tiga
for t in (18.78,19.80,21.04): s("whoosh-short",t,0.32); s("pop",t+0.1,0.4)
s("ping",21.62,0.3)
# mitos
s("whoosh-short",23.25,0.3); s("impact-bass-2",24.63,0.3); s("click-soft",24.65,0.8)
s("pop",25.30,0.5); s("whoosh-short",25.60,0.3); s("ping",26.70,0.35); s("sparkle",26.72,0.2)
# cta
s("whoosh-short",27.96,0.3); s("pop",28.14,0.4)
for t in (28.48,28.58,28.69,28.79): s("key-press",t,0.6)
s("whoosh-short",28.99,0.2); s("click-soft",29.16,1.0); s("pop",29.18,0.5)
s("pop",31.04,0.55); s("impact-bass-1",32.66,0.35); s("sparkle",32.70,0.25); s("click-soft",32.68,0.9)
# outro
s("whoosh-cinematic",32.95,0.3,3.0,0.4); s("impact-bass-1",33.85,0.4); s("pop",35.34,0.3); s("pop",36.22,0.3); s("sparkle",36.5,0.25)

tpl = open(TPL + "/index.html").read()
head = tpl[: tpl.index("<body>")]
head = head.replace("--maroon: #8c1d2c;\n        --navy: #1d2a55;\n", "")
lines = []
def comp(cid, start, dur, track, z, kind="graphics"):
    lines.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html"\n'
                 f'        data-start="{start}" data-duration="{dur}" data-track-index="{track}" data-track-kind="{kind}"\n'
                 f'        data-width="1080" data-height="1920" style="z-index:{z}"></div>')
lines.append("      <!-- persistent dark background -->")
comp("bg", 0, 33.6, 0, 1)
lines.append("\n      <!-- scenes, back to back -->")
for i,(cid,st) in enumerate(SCENES):
    en = SCENES[i+1][1] if i+1 < len(SCENES) else TOTAL
    comp(cid, st, round(en-st,2), 1, 6 if cid=="outro" else 3)
lines.append("\n      <!-- brand header (scene 2 to CTA) -->")
comp("header", 4.20, 29.3, 2, 4)
lines.append("\n      <!-- karaoke captions -->")
comp("captions", 0, 33.5, 3, 5, "captions")
lines.append('\n      <!-- voice (denoised, EQ\'d, compressed, -15 LUFS; "Hmm" + long pauses cut) -->')
lines.append('      <audio id="voice" class="clip" src="assets/audio/voice.wav" data-start="0" data-duration="33.38"\n        data-track-index="10" data-volume="1"></audio>')
lines.append('      <!-- music bed (ducked under the voice) -->')
lines.append(f'      <audio id="bgm" class="clip" src="assets/audio/bgm.wav" data-start="0" data-duration="{TOTAL}"\n        data-track-index="11" data-volume="1" data-timeline-role="music"></audio>')
lines.append('      <!-- sound effects -->')
for i,(n,t,v,d,f) in enumerate(SFX):
    d = d or DUR[n]
    fa = f' data-fade-out="{f}"' if f else ""
    lines.append(f'      <audio id="sfx-{i:02d}-{n}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t:.2f}" data-duration="{d}" data-track-index="{12+i%4}" data-volume="{v}"{fa}></audio>')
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
