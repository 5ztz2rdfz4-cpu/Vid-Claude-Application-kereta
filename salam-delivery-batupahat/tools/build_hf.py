"""Generate the Salam Automobile delivery film as a HyperFrames project.

Writes index.html and compositions/*.html into the project folder given as argv[1].
After generation the HTML files are the source of truth (Studio edits them).
"""
import json, sys, os, html

P = sys.argv[1]
MAP = json.load(open(sys.argv[2]))
os.makedirs(f"{P}/compositions", exist_ok=True)

W, H = 1080, 1920
GOLD = "#E3B868"
# ---------------------------------------------------------------- scene slots (absolute seconds)
ORDER = [("hook", 4.4), ("intro", 6.56), ("map", 7.0), ("leg1", 14.0), ("rnr", 4.4),
         ("leg2", 12.1), ("arrival", 4.6), ("hand", 11.18), ("cta", 5.2), ("outro", 6.5)]
S, _t = {}, 0.0
for _k, _d in ORDER:
    S[_k] = (round(_t, 3), _d)
    _t += _d
TOTAL = round(_t, 3)
TRACK = (S["leg1"][0], round(S["arrival"][0] + S["arrival"][1] - S["leg1"][0], 3))  # journey tracker overlay
# transition at the END of each scene (into the next) and inside the montages
XN = {"hook": "whip", "intro": "wipe", "map": "zoom", "leg1": "wipe", "rnr": "whip",
      "leg2": "zoom", "arrival": "wipe", "hand": "whip", "cta": "iris"}

BASE_CSS = """
#root{position:absolute;inset:0;overflow:hidden;font-family:'Montserrat',sans-serif;color:#fff;}
.full{position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover;}
.wrap{position:absolute;inset:0;overflow:hidden;}
.brand{position:absolute;left:56px;top:176px;display:flex;align-items:center;gap:14px;opacity:.95;}
.brand img{height:44px;width:auto;}
.brand .bt{display:flex;flex-direction:column;line-height:1;}
.brand .bt b{font-weight:900;font-size:22px;letter-spacing:.22em;}
.brand .bt span{font-weight:600;font-size:12px;letter-spacing:.42em;color:#cfcfcf;margin-top:4px;}
.shade-b{position:absolute;left:0;right:0;bottom:0;height:900px;background:linear-gradient(180deg,rgba(8,8,10,0) 0%,rgba(8,8,10,.55) 55%,rgba(8,8,10,.8) 100%);}
.shade-t{position:absolute;left:0;right:0;top:0;height:560px;background:linear-gradient(180deg,rgba(8,8,10,.62) 0%,rgba(8,8,10,0) 100%);}
.caps{position:absolute;left:120px;right:250px;top:1000px;height:248px;}
.cap{position:absolute;left:0;right:0;bottom:0;text-align:center;font-weight:800;font-size:60px;line-height:1.12;letter-spacing:-.01em;opacity:0;text-shadow:0 4px 22px rgba(0,0,0,.6),0 2px 4px rgba(0,0,0,.5);}
.cap .w{display:inline-block;color:rgba(255,255,255,.55);margin:0 .06em;}
.gold{background:linear-gradient(180deg,#F6DDA0 0%,#E3B868 45%,#B8863C 100%);-webkit-background-clip:text;background-clip:text;color:transparent;}
.chip{display:inline-flex;align-items:center;gap:12px;padding:12px 22px;border:1.5px solid rgba(227,184,104,.7);border-radius:999px;font-weight:800;font-size:27px;letter-spacing:.18em;color:#E3B868;background:rgba(14,14,17,.55);}
.card{background:rgba(16,16,19,.78);border:1.5px solid rgba(227,184,104,.38);border-radius:28px;box-shadow:0 20px 60px rgba(0,0,0,.45);}
"""

FONT_LINK = ""  # Montserrat is bundled by HyperFrames


def scene(cid, dur, css, body, js, extra_attrs=""):
    return f"""<template>
  <style>{BASE_CSS}{css}</style>
  <div id="root" data-composition-id="{cid}" data-width="{W}" data-height="{H}" data-duration="{dur}" {extra_attrs}>
{body}
  </div>
  <script>
    (function(){{
    const tl = gsap.timeline({{ paused: true }});
    const Q = (s) => document.querySelector(s);
    const QA = (s) => Array.from(document.querySelectorAll(s));
{js}
    window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
"""


def brand():
    return """    <div class="brand" data-layout-ignore><img src="assets/img/mark_dark.png" alt=""><div class="bt"><b>SALAM</b><span>AUTOMOBILE</span></div></div>"""


def caps(prefix, groups):
    """groups: list of (start, end, [(word, t, gold?)])"""
    out = ['    <div class="caps">']
    for i, (s, e, words) in enumerate(groups):
        spans = "&nbsp;".join(
            f'<span class="w{" g" if g else ""}" data-t="{t}">{html.escape(w)}</span>' for (w, t, g) in words
        )
        out.append(f'      <div class="cap cap-{prefix}" id="{prefix}-cap{i}" data-s="{s}" data-e="{e}">{spans}</div>')
    out.append("    </div>")
    return "\n".join(out)


CAP_JS = """
    QA('.cap-%(p)s').forEach((g) => {
      const s = +g.dataset.s, e = +g.dataset.e;
      tl.fromTo(g, { opacity: 0, y: 18, filter: 'blur(6px)' }, { opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.16, ease: 'power3.out' }, Math.max(0, s - 0.06));
      g.querySelectorAll('.w').forEach((w) => {
        const t = +w.dataset.t;
        if (w.classList.contains('g')) {
          tl.set(w, { color: '#F4C873' }, t);
        } else {
          tl.set(w, { color: '#ffffff' }, t);
        }
        tl.fromTo(w, { scale: 1.12 }, { scale: 1, duration: 0.16, ease: 'power2.out', immediateRender: false }, t);
      });
      tl.to(g, { opacity: 0, duration: 0.12, ease: 'power2.in' }, e - 0.12);
      tl.set(g, { opacity: 0, visibility: 'hidden' }, e);
    });
"""


def capjs(p):
    return CAP_JS % {"p": p}


def t_out(kind, sel, tend):
    """outgoing half of a transition, ending exactly at tend (scene/clip local)"""
    if kind == "whip":
        return f"    tl.to('{sel}', {{ x: -170, scale: 1.3, filter: 'blur(22px)', duration: 0.2, ease: 'power3.in' }}, {tend - 0.2:.3f});\n"
    if kind == "zoom":
        return f"    tl.to('{sel}', {{ scale: 1.7, filter: 'blur(20px)', duration: 0.22, ease: 'power3.in' }}, {tend - 0.22:.3f});\n"
    return ""  # wipe / leak / iris: the overlay covers the cut


def t_in(kind, sel, t0=0.0):
    """incoming half of a transition, starting at t0"""
    if kind == "whip":
        return f"    tl.fromTo('{sel}', {{ x: 170, scale: 1.3, filter: 'blur(22px)' }}, {{ x: 0, scale: 1, filter: 'blur(0px)', duration: 0.34, ease: 'expo.out' }}, {t0:.3f});\n"
    if kind == "zoom":
        return f"    tl.fromTo('{sel}', {{ scale: 1.35, filter: 'blur(18px)' }}, {{ scale: 1, filter: 'blur(0px)', duration: 0.42, ease: 'expo.out' }}, {t0:.3f});\n"
    return f"    tl.fromTo('{sel}', {{ scale: 1.06 }}, {{ scale: 1, duration: 0.7, ease: 'expo.out' }}, {t0:.3f});\n"


def xin(k):
    """kind of transition that brings scene k in"""
    keys = list(S)
    i = keys.index(k)
    return XN.get(keys[i - 1], "cut") if i else "cut"


CAR_SVG = """<svg viewBox="0 0 64 32" width="%d" height="%d"><path d="M6 22c0-3 1.5-5 4.5-5.6l8.5-1.8 7-6.2c1.4-1.2 3.1-1.9 5-1.9h11.5c2 0 3.9.8 5.2 2.3l5.3 5.6 4.4.9c2.6.5 4.6 2.8 4.6 5.5V24c0 1.1-.9 2-2 2h-3.2a6 6 0 0 0-11.6 0H24.8a6 6 0 0 0-11.6 0H8c-1.1 0-2-.9-2-2z" fill="%s"/><circle cx="19" cy="26" r="4.2" fill="%s"/><circle cx="47" cy="26" r="4.2" fill="%s"/><path d="M28 10.5l-5.3 4.7h12.3V9.2h-3.7c-1.2 0-2.4.5-3.3 1.3zM38 9.2v6h11.5l-4.3-4.5c-.9-.9-2-1.5-3.3-1.5z" fill="%s" opacity=".55"/></svg>"""


def car_svg(w, h, body, wheel, glass):
    return CAR_SVG % (w, h, body, wheel, wheel, glass)


files = {}

# ====================================================================== 1. HOOK
d = S["hook"][1]
files["hook"] = scene("hook", d, """
.hk-txt{position:absolute;left:120px;right:180px;top:320px;}
.hk-l{font-weight:800;font-size:70px;line-height:1.02;letter-spacing:-.02em;text-shadow:0 6px 30px rgba(0,0,0,.45);}
.hk-big{font-weight:900;font-size:150px;line-height:.92;letter-spacing:-.03em;margin:10px 0 14px;}
.hk-q{position:absolute;left:0;right:0;top:110px;}
.hk-a{position:absolute;left:0;right:0;top:110px;opacity:0;}

.hk-route{display:flex;align-items:center;gap:16px;margin-top:28px;font-weight:800;font-size:28px;letter-spacing:.12em;}
.hk-route .ln{position:relative;width:220px;height:4px;background:rgba(255,255,255,.2);border-radius:4px;}
.hk-route .ln i{position:absolute;inset:0;background:linear-gradient(90deg,#B8863C,#F6DDA0);border-radius:4px;transform-origin:left center;}
.hk-route em{font-style:normal;color:#E3B868;}
.hk-km{margin-top:18px;font-weight:700;font-size:28px;color:#d9d9d9;letter-spacing:.06em;}
.hk-dim{position:absolute;inset:0;background:rgba(8,8,10,.38);}
""", f"""    <div class="wrap" id="hk-cam">
      <video id="hk-v" class="clip full" data-start="0" data-duration="{d}" data-track-index="0" src="assets/video/hook_hwy.mp4" muted playsinline></video>
    </div>
    <div class="hk-dim"></div>
    <div class="shade-t"></div><div class="shade-b"></div>
{brand()}
    <div class="hk-txt">
      <div class="chip" id="hk-chip">{car_svg(34, 17, GOLD, GOLD, '#0d0d0f')}DELIVERY DAY</div>
      <div class="hk-q" id="hk-q">
        <div class="hk-l" id="hk-l1">Customer di</div>
        <div class="hk-big gold" id="hk-l2">BATU<br>PAHAT,</div>
        <div class="hk-l" id="hk-l3">kereta di <span class="gold">KL?</span></div>
      </div>
      <div class="hk-a" id="hk-a">
        <div class="hk-l" id="hk-a1">Takpe.</div>
        <div class="hk-big gold" id="hk-a2">KAMI<br>HANTAR</div>
        <div class="hk-l" id="hk-a3">sampai depan rumah.</div>
        <div class="hk-route" id="hk-route">KL<span class="ln"><i id="hk-ln"></i></span><em>BATU PAHAT</em></div>
        <div class="hk-km" id="hk-km">±250 KM · 1 PERJALANAN</div>
      </div>
    </div>""", f"""
    // frame 0 already reads (thumbnail); a slow push on the footage carries the motion
    tl.fromTo('#hk-cam', {{ scale: 1.0 }}, {{ scale: 1.1, duration: {d - 0.2:.2f}, ease: 'none' }}, 0);
    tl.fromTo('#hk-l2', {{ scale: 1.06, transformOrigin: 'left center' }}, {{ scale: 1, duration: 0.5, ease: 'expo.out' }}, 0);
    // question leaves
    tl.to(['#hk-l1','#hk-l2','#hk-l3'], {{ opacity: 0, filter: 'blur(10px)', y: -20, duration: 0.18, stagger: 0.04, ease: 'power3.in' }}, 2.2);
    // answer slams
    tl.set('#hk-a', {{ opacity: 1 }}, 2.42);
    tl.fromTo('#hk-a1', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.14 }}, 2.42);
    tl.fromTo('#hk-a2', {{ opacity: 0, scale: 1.35, filter: 'blur(12px)', transformOrigin: 'left center' }}, {{ opacity: 1, scale: 1, filter: 'blur(0px)', duration: 0.3, ease: 'expo.out' }}, 2.5);
    tl.fromTo('#hk-a3', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.16 }}, 2.75);
    tl.fromTo('#hk-route', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, 2.9);
    tl.fromTo('#hk-ln', {{ scaleX: 0 }}, {{ scaleX: 1, duration: 0.5, ease: 'power2.inOut' }}, 2.92);
    tl.fromTo('#hk-km', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.18 }}, 3.0);
    // whip out
    tl.to('.hk-txt', {{ x: -170, opacity: 0, filter: 'blur(14px)', duration: 0.2, ease: 'power3.in' }}, {d - 0.2:.2f});
""" + t_out(XN['hook'], '#hk-cam', d) + f"""""")

# ====================================================================== 2. INTRO (talk)
d = S["intro"][1]
intro_caps = [
    (0.05, 1.56, [("Jom", 0.0, False), ("ikut", 0.74, False), ("saya", 0.96, False), ("hari", 1.08, False), ("ni", 1.36, False)]),
    (1.56, 3.10, [("nak", 1.56, False), ("pergi", 1.9, False), ("deliver", 2.18, True), ("kereta", 2.48, False)]),
    (3.10, 4.28, [("Proton", 3.1, True), ("Saga", 3.4, True), ("MC3", 3.72, True)]),
    (4.28, 6.50, [("dekat", 4.28, False), ("customer", 4.68, False), ("di", 5.0, False), ("Batu", 5.74, True), ("Pahat", 6.26, True)]),
]
files["intro"] = scene("intro", d, """
.sp{position:absolute;left:120px;top:300px;width:560px;padding:26px 30px 28px;opacity:0;}
.sp small{display:block;font-weight:800;font-size:23px;letter-spacing:.3em;color:#E3B868;}
.sp h3{font-weight:900;font-size:50px;line-height:1.05;margin:10px 0 12px;letter-spacing:-.01em;}
.sp .r{display:flex;align-items:center;gap:12px;font-weight:700;font-size:25px;color:#e6e6e6;}
.sp .r i{display:block;width:70px;height:3px;background:linear-gradient(90deg,#B8863C,#F6DDA0);}
""", f"""    <div class="wrap" id="in-cam">
      <video id="in-v" class="clip full" data-start="0" data-duration="{d}" data-track-index="0" src="assets/video/talk_intro.mp4" muted playsinline></video>
    </div>
    <div class="shade-t"></div><div class="shade-b"></div>
{brand()}
    <div class="sp card" id="in-sp"><small>UNIT HARI INI</small><h3>Proton Saga <span class="gold">MC3</span></h3><div class="r">KL <i></i> Batu Pahat, Johor</div></div>
{caps('in', intro_caps)}""", t_in(xin('intro'), '#in-cam') + t_out(XN['intro'], '#in-cam', d) + capjs('in') + f"""
    // punch-in on "deliver" and back out on the car name
    tl.to('#in-cam', {{ scale: 1.12, duration: 0.35, ease: 'power3.out' }}, 2.18);
    tl.to('#in-cam', {{ scale: 1.0, duration: 0.45, ease: 'power2.inOut' }}, 3.05);
    tl.fromTo('#in-sp', {{ opacity: 0, x: -60, filter: 'blur(10px)' }}, {{ opacity: 1, x: 0, filter: 'blur(0px)', duration: 0.45, ease: 'expo.out' }}, 3.1);
    tl.to('#in-sp', {{ opacity: 0, x: -40, filter: 'blur(8px)', duration: 0.22, ease: 'power3.in' }}, {d - 0.3:.2f});
""")

# ====================================================================== 3. MAP
d = S["map"][1]
pts = MAP["pts"]
land = MAP["land"]
samples = MAP["samples"]
ypf = MAP["ypFrac"]
DRAW0, DRAW1 = 1.0, 3.6
yp_t = DRAW0 + (DRAW1 - DRAW0) * ypf
kl, bp, yp, sb, ml, jb = pts["KL"], pts["BP"], pts["YP"], pts["SEREMBAN"], pts["MELAKA"], pts["JB"]
files["map"] = scene("map", d, """
#mp-bg{position:absolute;inset:0;background:radial-gradient(120% 80% at 50% 40%,#1a1a1f 0%,#0c0c0e 70%);}
.mp-head{position:absolute;left:120px;right:120px;top:300px;}
.mp-head small{display:block;font-weight:800;font-size:24px;letter-spacing:.32em;color:#E3B868;}
.mp-head h2{font-weight:900;font-size:72px;letter-spacing:-.02em;margin-top:8px;line-height:1;}
.mp-head h2 .a{display:inline-block;color:#E3B868;margin:0 .15em;}
#mp-svg{position:absolute;left:0;top:0;}
.mp-lbl{font-family:'Montserrat',sans-serif;font-weight:800;fill:#fff;}
.mp-sm{font-family:'Montserrat',sans-serif;font-weight:600;fill:#9b9ba3;font-size:25px;}
.stats{position:absolute;left:120px;right:250px;top:1050px;display:flex;gap:16px;}
.st{flex:1;padding:20px 18px 22px;opacity:0;}
.st b{display:block;font-weight:900;font-size:50px;line-height:1;letter-spacing:-.02em;}
.st b span{font-size:24px;color:#fff;margin-left:6px;letter-spacing:.04em;}
.st em{display:block;font-style:normal;font-weight:600;font-size:24px;color:#a9a9b0;margin-top:10px;}
""", f"""    <div id="mp-bg"></div>
{brand()}
    <div class="mp-head"><small id="mp-k">PERJALANAN HARI INI</small><h2 id="mp-t"><span class="mw">KL</span><span class="mw a">&#10140;</span><span class="mw gold">BATU PAHAT</span></h2></div>
    <svg id="mp-svg" width="1080" height="1920" viewBox="0 0 1080 1920">
      <defs>
        <linearGradient id="mp-gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#F6DDA0"/><stop offset=".5" stop-color="#E3B868"/><stop offset="1" stop-color="#B8863C"/></linearGradient>
        <pattern id="mp-dots" width="18" height="18" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1.4" fill="#ffffff" opacity=".07"/></pattern>
        <radialGradient id="mp-fade" cx=".5" cy=".5" r=".6"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></radialGradient>
        <mask id="mp-m"><rect x="0" y="420" width="1080" height="620" fill="url(#mp-fade)"/></mask>
        <filter id="mp-glow" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>
        <clipPath id="mp-clip"><rect x="0" y="430" width="1080" height="610" rx="0"/></clipPath>
      </defs>
      <g id="mp-world" clip-path="url(#mp-clip)">
        <rect x="0" y="420" width="1080" height="620" fill="url(#mp-dots)" mask="url(#mp-m)"/>
        <g id="mp-land">
          <path d="{land['ID']}" fill="#131316" stroke="#26262c" stroke-width="1.5"/>
          <path d="{land['SG']}" fill="#1d1d22" stroke="#3a3a42" stroke-width="1.5"/>
          <path d="{land['MY']}" fill="#202026" stroke="#5b4c33" stroke-width="2"/>
        </g>
        <path d="{MAP['route']}" fill="none" stroke="#ffffff" stroke-opacity=".14" stroke-width="6" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="2 12"/>
        <path id="mp-route" d="{MAP['route']}" pathLength="100" fill="none" stroke="url(#mp-gold)" stroke-width="7" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="100 120" stroke-dashoffset="110" filter="url(#mp-glow)"/>
        <g id="mp-ctx" class="mp-ctx">
          <g id="mp-sb"><circle cx="{sb[0]}" cy="{sb[1]}" r="6" fill="#8d8d96"/><text class="mp-sm" x="{sb[0]-16}" y="{sb[1]+8}" text-anchor="end">Seremban</text></g>
          <g id="mp-ml"><circle cx="{ml[0]}" cy="{ml[1]}" r="6" fill="#8d8d96"/><text class="mp-sm" x="{ml[0]-16}" y="{ml[1]+8}" text-anchor="end">Melaka</text></g>
          <g id="mp-jb"><circle cx="{jb[0]}" cy="{jb[1]}" r="6" fill="#6f6f78"/><text class="mp-sm" x="{jb[0]-14}" y="{jb[1]+30}" text-anchor="end">Johor Bahru</text></g>
          <g id="mp-yp"><circle cx="{yp[0]}" cy="{yp[1]}" r="7" fill="#E3B868"/><text class="mp-sm" x="{yp[0]+16}" y="{yp[1]-6}" text-anchor="start" style="fill:#E3B868;font-weight:700">R&amp;R Yong Peng</text></g>
        </g>
        <g id="mp-kl">
          <circle id="mp-kl-ring" cx="{kl[0]}" cy="{kl[1]}" r="12" fill="none" stroke="#E3B868" stroke-width="3"/>
          <circle cx="{kl[0]}" cy="{kl[1]}" r="11" fill="#E3B868" stroke="#0c0c0e" stroke-width="4"/>
          <text class="mp-lbl" x="{kl[0]+24}" y="{kl[1]-14}" text-anchor="start" font-size="34">KUALA LUMPUR</text>
          <text class="mp-sm" x="{kl[0]+24}" y="{kl[1]+16}" text-anchor="start">Mula</text>
        </g>
        <g id="mp-bp">
          <circle id="mp-bp-ring" cx="{bp[0]}" cy="{bp[1]}" r="14" fill="none" stroke="#E3B868" stroke-width="3"/>
          <path d="M{bp[0]} {bp[1]} l-20 -34 a23 23 0 1 1 40 0 z" fill="url(#mp-gold)" stroke="#0c0c0e" stroke-width="3"/>
          <circle cx="{bp[0]}" cy="{bp[1]-44}" r="8" fill="#0c0c0e"/>
          <text class="mp-lbl" x="{bp[0]-34}" y="{bp[1]+44}" text-anchor="end" font-size="38">BATU PAHAT</text>
          <text class="mp-sm" x="{bp[0]-34}" y="{bp[1]+74}" text-anchor="end">Johor · Destinasi</text>
        </g>
        <g id="mp-car" transform="translate({kl[0]},{kl[1]})">
          <circle r="26" fill="#0c0c0e" stroke="url(#mp-gold)" stroke-width="3"/>
          <g transform="translate(-18,-10)">{car_svg(36, 18, GOLD, GOLD, '#0c0c0e')}</g>
        </g>
      </g>
    </svg>
    <div class="stats">
      <div class="st card" id="mp-s1"><b class="gold"><span id="mp-km" style="font-size:50px;margin:0;color:inherit">±0</span><span>KM</span></b><em>Jarak</em></div>
      <div class="st card" id="mp-s2"><b class="gold">±3<span>JAM</span></b><em>Memandu</em></div>
      <div class="st card" id="mp-s3"><b class="gold">E2<span>PLUS</span></b><em>Lebuhraya</em></div>
    </div>""", f"""
    const S = {json.dumps(samples)};
    tl.fromTo('#mp-bg', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.25 }}, 0);
    tl.fromTo('#mp-k', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.3, ease: 'power2.out' }}, 0.1);
    tl.fromTo('.mp-head .mw', {{ opacity: 0, filter: 'blur(8px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.14, stagger: 0.09 }}, 0.25);
    tl.fromTo('#mp-world', {{ opacity: 0, scale: 1.06, transformOrigin: '50% 40%' }}, {{ opacity: 1, scale: 1, duration: 0.8, ease: 'power3.out' }}, 0.2);
    tl.fromTo('#mp-kl', {{ opacity: 0, y: -24 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: 'back.out(2)' }}, 0.7);
    tl.fromTo('#mp-kl-ring', {{ attr: {{ r: 12 }}, opacity: 1 }}, {{ attr: {{ r: 46 }}, opacity: 0, duration: 0.8, ease: 'power2.out' }}, 0.8);
    tl.fromTo(['#mp-sb','#mp-ml','#mp-jb'], {{ opacity: 0 }}, {{ opacity: 1, duration: 0.3, stagger: 0.12 }}, 0.6);
    tl.fromTo('#mp-yp', {{ opacity: 0, scale: 0.6, transformOrigin: '{yp[0]}px {yp[1]}px' }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: 'back.out(2)' }}, {yp_t:.2f});
    tl.fromTo('#mp-route', {{ strokeDashoffset: 110 }}, {{ strokeDashoffset: 0, duration: {DRAW1 - DRAW0}, ease: 'power1.inOut' }}, {DRAW0});
    const prog = {{ p: 0 }};
    const km = Q('#mp-km'), car = Q('#mp-car');
    tl.fromTo(prog, {{ p: 0 }}, {{ p: 1, duration: {DRAW1 - DRAW0}, ease: 'power1.inOut', onUpdate: () => {{
      const f = prog.p * (S.length - 1), i = Math.min(S.length - 2, Math.floor(f)), r = f - i;
      const x = S[i][0] + (S[i + 1][0] - S[i][0]) * r, y = S[i][1] + (S[i + 1][1] - S[i][1]) * r;
      car.setAttribute('transform', 'translate(' + x.toFixed(1) + ',' + y.toFixed(1) + ')');
      km.textContent = '±' + Math.round(prog.p * 250);
    }} }}, {DRAW0});
    tl.to('#mp-world', {{ scale: 1.05, transformOrigin: '{(kl[0]+bp[0])/2:.0f}px {(kl[1]+bp[1])/2:.0f}px', duration: {DRAW1 - DRAW0}, ease: 'power2.inOut' }}, {DRAW0});
    tl.fromTo('#mp-bp', {{ opacity: 0, y: -40 }}, {{ opacity: 1, y: 0, duration: 0.45, ease: 'back.out(2.2)' }}, {DRAW1});
    tl.fromTo('#mp-bp-ring', {{ attr: {{ r: 14 }}, opacity: 1 }}, {{ attr: {{ r: 60 }}, opacity: 0, duration: 0.9, ease: 'power2.out' }}, {DRAW1 + 0.1});
    tl.fromTo('#mp-car', {{ opacity: 1 }}, {{ opacity: 0, duration: 0.2 }}, {DRAW1 + 0.05});
    tl.fromTo(['#mp-s1','#mp-s2','#mp-s3'], {{ opacity: 0, y: 40, filter: 'blur(8px)' }}, {{ opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.45, stagger: 0.15, ease: 'expo.out' }}, 1.2);
    // exit: dive into the map
    tl.to(['.mp-head','.stats','.brand'], {{ opacity: 0, filter: 'blur(10px)', duration: 0.25, ease: 'power2.in' }}, {d - 0.32:.2f});
    tl.to('#mp-world', {{ scale: 6, filter: 'blur(10px)', opacity: 0.4, duration: 0.42, ease: 'power3.in' }}, {d - 0.42:.2f});
""")

# ====================================================================== 4/6. LEGS (b-roll montages)
def leg(cid, clips, d):
    """clips: [(file, dur, kind-into-next)]"""
    vids, js, t = [], "", 0.0
    for i, (name, dur, kind) in enumerate(clips):
        vids.append(f'      <div class="wrap" id="{cid}-w{i}"><video id="{cid}-v{i}" class="clip full" data-start="{t:.3f}" data-duration="{dur:.3f}" data-track-index="0" src="assets/video/{name}.mp4" muted playsinline></video></div>')
        js += t_in(xin(cid) if i == 0 else clips[i - 1][2], f"#{cid}-w{i}", t)
        js += t_out(kind if i < len(clips) - 1 else XN[cid], f"#{cid}-w{i}", t + dur)
        t += dur
    assert abs(t - d) < 0.02, (cid, t, d)
    return "\n".join(vids), js


# the prettiest shots only: open highway, the overtake, the big sky; toll exit, flyover, palm road
leg1_clips = [("l1a", 4.9, "whip"), ("l1b", 3.2, "leak"), ("l1e", 5.9, None)]
LEG_CUTS = {"leg1": leg1_clips}
v, j = leg("leg1", leg1_clips, S["leg1"][1])
files["leg1"] = scene("leg1", S["leg1"][1], "", f"{v}\n    <div class=\"shade-t\"></div>\n{brand()}", j)

leg2_clips = [("l2a", 4.5, "zoom"), ("l2b", 4.0, "leak"), ("l2c", 3.6, None)]
LEG_CUTS["leg2"] = leg2_clips
v, j = leg("leg2", leg2_clips, S["leg2"][1])
files["leg2"] = scene("leg2", S["leg2"][1], "", f"{v}\n    <div class=\"shade-t\"></div>\n{brand()}", j)

# ====================================================================== 5. R&R
d = S["rnr"][1]
rnr_caps = [
    (0.16, 1.66, [("Dan", 0.16, False), ("sekarang", 0.32, False), ("kita", 0.6, False), ("singgah", 0.8, True), ("sekejap", 1.22, False)]),
    (1.66, 4.30, [("dekat", 1.66, False), ("R&R", 2.4, True), ("Yong", 3.26, True), ("Peng,", 3.55, True), ("Johor", 3.84, False)]),
]
files["rnr"] = scene("rnr", d, "", f"""    <div class="wrap" id="rr-cam">
      <video id="rr-v" class="clip full" data-start="0" data-duration="{d}" data-track-index="0" src="assets/video/talk_rnr.mp4" muted playsinline></video>
    </div>
    <div class="shade-t"></div><div class="shade-b"></div>
{brand()}
{caps('rr', rnr_caps)}""", t_in(xin('rnr'), '#rr-cam') + t_out(XN['rnr'], '#rr-cam', d) + capjs('rr') + """
    tl.to('#rr-cam', { scale: 1.1, duration: 0.35, ease: 'power3.out' }, 2.4);
""")

# ====================================================================== 7. ARRIVAL
d = S["arrival"][1]
files["arrival"] = scene("arrival", d, """
#ar-dim{position:absolute;inset:0;background:radial-gradient(70% 45% at 50% 46%,rgba(8,8,10,.72) 0%,rgba(8,8,10,.35) 100%);opacity:0;}
.ar{position:absolute;left:120px;right:200px;top:560px;text-align:center;}
.ar .ok{width:150px;height:150px;margin:0 auto 26px;border-radius:50%;background:linear-gradient(160deg,#F6DDA0,#E3B868 50%,#B8863C);display:flex;align-items:center;justify-content:center;box-shadow:0 0 0 14px rgba(227,184,104,.18),0 20px 60px rgba(0,0,0,.5);}
.ar h2{font-weight:900;font-size:124px;letter-spacing:-.03em;line-height:1;text-shadow:0 8px 40px rgba(0,0,0,.5);}
.ar p{font-weight:800;font-size:46px;margin-top:14px;}
.ar small{display:block;font-weight:600;font-size:28px;color:#dedede;margin-top:14px;letter-spacing:.04em;}
""", f"""    <div class="wrap" id="ar-cam">
      <video id="ar-v" class="clip full" data-start="0" data-duration="{d}" data-track-index="0" src="assets/video/l2e.mp4" muted playsinline></video>
    </div>
    <div id="ar-dim"></div>
    <div class="shade-t"></div>
{brand()}
    <div class="ar">
      <div class="ok" id="ar-ok"><svg width="84" height="84" viewBox="0 0 24 24"><path id="ar-tick" d="M5 12.5l4.2 4.2L19 7" fill="none" stroke="#0c0c0e" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/></svg></div>
      <h2 id="ar-h">SAMPAI!</h2>
      <p id="ar-p" class="gold">Batu Pahat, Johor</p>
      <small id="ar-s">±250 KM · kereta selamat tiba</small>
    </div>""", f"""
""" + t_in(xin('arrival'), '#ar-cam') + f"""    tl.fromTo('#ar-dim', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4, ease: 'power2.inOut' }}, 0.75);
    tl.fromTo('#ar-ok', {{ scale: 0, rotation: -40 }}, {{ scale: 1, rotation: 0, duration: 0.55, ease: 'back.out(1.8)' }}, 0.95);
    tl.fromTo('#ar-tick', {{ strokeDashoffset: 110 }}, {{ strokeDashoffset: 0, duration: 0.35, ease: 'power2.out' }}, 1.25);
    tl.fromTo('#ar-h', {{ opacity: 0, scale: 1.4, filter: 'blur(12px)' }}, {{ opacity: 1, scale: 1, filter: 'blur(0px)', duration: 0.32, ease: 'expo.out' }}, 1.05);
    tl.fromTo('#ar-p', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.2 }}, 1.35);
    tl.fromTo('#ar-s', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.2 }}, 1.6);
    tl.to('.ar', {{ y: -70, opacity: 0, filter: 'blur(12px)', duration: 0.2, ease: 'power3.in' }}, {d - 0.2:.2f});
""")

# ====================================================================== 8. HANDOVER
d = S["hand"][1]
h1, h2, h3 = 3.5, 5.0, 2.68
h_caps = [
    (0.05, 1.3, [("Tekan", 0.0, False), ("sini,", 0.34, False), ("dia", 0.5, False), ("keluar", 0.58, True), ("sini", 0.78, False)]),
    (h1 + 0.34, h1 + 1.46, [("Lepas", h1 + 0.34, False), ("tu", h1 + 0.82, False), ("yang", h1 + 1.0, False), ("ni", h1 + 1.22, False)]),
    (h1 + 1.46, h1 + 3.3, [("adjust", h1 + 1.46, False), ("ketinggian", h1 + 1.66, False), ("lampu", h1 + 2.26, True), ("depan", h1 + 2.48, True)]),
    (h1 + 3.48, h1 + 4.95, [("Kosong", h1 + 3.48, True), ("paling", h1 + 3.96, False), ("tinggi", h1 + 4.1, False)]),
]
files["hand"] = scene("hand", d, """
.ho-chip{position:absolute;left:120px;right:180px;top:310px;text-align:center;}
.tip{position:absolute;left:120px;right:180px;top:300px;padding:24px 28px;display:flex;align-items:center;gap:22px;opacity:0;}
.tip .ic{flex:none;width:86px;height:86px;border-radius:22px;background:rgba(227,184,104,.14);border:1.5px solid rgba(227,184,104,.5);display:flex;align-items:center;justify-content:center;}
.tip small{display:block;font-weight:800;font-size:23px;letter-spacing:.28em;color:#E3B868;}
.tip b{display:block;font-weight:900;font-size:40px;margin:6px 0 4px;}
.tip span{display:block;font-weight:600;font-size:26px;color:#cfcfd4;}
.fin{position:absolute;left:120px;right:250px;top:1020px;text-align:center;font-weight:900;font-size:62px;line-height:1.08;letter-spacing:-.02em;text-shadow:0 6px 30px rgba(0,0,0,.6);}
.fin .w2{display:inline-block;opacity:0;margin:0 .1em;}
.fin .gold{text-shadow:none;filter:drop-shadow(0 4px 14px rgba(0,0,0,.55));}
""", f"""    <div class="wrap" id="ho-w0"><video id="ho-v0" class="clip full" data-start="0" data-duration="{h1}" data-track-index="0" src="assets/video/h1.mp4" muted playsinline></video></div>
    <div class="wrap" id="ho-w1"><video id="ho-v1" class="clip full" data-start="{h1}" data-duration="{h2}" data-track-index="0" src="assets/video/h2.mp4" muted playsinline></video></div>
    <div class="wrap" id="ho-w2"><video id="ho-v2" class="clip full" data-start="{h1 + h2}" data-duration="{h3}" data-track-index="0" src="assets/video/h3.mp4" muted playsinline></video></div>
    <div class="shade-t"></div><div class="shade-b"></div>
{brand()}
    <div class="ho-chip"><div class="chip" id="ho-chip"><svg width="30" height="30" viewBox="0 0 24 24"><circle cx="8" cy="12" r="4.2" fill="none" stroke="#E3B868" stroke-width="2.2"/><path d="M12 12h9M18 12v3M21 12v2" stroke="#E3B868" stroke-width="2.2" stroke-linecap="round" fill="none"/></svg>SERAH KERETA &amp; WALKTHROUGH</div></div>
    <div class="tip card" id="ho-tip"><div class="ic"><svg width="52" height="52" viewBox="0 0 24 24"><path d="M10 6c-4 0-6 2.7-6 6s2 6 6 6h1V6z" fill="#E3B868"/><path d="M14 8h7M14 12h7M14 16h7" stroke="#E3B868" stroke-width="2" stroke-linecap="round"/></svg></div><div><small>TIP CUSTOMER</small><b>Headlamp levelling</b><span>Tetapan <b style="display:inline;font-size:26px;color:#E3B868">0</b> = lampu paling tinggi</span></div></div>
{caps('ho', h_caps)}
    <div class="fin" id="ho-fin"><span class="w2">Customer</span><span class="w2">faham</span><span class="w2 gold">&#10003;</span><br><span class="w2">baru</span><span class="w2">kami</span><span class="w2 gold">balik.</span></div>""",
    f"""
""" + t_in(xin('hand'), '#ho-w0') + t_out('whip', '#ho-w0', h1) + t_in('whip', '#ho-w1', h1) + t_out('zoom', '#ho-w1', h1 + h2) + t_in('zoom', '#ho-w2', h1 + h2) + t_out(XN['hand'], '#ho-w2', d) + f"""    tl.fromTo('#ho-chip', {{ opacity: 0, y: -30, filter: 'blur(8px)' }}, {{ opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.4, ease: 'expo.out' }}, 0.3);
    tl.to('#ho-chip', {{ opacity: 0, filter: 'blur(8px)', duration: 0.2, ease: 'power2.in' }}, {h1 - 0.25});
    tl.fromTo('#ho-tip', {{ opacity: 0, x: 60, filter: 'blur(10px)' }}, {{ opacity: 1, x: 0, filter: 'blur(0px)', duration: 0.45, ease: 'expo.out' }}, {h1 + 2.3});
    tl.to('#ho-tip', {{ opacity: 0, x: -40, filter: 'blur(8px)', duration: 0.2, ease: 'power3.in' }}, {h1 + h2 - 0.2});
    tl.fromTo('#ho-fin .w2', {{ opacity: 0, filter: 'blur(8px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.14, stagger: 0.08 }}, {h1 + h2 + 0.1});
    tl.to('#ho-fin', {{ x: -170, opacity: 0, filter: 'blur(12px)', duration: 0.2, ease: 'power3.in' }}, {d - 0.2:.2f});
""" + capjs('ho'))

# ====================================================================== 9. CTA
d = S["cta"][1]
TAP = 4.15
files["cta"] = scene("cta", d, """
#ct-bg{position:absolute;inset:0;background:radial-gradient(110% 70% at 50% 35%,#1b1b20 0%,#0b0b0d 75%);}
.ph{position:absolute;left:120px;right:160px;top:320px;height:560px;border-radius:30px;overflow:hidden;border:1.5px solid rgba(227,184,104,.4);box-shadow:0 30px 80px rgba(0,0,0,.6);}
.ph img{position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;}
.ph .g{position:absolute;inset:0;background:linear-gradient(180deg,rgba(10,10,12,0) 35%,rgba(10,10,12,.88) 100%);}
.ph .t{position:absolute;left:36px;right:36px;bottom:32px;}
.ph small{display:block;font-weight:800;font-size:26px;letter-spacing:.3em;color:#E3B868;}
.ph h2{font-weight:900;font-size:54px;line-height:1.04;letter-spacing:-.02em;margin-top:10px;}
.btn{position:absolute;left:120px;right:260px;top:940px;height:118px;border-radius:999px;background:linear-gradient(180deg,#F3D79B 0%,#E3B868 45%,#B8863C 100%);display:flex;align-items:center;justify-content:center;gap:16px;color:#141414;font-weight:900;font-size:36px;letter-spacing:.05em;box-shadow:0 0 0 0 rgba(227,184,104,.5),0 20px 50px rgba(227,184,104,.28);}
.chev{position:absolute;left:120px;right:260px;top:1080px;display:flex;flex-direction:column;align-items:center;gap:0;}
.chev svg{display:block;margin-top:-14px;}
#ct-tap{position:absolute;left:420px;top:959px;width:80px;height:80px;border-radius:50%;background:rgba(255,255,255,.55);opacity:0;}
#ct-iris{position:absolute;left:460px;top:999px;width:60px;height:60px;margin:-30px 0 0 -30px;border-radius:50%;background:#F4EEE3;transform:scale(0);}
""", f"""    <div id="ct-bg"></div>
{brand()}
    <div class="ph" id="ct-ph"><img id="ct-img" src="assets/img/cta_still.jpg" alt=""><div class="g"></div><div class="t"><small id="ct-k">KERETA IDAMAN?</small><h2 id="ct-h">Nak kami hantar<br><span class="gold">sampai depan rumah?</span></h2></div></div>
    <div class="btn" id="ct-btn"><svg width="40" height="40" viewBox="0 0 24 24"><path d="M6 3h8l4 4v14H6z" fill="none" stroke="#141414" stroke-width="2.2" stroke-linejoin="round"/><path d="M9 12h6M9 16h6" stroke="#141414" stroke-width="2.2" stroke-linecap="round"/></svg>ISI FORM DI BAWAH</div>
    <div class="chev" id="ct-chev"><svg class="cv" width="56" height="34" viewBox="0 0 56 34"><path d="M8 8l20 18 20-18" fill="none" stroke="#E3B868" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg><svg class="cv" width="56" height="34" viewBox="0 0 56 34"><path d="M8 8l20 18 20-18" fill="none" stroke="#E3B868" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg><svg class="cv" width="56" height="34" viewBox="0 0 56 34"><path d="M8 8l20 18 20-18" fill="none" stroke="#E3B868" stroke-width="5" stroke-linecap="round" stroke-linejoin="round"/></svg></div>
    <div id="ct-tap"></div>
    <div id="ct-iris"></div>""", f"""
    tl.fromTo('#ct-bg', {{ opacity: 0 }}, {{ opacity: 1, duration: 0.2 }}, 0);
    tl.fromTo('#ct-ph', {{ opacity: 0, y: 80, scale: 0.94, filter: 'blur(10px)' }}, {{ opacity: 1, y: 0, scale: 1, filter: 'blur(0px)', duration: 0.6, ease: 'expo.out' }}, 0.05);
    tl.fromTo('#ct-img', {{ scale: 1.12 }}, {{ scale: 1.0, duration: {TAP:.2f}, ease: 'power1.out' }}, 0.05);
    tl.fromTo('#ct-k', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.3, ease: 'power2.out' }}, 0.45);
    tl.fromTo('#ct-h', {{ opacity: 0, filter: 'blur(8px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.2 }}, 0.6);
    tl.fromTo('#ct-btn', {{ opacity: 0, scale: 0.6 }}, {{ opacity: 1, scale: 1, duration: 0.55, ease: 'back.out(1.7)' }}, 1.1);
    // glow pulse, three times, finite
    [1.8, 2.6, 3.4].forEach((t) => tl.fromTo('#ct-btn', {{ boxShadow: '0 0 0 0 rgba(227,184,104,.55),0 20px 50px rgba(227,184,104,.28)' }}, {{ boxShadow: '0 0 0 28px rgba(227,184,104,0),0 20px 50px rgba(227,184,104,.28)', duration: 0.75, ease: 'power2.out' }}, t));
    QA('#ct-chev .cv').forEach((c, i) => {{
      [1.5, 2.3, 3.1].forEach((t) => tl.fromTo(c, {{ opacity: 0.15, y: -6 }}, {{ opacity: 1, y: 4, duration: 0.25, yoyo: true, repeat: 1, ease: 'power1.inOut' }}, t + i * 0.12));
    }});
    // tap and iris into the brand world
    tl.fromTo('#ct-tap', {{ opacity: 0, scale: 0.4 }}, {{ opacity: 0.9, scale: 1, duration: 0.12, ease: 'power2.out' }}, {TAP - 0.1:.2f});
    tl.to('#ct-tap', {{ opacity: 0, scale: 2.2, duration: 0.35, ease: 'power2.out' }}, {TAP + 0.05:.2f});
    tl.to('#ct-btn', {{ scale: 0.94, duration: 0.08, ease: 'power2.in' }}, {TAP - 0.05:.2f});
    tl.to('#ct-btn', {{ scale: 1, duration: 0.18, ease: 'power2.out' }}, {TAP + 0.05:.2f});
    tl.fromTo('#ct-iris', {{ scale: 0 }}, {{ scale: 75, duration: 0.65, ease: 'power3.in' }}, {TAP + 0.2:.2f});
""")

# ====================================================================== 10. OUTRO (logo)
d = S["outro"][1]
sc = 860 / 1010
LX, LY = 110, 470
def lp(x, y, w, h):
    return f"left:{LX + x*sc:.1f}px;top:{LY + y*sc:.1f}px;width:{w*sc:.1f}px;height:{h*sc:.1f}px;"
files["outro"] = scene("outro", d, f"""
#ou-bg{{position:absolute;inset:0;background:radial-gradient(90% 60% at 50% 42%,#FBF7EF 0%,#F2EADC 60%,#E9DFCC 100%);}}
#ou-curves{{position:absolute;left:0;top:0;}}
.lg{{position:absolute;}}
.lg img{{display:block;width:100%;height:100%;}}
#ou-mark{{{lp(82, 0, 905, 391)}}}
#ou-salam{{{lp(0, 417, 1010, 113)}}}
#ou-auto{{{lp(2, 567, 1008, 42)}}}
#ou-tag{{{lp(37, 653, 936, 20)}}}
#ou-shine{{position:absolute;{lp(0, 0, 1010, 673)}-webkit-mask-image:url(assets/img/logo_full_light.png);mask-image:url(assets/img/logo_full_light.png);-webkit-mask-size:100% 100%;mask-size:100% 100%;overflow:hidden;}}
#ou-band{{position:absolute;top:-20%;left:0;width:160px;height:140%;background:linear-gradient(90deg,rgba(255,255,255,0),rgba(255,255,255,.95),rgba(255,255,255,0));transform:skewX(-18deg);}}
.ou-t{{position:absolute;left:0;right:0;top:1100px;text-align:center;color:#1d1d22;}}
.ou-t .a{{font-weight:700;font-size:34px;letter-spacing:.01em;}}
.ou-t .b{{font-weight:900;font-size:56px;margin-top:8px;letter-spacing:-.01em;}}
.ou-t .b span{{display:inline-block;margin:0 .12em;}}
.ou-t .b .z{{color:#A06F28;}}
""", f"""    <div id="ou-bg"></div>
    <svg id="ou-curves" width="1080" height="1920" viewBox="0 0 1080 1920"><path id="ou-c1" d="M-40 1520 C 260 1430, 640 1640, 1120 1480" fill="none" stroke="#D9C49F" stroke-width="2" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/><path id="ou-c2" d="M-40 1580 C 320 1500, 700 1700, 1120 1550" fill="none" stroke="#E5D6BA" stroke-width="2" pathLength="100" stroke-dasharray="100 120" stroke-dashoffset="110"/></svg>
    <div class="lg" id="ou-mark"><img src="assets/img/mark_light.png" alt=""></div>
    <div class="lg" id="ou-salam"><img src="assets/img/salam_light.png" alt=""></div>
    <div class="lg" id="ou-auto"><img src="assets/img/automobile_light.png" alt=""></div>
    <div class="lg" id="ou-tag"><img src="assets/img/tagline_light.png" alt=""></div>
    <div id="ou-shine"><div id="ou-band"></div></div>
    <div class="ou-t"><div class="a" id="ou-a">Kami guide anda dari</div><div class="b"><span class="z" id="ou-A">A</span><span id="ou-h">hingga</span><span class="z" id="ou-Z">Z</span></div></div>""", f"""
    tl.fromTo('#ou-mark', {{ clipPath: 'inset(0% 100% 0% 0%)', x: -30 }}, {{ clipPath: 'inset(0% 0% 0% 0%)', x: 0, duration: 0.75, ease: 'power3.inOut' }}, 0.15);
    tl.fromTo('#ou-salam', {{ clipPath: 'inset(100% 0% 0% 0%)', y: 30 }}, {{ clipPath: 'inset(0% 0% 0% 0%)', y: 0, duration: 0.5, ease: 'expo.out' }}, 0.55);
    tl.fromTo('#ou-auto', {{ opacity: 0, scaleX: 0.86 }}, {{ opacity: 1, scaleX: 1, duration: 0.5, ease: 'expo.out' }}, 0.85);
    tl.fromTo('#ou-tag', {{ opacity: 0, filter: 'blur(4px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.35 }}, 1.1);
    tl.fromTo(['#ou-c1','#ou-c2'], {{ strokeDashoffset: 110 }}, {{ strokeDashoffset: 0, duration: 1.4, stagger: 0.15, ease: 'power2.inOut' }}, 0.3);
    tl.fromTo('#ou-a', {{ opacity: 0, filter: 'blur(6px)' }}, {{ opacity: 1, filter: 'blur(0px)', duration: 0.2 }}, 1.2);
    tl.fromTo('#ou-A', {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: 'expo.out' }}, 1.55);
    tl.fromTo('#ou-h', {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: 'expo.out' }}, 1.8);
    tl.fromTo('#ou-Z', {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: 'expo.out' }}, 2.05);
    tl.fromTo('#ou-band', {{ x: -220 }}, {{ x: {1010*sc + 120:.0f}, duration: 0.8, ease: 'power2.inOut' }}, 1.75);
    tl.fromTo('#ou-band', {{ x: -220 }}, {{ x: {1010*sc + 120:.0f}, duration: 0.8, ease: 'power2.inOut', immediateRender: false }}, 4.2);
""")

# ====================================================================== TRACKER overlay
td = TRACK[1]
L1 = S["leg1"][0] - TRACK[0]  # 0
RR = S["rnr"][0] - TRACK[0]
L2 = S["leg2"][0] - TRACK[0]
AR = S["arrival"][0] - TRACK[0]
files["tracker"] = scene("tracker", td, """
.tk{position:absolute;left:120px;right:180px;top:300px;height:166px;padding:22px 30px 0;opacity:0;}
.tk .r1{display:flex;justify-content:space-between;align-items:center;font-weight:900;font-size:22px;letter-spacing:.08em;}
.tk .st{position:relative;flex:1;height:30px;margin:0 20px;}
.tk .st span{position:absolute;left:0;right:0;top:0;text-align:center;font-weight:700;font-size:23px;letter-spacing:.04em;color:#E3B868;opacity:0;white-space:nowrap;}
.tk .bar{position:relative;height:8px;margin:30px 0 0;border-radius:8px;background:rgba(255,255,255,.14);}
.tk .fill{position:absolute;left:0;top:0;bottom:0;width:100%;border-radius:8px;background:linear-gradient(90deg,#B8863C,#E3B868,#F6DDA0);transform-origin:left center;transform:scaleX(0);}
.tk .car{position:absolute;top:-23px;left:0;width:54px;height:54px;margin-left:-27px;border-radius:50%;background:#0d0d10;border:2.5px solid #E3B868;display:flex;align-items:center;justify-content:center;}
.tk .r3{display:flex;justify-content:space-between;margin-top:18px;font-weight:600;font-size:24px;color:#a9a9b0;}
.tk .r3 b{color:#fff;font-weight:800;}
.tk .dot{position:absolute;top:-5px;width:18px;height:18px;margin-left:-9px;border-radius:50%;background:#0d0d10;border:2.5px solid rgba(255,255,255,.5);}
""", f"""    <div class="tk card" id="tk">
      <div class="r1"><span>KL</span><span class="st"><span id="tk-s0">Lebuhraya PLUS · ke selatan</span><span id="tk-s1">Rehat · R&amp;R Yong Peng</span><span id="tk-s2">Keluar tol · ke Batu Pahat</span><span id="tk-s3">Destinasi tiba &#10003;</span></span><span>BATU PAHAT</span></div>
      <div class="bar"><div class="fill" id="tk-fill"></div><div class="dot" style="left:{MAP['ypFrac']*100:.1f}%"></div><div class="car" id="tk-car">{car_svg(34, 17, GOLD, GOLD, '#0d0d10')}</div></div>
      <div class="r3"><span>Jarak dilalui</span><span><b id="tk-km">0</b> / ±250 KM</span></div>
    </div>""", f"""
    const p = {{ v: 0.02 }};
    const fill = Q('#tk-fill'), car = Q('#tk-car'), km = Q('#tk-km');
    const draw = () => {{ fill.style.transform = 'scaleX(' + p.v.toFixed(4) + ')'; car.style.left = (p.v * 100).toFixed(3) + '%'; km.textContent = Math.round(p.v * 250); }};
    tl.fromTo('#tk', {{ opacity: 0, y: -40, filter: 'blur(10px)' }}, {{ opacity: 1, y: 0, filter: 'blur(0px)', duration: 0.5, ease: 'expo.out' }}, {L1 + 0.35});
    tl.fromTo(p, {{ v: 0.02 }}, {{ v: {MAP['ypFrac']}, duration: {RR - L1 - 0.6:.2f}, ease: 'power1.inOut', onUpdate: draw, onStart: draw }}, {L1 + 0.4});
    tl.fromTo(p, {{ v: {MAP['ypFrac']} }}, {{ v: 0.97, duration: {AR - L2 - 0.6:.2f}, ease: 'power1.inOut', onUpdate: draw, immediateRender: false }}, {L2 + 0.3});
    tl.fromTo(p, {{ v: 0.97 }}, {{ v: 1, duration: 0.5, ease: 'power2.out', onUpdate: draw, immediateRender: false }}, {AR + 0.9});
    const sw = [[0, '#tk-s0'], [{RR}, '#tk-s1'], [{L2}, '#tk-s2'], [{AR + 1.0}, '#tk-s3']];
    sw.forEach(([t, id], i) => {{
      tl.fromTo(id, {{ opacity: 0, y: 10 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: 'expo.out' }}, t + (i === 0 ? 0.6 : 0.1));
      if (i < sw.length - 1) tl.to(id, {{ opacity: 0, y: -10, duration: 0.15, ease: 'power2.in' }}, sw[i + 1][0] - 0.05 + (i + 1 === sw.length - 1 ? 0 : 0));
    }});
    // hide while the arrival stamp owns the frame, back for a beat after
    tl.to('#tk', {{ opacity: 0, y: -30, filter: 'blur(10px)', duration: 0.25, ease: 'power3.in' }}, {td - 0.3:.2f});
""")


# ====================================================================== FX overlay: brand wipe + light leak
EVENTS = []  # (kind, absolute cut time)
for k, (st, du) in S.items():
    if k in XN:
        EVENTS.append((XN[k], round(st + du, 3)))
for cid, clips in LEG_CUTS.items():
    t = S[cid][0]
    for name, dur, kind in clips[:-1]:
        t += dur
        EVENTS.append((kind, round(t, 3)))
_h = S["hand"][0]
EVENTS += [("whip", round(_h + 3.5, 3)), ("zoom", round(_h + 8.5, 3))]
EVENTS.sort(key=lambda e: e[1])
WIPES = [t for k, t in EVENTS if k == "wipe"]
LEAKS = [t for k, t in EVENTS if k == "leak"]

fx_js = "    tl.set('#fx-bars', { x: -3000 }, 0);\n    tl.set('#fx-leak', { opacity: 0 }, 0);\n    tl.set('#fx-white', { opacity: 0 }, 0);\n"
for n, T in enumerate(WIPES):
    ir = "" if n == 0 else ", immediateRender: false"
    fx_js += f"""    tl.fromTo('#fx-bars', {{ x: -3000 }}, {{ x: 0, duration: 0.34, ease: 'power3.out'{ir} }}, {T - 0.36:.3f});
    tl.fromTo('#fx-bars', {{ x: 0 }}, {{ x: 2900, duration: 0.34, ease: 'power3.in', immediateRender: false }}, {T + 0.06:.3f});
    tl.fromTo('#fx-logo', {{ opacity: 0, scale: 0.82 }}, {{ opacity: 1, scale: 1, duration: 0.14, ease: 'power2.out'{ir} }}, {T - 0.12:.3f});
    tl.to('#fx-logo', {{ opacity: 0, scale: 1.08, duration: 0.1, ease: 'power2.in' }}, {T + 0.05:.3f});
"""
for n, T in enumerate(LEAKS):
    ir = "" if n == 0 else ", immediateRender: false"
    fx_js += f"""    tl.fromTo('#fx-leak', {{ opacity: 0 }}, {{ opacity: 0.85, duration: 0.32, ease: 'sine.out'{ir} }}, {T - 0.32:.3f});
    tl.to('#fx-leak', {{ opacity: 0, duration: 0.42, ease: 'sine.inOut' }}, {T + 0.02:.3f});
    tl.fromTo('#fx-white', {{ opacity: 0 }}, {{ opacity: 0.5, duration: 0.1, ease: 'power2.out'{ir} }}, {T - 0.08:.3f});
    tl.to('#fx-white', {{ opacity: 0, duration: 0.22, ease: 'power2.out' }}, {T + 0.03:.3f});
    tl.fromTo('.fx-amber', {{ xPercent: -24, rotation: -4 }}, {{ xPercent: 20, rotation: 3, duration: 1.0, ease: 'sine.inOut'{ir} }}, {T - 0.4:.3f});
    tl.fromTo('.fx-gold', {{ xPercent: -30 }}, {{ xPercent: 26, duration: 1.0, ease: 'sine.inOut'{ir} }}, {T - 0.4:.3f});
"""
files["fx"] = scene("fx", TOTAL, """
#root{pointer-events:none;}
#fx-wipe{position:absolute;inset:0;overflow:hidden;}
#fx-bars{position:absolute;left:-660px;top:-200px;height:2320px;display:flex;gap:30px;}
#fx-bars i{display:block;height:100%;transform:skewX(-20deg);}
#fx-bars .b1{width:120px;background:linear-gradient(180deg,#F6DDA0,#E3B868 50%,#B8863C);}
#fx-bars .b2{width:2100px;background:radial-gradient(60% 40% at 50% 50%,#1d1d22 0%,#0c0c0e 100%);border-left:6px solid #E3B868;border-right:6px solid #E3B868;}
#fx-bars .b3{width:60px;background:linear-gradient(180deg,#F6DDA0,#B8863C);}
#fx-logo{position:absolute;left:340px;top:870px;width:400px;height:auto;opacity:0;}
#fx-leak{position:absolute;inset:-16%;opacity:0;overflow:hidden;mix-blend-mode:screen;}
#fx-leak .ly{position:absolute;inset:-20%;}
.fx-amber{background:radial-gradient(ellipse 55% 110% at 12% 55%,rgba(255,240,200,.95),transparent 46%),radial-gradient(ellipse 75% 120% at 26% 52%,rgba(255,150,60,.8),transparent 66%);filter:blur(28px);}
.fx-gold{background:linear-gradient(104deg,transparent 24%,rgba(255,170,70,.35) 40%,rgba(255,246,210,.8) 51%,rgba(255,150,60,.25) 62%,transparent 78%);filter:blur(20px);}
#fx-white{position:absolute;inset:0;background:#FFF6E4;opacity:0;}
""", """    <div id="fx-leak" data-layout-ignore><div class="ly fx-amber"></div><div class="ly fx-gold"></div></div>
    <div id="fx-white" data-layout-ignore></div>
    <div id="fx-wipe" data-layout-ignore><div id="fx-bars"><i class="b1"></i><i class="b2"></i><i class="b3"></i></div><img id="fx-logo" src="assets/img/mark_dark.png" alt=""></div>""", fx_js)

# ---------------------------------------------------------------- write scenes
for k, v in files.items():
    open(f"{P}/compositions/{k}.html", "w").write(v)

# ====================================================================== ROOT
def host(cid, start, dur, track, kind="graphics", z=1):
    return f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{start}" data-duration="{dur}" data-track-index="{track}" data-track-kind="{kind}" data-width="{W}" data-height="{H}" style="z-index:{z}"></div>'

hosts = [host(k, *S[k], 0) for k in S]
hosts.append(host("tracker", TRACK[0], TRACK[1], 1, z=5))
hosts.append(host("fx", 0, TOTAL, 2, z=50))

I, M, L1s, R, L2s, A, Hd, C, O = (S[k][0] for k in ("intro", "map", "leg1", "rnr", "leg2", "arrival", "hand", "cta", "outro"))
voice = [
    ("vo-intro", "talk_intro.wav", I, 11.25, 1.0),
    ("vo-rnr", "talk_rnr.wav", R, 4.4, 1.0),
    ("vo-h1", "h1.wav", Hd, 3.5, 0.85),
    ("vo-h2", "h2.wav", round(Hd + 3.5, 3), 5.0, 1.0),
    ("vo-h3", "h3.wav", round(Hd + 8.5, 3), 2.68, 0.35),
]
vo_html = "\n".join(
    f'      <audio id="{i}" class="clip" src="assets/voice/{f}" data-start="{s}" data-duration="{d}" data-track-index="3" data-volume="{v}" data-fade-in="0.06" data-fade-out="0.12"></audio>'
    for (i, f, s, d, v) in voice
)

# music bed envelope (absolute == clip-relative since it starts at 0)
env = [
    (0, 0.55), (I - 0.15, 0.55), (I + 0.3, 0.15), (I + 11.2, 0.15), (I + 11.8, 0.7), (L1s, 0.95),
    (R - 0.2, 0.95), (R + 0.25, 0.15), (L2s - 0.2, 0.15), (L2s + 0.2, 0.95), (Hd - 0.2, 0.95), (Hd + 0.3, 0.22),
    (C - 0.6, 0.22), (C, 0.6), (O, 0.75), (TOTAL - 1.8, 0.75), (TOTAL, 0.0),
]
env = [(round(t, 3), v) for t, v in env]
auto = json.dumps({"version": 1, "lanes": [{"target": "volume", "points": [{"t": t, "v": v} for t, v in env]}]})
music = f'      <audio id="bgm" class="clip" src="assets/music/bed.wav" data-start="0" data-duration="{TOTAL}" data-track-index="4" data-volume="1" data-automation="{html.escape(auto, quote=True)}"></audio>'

# sound effects keyed to the picture: (file, visual moment, volume); start = moment - measured peak + 1 frame
PEAK = {"whoosh": 0.16, "whoosh-short": 0.16, "pop": 0.12, "impact-bass-1": 0.073, "impact-bass-2": 1.986,
        "sparkle": 0.027, "click": 0.073, "whoosh-cinematic": 2.5}
fxs = [
    ("impact-bass-1", 2.5, 0.75),
    ("pop", I + 3.1, 0.55), ("pop", M + 0.7, 0.5), ("pop", M + 3.6, 0.6),
    ("impact-bass-2", A + 1.0, 0.7), ("sparkle", A + 1.25, 0.45),
    ("pop", Hd + 0.3, 0.45), ("pop", Hd + 5.8, 0.5),
    ("click", C + 4.15, 0.7), ("whoosh-cinematic", C + 4.8, 0.5),
    ("impact-bass-1", O + 0.15, 0.6), ("sparkle", O + 1.75, 0.4),
]
for k, T in EVENTS:
    if k == "wipe":
        fxs += [("whoosh", T - 0.14, 0.6), ("whoosh-short", T + 0.22, 0.4)]
    elif k == "whip":
        fxs += [("whoosh-short", T, 0.55)]
    elif k == "zoom":
        fxs += [("whoosh", T, 0.5)]
    elif k == "leak":
        fxs += [("whoosh-short", T, 0.28), ("sparkle", T - 0.05, 0.18)]
DUR = {"impact-bass-1": 2.12, "impact-bass-2": 2.59, "whoosh-short": 0.57, "whoosh": 0.57, "whoosh-cinematic": 3.2, "pop": 0.72, "click": 0.37, "sparkle": 1.8}
sfx = sorted((n, round(max(0.0, t - PEAK[n] + 1 / 30), 3), v) for (n, t, v) in fxs)
sfx.sort(key=lambda x: x[1])
lanes_end = {}
placed = []
for n, t, v in sfx:
    dd = min(DUR[n], TOTAL - t)
    lane = 5
    while lanes_end.get(lane, -1) > t:
        lane += 1
    lanes_end[lane] = t + dd
    placed.append((n, t, v, dd, lane))
sfx_html = "\n".join(
    f'      <audio id="sfx{i}" class="clip" src="assets/sfx/{n}.mp3" data-start="{t}" data-duration="{dd:.2f}" data-track-index="{lane}" data-volume="{v}" data-fade-out="0.12"></audio>'
    for i, (n, t, v, dd, lane) in enumerate(placed)
)

index = f"""<!doctype html>
<html lang="ms">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <title>Salam Automobile · Delivery KL ke Batu Pahat</title>
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: {W}px; height: {H}px; overflow: hidden; background: #0b0b0d; }}
      #ground {{ position: absolute; inset: 0; background: #0b0b0d; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{TOTAL}" data-width="{W}" data-height="{H}">
      <div id="ground"></div>
{chr(10).join(hosts)}
{vo_html}
{music}
{sfx_html}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
open(f"{P}/index.html", "w").write(index)
print("wrote", len(files), "scenes; total", TOTAL)
