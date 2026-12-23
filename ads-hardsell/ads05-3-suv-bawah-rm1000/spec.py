BGM = "ads_drive.mp3"
OUTRO = ("ATIVA · TRAZ · X50", "#SalamAutomobile")
GOLD = ["ativa", "traz", "x50", "turbo", "percuma", "sekarang", "suv"]
RED = ["rm1,000"]
NOTE = [(8, 13, "Anggaran Ativa X. Deposit 10%, 9 tahun, termasuk insurans. Tertakluk kepada bank & profil."), (14, 19, "Anggaran Traz X. Deposit 10%, 9 tahun, termasuk insurans. Tertakluk kepada bank & profil."), (20, 26, "Anggaran X50 Executive. Deposit 10%, 9 tahun, termasuk insurans. Tertakluk kepada bank & profil."), (27, None, "Ativa X, Traz X, X50 Executive. Anggaran: deposit 10%, 9 tahun, termasuk insurans.|Tertakluk kepada bank & profil.")]
def no(s, k, at): s.el(f'<div style="font-size:64px;font-weight:900;color:#1b1407;line-height:1">{k}</div>', 70, 300, 110, 110, at, "slam", css="border-radius:26px;background:linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d);display:flex;align-items:center;justify-content:center;box-shadow:0 12px 30px rgba(212,168,86,.35)")
def build(A):
    s = A.scene(0)                                   # HOOK
    s.stage(y=1030, tone="red"); s.back("SUV", 480, 520)
    s.txt("SIAPA KATA", 296, 84, 0.0, "in"); s.txt("SUV MESTI", 390, 130, 2, "slam"); s.txt("!RM1,000!", 530, 200, 4, "slam"); s.txt("SEBULAN?", 750, 110, 5, "slam")
    i = s.car("x50-snow-white", 140, 800, 800, .05, "left", sweep=None, dark=9.0)
    s.stamp("SALAH!", 200, 570, 150, 6, rot=-10); s.fx("wrong", 6, .5)
    s = A.scene(8, "slash")                          # 1 ATIVA
    s.stage(y=1010, speed=1.6); s.back("ATIVA", 560, 340); no(s, 1, .1); s.txt("PERODUA", 304, 46, 8, "up", x=206, w=600, align="left", ls=.2); s.txt("*ATIVA*", 354, 110, 9, "slam", x=206, w=700, align="left", until=None)
    s.car("ativa-pearl-delima-red", 20, 700, 1040, .05, "left"); s.txt("ENJIN *TURBO*", 510, 120, 10, "slam", until=12); s.odo("687", 480, 240, 12, dur_=1.0, suf="sebulan")
    s = A.scene(14, "whip")                          # 2 TRAZ
    s.stage(y=1010, speed=1.6); s.back("TRAZ", 560, 380); no(s, 2, .1); s.txt("PERODUA", 304, 46, 14, "up", x=206, w=600, align="left", ls=.2); s.txt("*TRAZ*", 354, 110, 15, "slam", x=206, w=700, align="left")
    s.car("traz-ivory-white", 20, 700, 1040, .05, "right"); s.txt("*6* BEG UDARA", 510, 120, 16, "slam", until=19); s.odo("808", 480, 240, 19, dur_=.95, suf="sebulan")
    s = A.scene(20, "whipl")                         # 3 X50
    s.stage(y=1010, speed=1.6); s.back("X50", 540, 480); no(s, 3, .1); s.txt("PROTON", 304, 46, 20, "up", x=206, w=600, align="left", ls=.2); s.txt("*X50*", 354, 110, 21, "slam", x=206, w=700, align="left")
    s.car("x50-teal-bayou-green", 20, 700, 1040, .05, "left"); s.txt("*TURBO*", 510, 140, 22, "slam", until=23); s.odo("181", 480, 230, 23, dur_=.9, pre="", suf="KUASA KUDA", until=26); s.odo("945", 480, 240, 26, dur_=1.0, suf="sebulan")
    s = A.scene(27, "flash")                         # barisan
    s.stage(y=1120, halo=(540, 760, 1200)); s.txt("SEMUA BAWAH *RM1,000*", 296, 80, 27, "in", until=32)
    ids = []
    for k, (nm, car, rm, c) in enumerate((("ATIVA", "ativa-pearl-delima-red", "687", .1), ("TRAZ", "traz-ivory-white", "808", (27, .45)), ("X50", "x50-teal-bayou-green", "945", (27, .8)))):
        ids.append(s.el(f'<img src="{ASSET("cars", car+".webp")}" alt="" style="position:absolute;left:18px;top:8px;width:430px" /><div style="position:absolute;left:480px;top:34px;font-size:52px;font-weight:900">{nm}</div><div class="g-text" style="position:absolute;left:480px;top:96px;font-size:104px;font-weight:900;line-height:1.05">RM{rm}</div><div style="position:absolute;left:0;bottom:0;height:12px;width:940px;background:rgba(255,255,255,.08)"></div><div id="%%b" style="position:absolute;left:0;bottom:0;height:12px;width:{int(rm)*.94:.0f}px;background:linear-gradient(90deg,#b9883d,#f7e2ad);transform-origin:0 50%"></div>', 70, 400 + k * 276, 940, 256, c, "left" if k % 2 == 0 else "right", cls="panel", css="overflow:hidden"))
        s.ft(f"#{ids[-1]}b", "scaleX:0", "scaleX:1", .7, s.L(c) + .2, "power3.out")
    s.txt("KAU PILIH *YANG MANA?*", 296, 80, 32, "slam"); t = s.L(33)
    for k, i in enumerate(ids): s.add(f'tl.to("#{i}",{{scale:1.05,borderColor:"#f7e2ad",duration:.14,yoyo:true,repeat:1,ease:"power2.out"}},{t+k*.3:.2f});'); s.fx("click-soft", t + k * .3, .6)
    s = A.scene(36, "slash"); s.cta("x50-teal-bayou-green", 36, 37, 38, 39, 43, kicker="SUV MANA NGAM DENGAN GAJI?", form="Kira ikut gaji", f=(("GAJI BULANAN", "RM _,___"), ("SUV IDAMAN", "Ativa / Traz / X50"), ("NO. WHATSAPP", "01_-___ ____")), btn="KIRA IKUT GAJI")
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='3 SUV Baru', pill='Bawah RM1,000!', sub='Bulanan Ativa, Traz & X50', objs=[dict(img=K + "cars/ativa-pearl-delima-red_m.webp", x=10, y=690, w=560, h=290), dict(img=K + "cars/traz-ivory-white_m.webp", x=520, y=700, w=560, h=290), dict(img=K + "cars/x50-teal-bayou-green_m.webp", x=170, y=860, w=760, h=390)])
