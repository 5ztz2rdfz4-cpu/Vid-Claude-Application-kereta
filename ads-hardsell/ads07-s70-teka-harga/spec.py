BGM = "ads_punchy.mp3"
OUTRO = ("PROTON S70", "#SalamAutomobile")
GOLD = ["s70", "carplay", "percuma", "sekarang", "pandai"]
RED = ["salah"]
NOTE = [(9, 15, "Harga OTR Proton S70 Lite, tanpa insurans."), (16, 26, "Ciri-ciri ini ada pada semua varian Proton S70."), (27, None, "Anggaran S70 Lite: deposit 10%, 9 tahun, termasuk insurans. Tertakluk kepada bank & profil.")]
def guess(A, cue, num, ws, stamp, tr):
    s = A.scene(cue, tr); s.stage(y=1020, tone="red", halo=(540, 560, 1100)); s.car("s70-marine-blue", 40, 690, 1000, 0.0, "cut", sweep=None, snd=False, dark=9.0)
    s.txt("RM" + num + "?", 380, 190, 0.0, "slam"); s.stamp(stamp, 200 if len(stamp) < 8 else 150, 400, 170 if len(stamp) < 8 else 110, ws, rot=-9); s.fx("wrong", ws, .55); s.flash(ws, .25)
    s.el('<svg viewBox="0 0 24 24" width="260" height="260" fill="none" stroke="#ff3b52" stroke-width="4" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>', 410, 780, 260, 260, (ws, .1), "slam", z=7)
def build(A):
    s = A.scene(0)                                   # HOOK: game show
    s.stage(y=1020); s.car("s70-marine-blue", 40, 690, 1000, 0.0, "cut", sweep=.5, snd=False, dark=9.0); s.txt("TEKA HARGA", 296, 130, 0.0, "in"); s.txt("KERETA NI", 436, 100, 2, "slam", cls="rbox", rot=-3)
    for k in range(3): i = s.el(f'<span style="font-size:230px;font-weight:900" class="g-text">?</span>', (150, 455, 770)[k], (690, 610, 700)[k], at=.05 + k * .12, fx="pop", z=7); s.add(f'tl.fromTo("#{i} span",{{display:"inline-block",y:0}},{{y:-26,duration:.32,yoyo:true,repeat:5,ease:"sine.inOut"}},{k*.1:.2f});')
    s.fx("riser", 0.0, .25, ms=1.95)
    guess(A, 4, "100,000", 5, "SALAH!", "whip"); guess(A, 6, "80,000", 7, "SALAH LAGI!", "whipl")
    s = A.scene(9, "flash")                          # reveal
    s.stage(y=1010, speed=1.6); s.back("S70", 520, 480); s.txt("PROTON", 300, 62, 10, "up", ls=.3); s.txt("*S70*", 366, 210, 11, "slam"); s.car("s70-marine-blue", 0, 680, 1080, 0.0, "cut", sweep=.5, snd=False, dark=10); s.zoom(11, 1.05); s.burst(540, 860, (10, .02), 700)
    s = A.scene(12, "slash")                         # harga
    s.stage(y=1010); s.back("S70", 520, 480, 90); s.txt("HARGA BERMULA", 302, 60, 12, "up", ls=.12); s.odo("59,800", 376, 220, 14, dur_=1.5); s.txt("JE!", 566, 116, 15, "slam", x=700, w=320, cls="rbox", rot=-8); s.swap(["s70-snow-white", "s70-marine-blue"], [0.0, 14], 20, 700, 1040)
    s = A.scene(16, "slash")                         # ciri
    s.stage(y=1030); s.photo("s70-na-kabin-0", 60, 300, 960, 640, 0.0, 19, "zoom", "*6* beg udara", "", "airbag"); s.photo("s70-na-kabin-1", 60, 300, 960, 640, 19, 21, "right", "Skrin *CarPlay*", "", "screen", pos="90% 40%", zoom=1.5)
    s.car("s70-armour-silver", 260, 800, 760, .1, "right", until=21, exit="right"); s.txt("AMARAN *BLIND SPOT*", 310, 100, 21, "slam"); s.car("s70-marine-blue", 290, 690, 760, 21, "cut", snd=False)
    for k in range(4): s.el(f'<svg width="330" height="520" viewBox="0 0 330 520"><path d="M{330-90-k*58} {260-60-k*46}Q{330-140-k*76} 260 {330-90-k*58} {260+60+k*46}" fill="none" stroke="#ff5a6e" stroke-width="{16-k*2}" stroke-linecap="round" opacity="{1-k*.2:.1f}"/></svg>', 20, 640, 330, 520, (21, .12 + k * .14), "fade", snd="ping" if k in (0, 2) else None, z=3)
    s.el('<svg viewBox="0 0 24 24" width="150" height="150" fill="none" stroke="#ff5a6e" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 3l10 18H2z" fill="rgba(60,8,14,.9)"/><path d="M12 10v5M12 18v.4"/></svg>', 70, 560, 150, 150, (22, 0), "pop", z=7, snd="ping"); s.stamp("SEMUA VARIAN ADA", 130, 455, 74, 24, rot=-5, color="#5fd38a")
    s = A.scene(27, "whip")                          # bulanan
    s.stage(y=1000, halo=(540, 640, 1000)); s.txt("BULANAN BERMULA", 302, 60, 27, "up", ls=.12); s.odo("652", 376, 320, 29, dur_=.95); s.car("s70-snow-white", 80, 790, 920, .05, "left", sweep=.9)
    s = A.scene(30, "slash")                         # punch
    s.stage(y=1010, halo=(540, 700, 1150)); s.txt("NAMPAK *MAHAL*", 320, 130, 30, "slam", until=32); s.txt("PADAHAL KAU YANG", 310, 84, 32, "up"); s.txt("PANDAI PILIH", 424, 150, 35, "slam", cls="box", rot=-3); s.car("s70-marine-blue", 10, 670, 1060, .1, "left", sweep=1.4); s.zoom(35, 1.05)
    s = A.scene(37, "flash"); s.cta("s70-marine-blue", 37, 38, 39, 40, 42, f=(("GAJI BULANAN", "RM _,___"), ("MODEL IDAMAN", "Proton S70"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Teka Harga S70', pill='RM100,000?', sub='Ramai Salah Teka!', objs=[dict(img=K + "cars/s70-marine-blue_m.webp", x=50, y=735, w=990, h=500)])
