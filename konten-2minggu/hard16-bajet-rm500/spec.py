BGM = "ads_punchy.mp3"
OUTRO = ("BAWAH RM500 SEBULAN", "#SalamAutomobile")
GOLD = ["rm500", "axia", "bezza", "saga", "rm378", "rm430", "rm436", "baru", "percuma", "bio"]
RED = []
NOTE = [(6, None, "Axia G, Bezza 1.0 G (auto), Saga 1.5 Standard. Anggaran: deposit 10%, 9 tahun, termasuk insurans.|Tertakluk kepada bank & profil.")]
CHK = '<svg viewBox="0 0 24 24" width="{0}" height="{0}" fill="none" stroke="#17130b" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" style="background:linear-gradient(180deg,#8df0b4,#2fa35c);border-radius:50%;padding:14px;box-sizing:border-box"><path d="M5 12l5 5 9-10"/></svg>'
def unit(s, n, name, brand, car, price, c0, cn, cp, dr, pills, tr):   # nombor -> nama -> harga + tolok bajet RM500
    s.stage(y=1140, halo=(540, 860, 1150), speed=1.5); s.back(name, 560, 420); s.txt(f"NOMBOR {n}", 292, 116, c0, "slam", until=cn); s.txt(f"{brand} *{name}*", 292, 100, cn, "slam")
    s.car(car, 60, 720, 940, (c0, .05), dr, z=4, sweep=.6); s.odo(str(price), 398, 190, cp, dur_=.7, suf="sebulan")
    g = s.el(f'<div style="position:absolute;left:0;top:0;width:900px;height:46px;border-radius:23px;background:rgba(255,255,255,.12);border:2px solid rgba(226,184,104,.55);box-sizing:border-box;overflow:hidden"><div id="%%f" style="position:absolute;left:0;top:0;bottom:0;width:{price/5:.1f}%;border-radius:23px;background:linear-gradient(90deg,#b9883d,#f7e2ad)"></div></div><div style="position:absolute;left:4px;top:56px;font-size:32px;font-weight:800;color:#fff">Baki bajet <span class="g-text">RM{500-price}</span></div><div style="position:absolute;right:4px;top:56px;font-size:32px;font-weight:800;color:#d8d8de">Bajet RM500</div>', 90, 628, 900, 100, (cp, .1), "up", snd=None, z=6)
    s.add(f'tl.fromTo("#{g}f",{{scaleX:0,transformOrigin:"0% 50%"}},{{scaleX:1,duration:.7,ease:"power3.out"}},{s.L((cp, .15)):.3f});')
    for k, (t, ic, x, c) in enumerate(pills): s.pill(t, x, 1140, c, ic, size=36)
def build(A):
    s = A.scene(0)                                   # HOOK
    s.stage(y=1130, halo=(540, 620, 1300)); s.txt("BAJET KAU", 256, 104, 0.0, "in"); s.odo("500", 380, 300, 0.0, dur_=.8); s.txt("SEBULAN", 716, 110, 1, "slam", cls="box", rot=-3)
    s.txt("DAPAT KERETA BARU *APA?*", 884, 74, 2, "slam"); 
    for k, (c, x) in enumerate((("axia-coral-blue", 10), ("bezza-ivory-white", 365), ("saga-ruby-red", 720))): s.car(c, x, 1000, 350, .12 + k * .14, "up", dark=30.0, sweep=None, z=4); s.txt("?", 1016, 130, (3, k * .16), "pop", x=x, w=350, z=7, snd=k == 0)
    s.shake((0, .8), 12); s.fx("cash", (0, .8), .35)
    s = A.scene(6, "whip"); unit(s, 1, "AXIA", "PERODUA", "axia-coral-blue", 378, 6, 8, 9, "left", (("Senang parking", "park", 70, 11), ("Jimat minyak", "fuel", 580, 13)), 0)
    s = A.scene(15, "whipl"); unit(s, 2, "BEZZA", "PERODUA", "bezza-ivory-white", 430, 15, 17, 18, "right", (("Boot besar", "boot", 100, 19), ("Gear auto", "gear", 580, 21)), 0)
    s = A.scene(23, "whip"); unit(s, 3, "SAGA", "PROTON", "saga-ruby-red", 436, 23, 25, 26, "left", (("Enjin 1.5 liter", "engine", 320, 27),), 0)
    s = A.scene(30, "flash")                         # tiga-tiga lepas
    s.stage(y=1150, halo=(540, 760, 1250)); s.txt("*3-3* BAWAH RM500", 288, 100, 30, "slam", until=36); s.txt("MANA SATU KAU *LAYAK?*", 288, 88, 36, "slam"); ids = []
    for k, (c, n, p) in enumerate((("axia-coral-blue", "Axia", 378), ("bezza-ivory-white", "Bezza", 430), ("saga-ruby-red", "Saga", 436))):
        y = 420 + k * 256; s.el(f'<div style="position:absolute;left:400px;top:42px;font-size:44px;font-weight:800;color:#d8d8de">{n}</div><div class="g-text" style="position:absolute;left:396px;top:92px;font-size:96px;font-weight:900;letter-spacing:-.03em;white-space:nowrap">RM{p}</div>', 70, y, 940, 236, .05 + k * .13, "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short"); s.car(c, 88, y + 28, 380, .15 + k * .13, "zoom", z=7, snd=False, sweep=None)
        s.el(CHK.format(110), 870, y + 62, 110, 110, (32, k * .16), "pop", z=8, snd="ping"); ids.append(s.el("", 70, y, 940, 236, (36, .1), "cut", css="border-radius:34px;border:8px solid #f7d98c;box-shadow:0 0 60px rgba(247,217,140,.5);opacity:0", z=9, snd=None))
    for q in range(6): t = s.L((36, .1)) + q * .22; s.add("".join(f'tl.set("#{i}",{{opacity:{1 if (q % 3) == k else 0}}},{t:.3f});' for k, i in enumerate(ids))); s.fx("key-press", round(t, 3), .8)
    s.stamp("KERETA BARU!", 150, 700, 120, 34, rot=-8, z=20, color="#ffd98a", until=36)
    s = A.scene(41, "slash"); s.cta("bezza-ivory-white", 41, 42, 43, 45, 47, kicker="RM500 SEBULAN, LAYAK YANG MANA?", l2="*KAT BIO*", foot="LINK KAT BIO", f=(("GAJI BULANAN", "RM 2,___"), ("BAJET", "RM 500"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/cars/"
COVER = dict(title='Bajet Kereta Baru', pill='RM500 Sebulan!', sub='3 Pilihan Bawah RM500', objs=[dict(img=K + "axia-coral-blue_m.webp", x=10, y=690, w=560, h=290), dict(img=K + "bezza-ivory-white_m.webp", x=520, y=700, w=560, h=290), dict(img=K + "saga-ruby-red_m.webp", x=170, y=930, w=760, h=380)])
