# Generates the two matching persona scenes (Amir/Axia, Hafiz/Saga) so their layout is identical.
import os
HERE = os.path.dirname(os.path.abspath(__file__))
ICON = {
    "person": '<circle cx="12" cy="7.5" r="3.5" /><path d="M5 20c0-4 3-6.5 7-6.5s7 2.5 7 6.5" />',
    "city": '<path d="M3 20h18M5 20V10h4v10M9 20V4h6v16M15 20v-8h4v8M11.5 8h1M11.5 12h1" />',
    "heart": '<path d="M12 20s-7-4.5-7-10a4 4 0 0 1 7-2.5A4 4 0 0 1 19 10c0 5.5-7 10-7 10z" />',
    "route": '<circle cx="6" cy="18" r="2" /><path d="M8 18c6 0 10-1 10-5s-8-3-8-6 3-3 5-3" stroke-dasharray="2.5 2.5" /><path d="M18 2.5a2.6 2.6 0 0 1 2.6 2.6c0 2.2-2.6 4.4-2.6 4.4s-2.6-2.2-2.6-4.4A2.6 2.6 0 0 1 18 2.5z" />',
    "compact": '<path d="M4 9h5V4M20 9h-5V4M4 15h5v5M20 15h-5v5" />',
    "parking": '<rect x="4" y="4" width="16" height="16" rx="3.5" /><path d="M10 17V8h3.2a2.6 2.6 0 0 1 0 5.2H10" />',
    "tag": '<path d="M3.5 12.5V4.5a1 1 0 0 1 1-1h8l8.5 8.5-9 9-8.5-8.5z" /><circle cx="8" cy="8" r="1.6" /><path d="M11 13.5l2 2 3.5-3.5" />',
    "sedan": '<path d="M2.5 16.5v-3.2l3.2-1.2 3-3.6h6.8l3.4 3.6 2.6 1v3.4z" /><circle cx="7" cy="16.8" r="2" /><circle cx="17" cy="16.8" r="2" />',
    "boot": '<rect x="4" y="8" width="16" height="12" rx="2.5" /><path d="M9 8V5.2h6V8M4 13h16M11 13v2h2v-2" />',
    "road": '<path d="M8.5 3L5 21M15.5 3L19 21M12 4v2.5M12 10v3M12 16.5v3" />',
}
CHECK = '<svg viewBox="0 0 24 24"><path d="M5.5 12.5l4.2 4.2 8.8-9.2" /></svg>'

def scene(cid, p, kick, name, chips, car_html, car_name, pick, tiles, T):
    chips_html = "".join(
        f'<div class="ps-chip" id="{p}-ch{i}"><svg viewBox="0 0 24 24">{ICON[ic]}</svg>{txt}</div>'
        for i, (ic, txt) in enumerate(chips))
    tiles_html = "".join(
        f'<div class="card ps-tile" id="{p}-t{i}"><div class="icon-box"><svg viewBox="0 0 24 24">{ICON[ic]}</svg></div>'
        f'<div class="ps-tt">{txt}</div><div class="check ps-ok">{CHECK}</div></div>'
        for i, (ic, txt) in enumerate(tiles))
    return f'''<template>
  <style>
    #root {{ position: absolute; inset: 0; }}
    #{p}-head {{ position: absolute; left: 120px; top: 318px; width: 840px; }}
    #{p}-card {{
      position: absolute; left: 120px; top: 372px; width: 840px; height: 214px;
      display: flex; align-items: center; gap: 24px; padding: 0 28px;
    }}
    #{p}-ava {{ width: 136px; height: 136px; flex: 0 0 auto; }}
    #{p}-name {{ font-size: 70px; font-weight: 900; line-height: 1; }}
    #{p}-chips {{ margin-top: 18px; display: flex; gap: 10px; }}
    .ps-chip {{
      display: inline-flex; align-items: center; gap: 8px; padding: 10px 16px; border-radius: 999px;
      border: 1.5px solid rgba(212, 168, 86, 0.55); background: rgba(212, 168, 86, 0.1);
      font-size: 28px; font-weight: 800; color: #f3dca4; white-space: nowrap;
    }}
    .ps-chip svg {{ width: 30px; height: 30px; stroke: #f3dca4; fill: none; stroke-width: 2.2; stroke-linecap: round; stroke-linejoin: round; }}
    #{p}-car {{ position: absolute; left: 120px; top: 616px; width: 840px; height: 320px; }}
    #{p}-car .studio {{ position: absolute; inset: 0; }}
    #{p}-car .studio img.cut {{ left: 21%; width: 58%; bottom: 10%; }}
    #{p}-cname {{
      position: absolute; left: 24px; bottom: 22px; z-index: 2; display: flex; align-items: center; gap: 12px;
      padding: 10px 22px; border-radius: 999px; background: rgba(11, 11, 13, 0.86);
      border: 1.5px solid rgba(212, 168, 86, 0.6); font-size: 28px; font-weight: 900; letter-spacing: 0.12em; color: #fff;
    }}
    #{p}-cname i {{ width: 12px; height: 12px; border-radius: 50%; background: #f0cf8a; box-shadow: 0 0 12px #f0cf8a; }}
    #{p}-pick {{
      position: absolute; right: 46px; top: -26px; z-index: 3; padding: 12px 24px; border-radius: 16px;
      background: linear-gradient(180deg, #f7e2ad 0%, #dcb064 55%, #b9883d 100%); color: #17110a;
      font-size: 30px; font-weight: 900; letter-spacing: 0.06em; white-space: nowrap;
      box-shadow: 0 0 0 4px rgba(11, 11, 13, 0.9), 0 14px 40px rgba(212, 168, 86, 0.45);
    }}
    #{p}-tiles {{ position: absolute; left: 120px; top: 968px; width: 840px; height: 204px; display: flex; gap: 30px; }}
    .ps-tile {{
      position: relative; width: 260px; height: 204px; display: flex; flex-direction: column;
      align-items: center; justify-content: center; gap: 16px; text-align: center; padding: 0 14px;
    }}
    .ps-tt {{ font-size: 30px; font-weight: 800; line-height: 1.12; }}
    .ps-ok {{ position: absolute; right: -12px; top: -14px; width: 50px; height: 50px; }}
    .ps-ok svg {{ width: 28px; height: 28px; }}
  </style>
  <div id="root" data-composition-id="{cid}" data-width="1080" data-height="1920">
    <div id="{p}-head"><div class="kicker" id="{p}-kick">{kick}</div></div>
    <div class="card" id="{p}-card">
      <svg id="{p}-ava" viewBox="0 0 150 150">
        <defs><linearGradient id="{p}-ag" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#f6dea0" /><stop offset="1" stop-color="#b8873c" /></linearGradient></defs>
        <circle cx="75" cy="75" r="72" fill="#1d1a14" stroke="url(#{p}-ag)" stroke-width="4" />
        <path d="M28 130c6-28 25-42 47-42s41 14 47 42" fill="#2a2418" stroke="url(#{p}-ag)" stroke-width="3" />
        <circle cx="75" cy="64" r="25" fill="#f4e4c4" />
        <path d="M49 60c0-18 12-28 26-28s26 10 26 28c-6-8-16-12-26-12s-20 4-26 12z" fill="url(#{p}-ag)" />
      </svg>
      <div>
        <div id="{p}-name">{name}</div>
        <div id="{p}-chips">{chips_html}</div>
      </div>
    </div>
    <div id="{p}-car" data-layout-allow-overlap>
      <div class="studio">{car_html}<div id="{p}-sweep" style="position:absolute;inset:0;z-index:2;background:linear-gradient(105deg,rgba(255,255,255,0) 40%,rgba(255,255,255,0.55) 50%,rgba(255,255,255,0) 60%);background-size:300% 100%;background-position:100% 0"></div></div>
      <div id="{p}-cname"><i></i>{car_name}</div>
      <div id="{p}-pick">{pick}</div>
    </div>
    <div id="{p}-tiles" data-layout-allow-overlap>{tiles_html}</div>
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
      const T = {T};
      tl.fromTo("#{p}-kick", {{ opacity: 0, y: 14 }}, {{ opacity: 1, y: 0, duration: 0.3, ease: "power3.out" }}, 0.0);
      tl.fromTo("#{p}-card", {{ opacity: 0, x: -90 }}, {{ opacity: 1, x: 0, duration: 0.42, ease: "power3.out" }}, 0.04);
      tl.fromTo("#{p}-ava", {{ scale: 0.5 }}, {{ scale: 1, duration: 0.42, ease: "back.out(2.2)" }}, 0.12);
      tl.fromTo("#{p}-name", {{ opacity: 0, y: 20 }}, {{ opacity: 1, y: 0, duration: 0.35, ease: "power3.out" }}, T.name - 0.08);
      tl.fromTo("#{p}-name", {{ scale: 1 }}, {{ scale: 1.06, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false, transformOrigin: "0% 50%" }}, T.name + 0.2);
      T.chips.forEach((t, i) => tl.fromTo(`#{p}-ch${{i}}`, {{ opacity: 0, scale: 0.5, y: 10 }}, {{ opacity: 1, scale: 1, y: 0, duration: 0.32, ease: "back.out(2.2)" }}, t));
      // car card
      tl.fromTo("#{p}-car", {{ opacity: 0, y: 80, scale: 0.95 }}, {{ opacity: 1, y: 0, scale: 1, duration: 0.5, ease: "power3.out" }}, T.car);
      tl.fromTo("#{p}-car img", {{ x: -30, scale: 1.06 }}, {{ x: 0, scale: 1.0, duration: 3.6, ease: "power1.out" }}, T.car);
      tl.fromTo("#{p}-cname", {{ opacity: 0, x: -30 }}, {{ opacity: 1, x: 0, duration: 0.35, ease: "power3.out" }}, T.carName);
      tl.fromTo("#{p}-sweep", {{ backgroundPosition: "100% 0" }}, {{ backgroundPosition: "-50% 0", duration: 0.9, ease: "power2.inOut" }}, T.carName);
      tl.fromTo("#{p}-pick", {{ opacity: 0, scale: 2, rotation: 10 }}, {{ opacity: 1, scale: 1, rotation: 3, duration: 0.3, ease: "back.out(1.7)" }}, T.carName + 0.05);
      // benefit tiles
      T.tiles.forEach((t, i) => {{
        tl.fromTo(`#{p}-t${{i}}`, {{ opacity: 0, y: 60 }}, {{ opacity: 1, y: 0, duration: 0.38, ease: "power3.out" }}, t);
        tl.fromTo(`#{p}-t${{i}} .icon-box`, {{ rotation: -20, scale: 0.6 }}, {{ rotation: 0, scale: 1, duration: 0.4, ease: "back.out(2.2)" }}, t + 0.08);
        tl.fromTo(`#{p}-t${{i}} .ps-ok`, {{ opacity: 0, scale: 0 }}, {{ opacity: 1, scale: 1, duration: 0.3, ease: "back.out(2.6)" }}, t + 0.3);
      }});
      tl.fromTo("#{p}-tiles", {{ scale: 1 }}, {{ scale: 1.03, duration: 0.18, ease: "power2.out", yoyo: true, repeat: 1, immediateRender: false }}, T.end - 0.55);
      tl.to(["#{p}-head", "#{p}-card", "#{p}-car", "#{p}-tiles"], {{ opacity: 0, y: -50, duration: 0.22, ease: "power2.in" }}, T.end - 0.24);
      window.__timelines["{cid}"] = tl;
    }})();
  </script>
</template>
'''

OUT = os.path.join(HERE, "..", "compositions")
# local cue times = global word times - scene start (amir 6.30, hafiz 13.45)
open(os.path.join(OUT, "amir.html"), "w").write(scene(
    "amir", "am", "Watak 01", "Amir",
    [("person", "Bujang"), ("city", "Kerja tengah KL")],
    '<img class="cut" src="assets/img/axia_cut.png" alt="" />', "PERODUA AXIA", "PILIHAN AMIR",
    [("compact", "Kecil"), ("parking", "Senang parking"), ("tag", "Bulanan murah")],
    '{name: 0.50, chips: [1.36, 2.02], car: 3.20, carName: 3.78, tiles: [4.24, 4.88, 5.90], end: 7.15}'))
open(os.path.join(OUT, "hafiz.html"), "w").write(scene(
    "hafiz", "hf", "Watak 02", "Hafiz",
    [("heart", "Dah kahwin"), ("route", "Kampung jauh")],
    '<img class="photo" src="assets/img/saga_src.png" alt="" />', "PROTON SAGA MC3", "PILIHAN HAFIZ",
    [("sedan", "Kereta sedan"), ("boot", "Boot berasingan"), ("road", "Selesa jalan jauh")],
    '{name: 0.86, chips: [1.82, 2.42], car: 3.66, carName: 4.20, tiles: [5.10, 6.20, 7.26], end: 9.17}'))
print("ok")
