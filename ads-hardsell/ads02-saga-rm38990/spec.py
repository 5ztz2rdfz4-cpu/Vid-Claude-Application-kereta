BGM = "ads_drive.mp3"
OUTRO = ("PROTON SAGA BARU", "#SalamAutomobile")
GOLD = ["saga", "led", "digital", "percuma", "sekarang", "1.5"]
NOTE = [(1, 10, "Harga OTR Proton Saga 1.5 Standard (tanpa insurans)."), (11, 20, "Harga OTR Saga 1.5 Standard, tanpa insurans. Ketiga-tiga ciri ini ada pada semua varian."), (21, 30, "CarPlay & kunci pintar: Executive ke atas. 6 beg udara: Premium."), (31, None, "Anggaran Saga 1.5 Standard: deposit 10%, 9 tahun, termasuk insurans.|Tertakluk kepada bank & profil.")]
HZ = "background:repeating-linear-gradient(115deg,#f7e2ad 0 46px,#15110a 46px 92px);border-radius:12px;box-shadow:0 14px 34px rgba(0,0,0,.6),inset 0 0 0 3px rgba(255,240,200,.5)"
def build(A):
    s = A.scene(0)                                   # HOOK: palang had harga, Saga lalu bawah
    s.stage(y=1020, speed=1.8); s.back("SAGA", 700, 400)
    b = s.el(f'<div style="position:absolute;left:210px;top:-420px;width:14px;height:440px;background:#c79a50"></div><div style="position:absolute;left:856px;top:-420px;width:14px;height:440px;background:#c79a50"></div>'
             f'<div class="panel" style="left:60px;top:0;width:960px;height:276px;border:4px solid #e3b968;border-radius:30px"></div><div style="position:absolute;left:60px;top:292px;width:960px;height:48px;{HZ}"></div>', 0, 290, 1080, 340, 0.0, "cut", (2, -.24), "up", snd=None, z=4)
    s.txt("BAWAH", 312, 84, 0.0, "in", until=(2, -.24), ls=.1); k = s.txt("*RM40,000*", 396, 170, 0.0, "in", until=(2, -.24)); s.to(f"#{k}i", "scale:1.08", .12, s.L(1)); s.fx("impact-bass-1", 1, .4)
    s.car("saga-marine-blue", 0, 690, 1070, 0.0, "left", sweep=.8)
    s.txt("KAU DAPAT ENJIN", 330, 84, (2, .02), "up"); s.txt("*1.5 LITER!*", 436, 200, 5, "slam"); s.zoom(5, 1.05)
    s = A.scene(7, "slash")                          # nama + harga
    s.stage(y=1010); s.back("SAGA", 500, 400, 90)
    s.txt("PROTON", 300, 60, 8, "up", ls=.3, until=11); s.txt("*SAGA BARU*", 366, 170, 9, "slam", until=11)
    s.txt("HARGA BERMULA", 304, 58, 11, "up", ls=.12); s.odo("38,990", 376, 230, 13, dur_=1.5)
    s.swap(["saga-ruby-red", "saga-snow-white", "saga-marine-blue"], [0.0, 10, 13], 40, 690, 1000)
    s = A.scene(14, "zoom")                          # meter kuasa
    s.stage(y=1020, halo=(540, 640, 1000)); import math
    tk = "".join(f'<line x1="{380+300*math.cos(math.radians(a)):.0f}" y1="{380+300*math.sin(math.radians(a)):.0f}" x2="{380+(262 if k%4==0 else 280)*math.cos(math.radians(a)):.0f}" y2="{380+(262 if k%4==0 else 280)*math.sin(math.radians(a)):.0f}" stroke="{"#f3dca4" if k%4==0 else "rgba(243,220,164,.5)"}" stroke-width="{7 if k%4==0 else 4}"/>' for k, a in enumerate([150 + 240 * k / 24 for k in range(25)]))
    d = s.el(f'<svg viewBox="0 0 760 600" width="760" height="600"><path d="M{380+340*math.cos(math.radians(150)):.1f} {380+340*math.sin(math.radians(150)):.1f}A340 340 0 1 1 {380+340*math.cos(math.radians(30)):.1f} {380+340*math.sin(math.radians(30)):.1f}" fill="none" stroke="rgba(212,168,86,.25)" stroke-width="22" stroke-linecap="round"/><path id="%%a" d="M{380+340*math.cos(math.radians(150)):.1f} {380+340*math.sin(math.radians(150)):.1f}A340 340 0 1 1 {380+340*math.cos(math.radians(30)):.1f} {380+340*math.sin(math.radians(30)):.1f}" fill="none" stroke="#f0cf8a" stroke-width="22" stroke-linecap="round" stroke-dasharray="1424" stroke-dashoffset="1424"/>{tk}<g id="%%n"><path d="M380 372L640 380L380 388Z" fill="#ff4a5f"/><circle cx="380" cy="380" r="20" fill="#f3dca4"/></g></svg>', 160, 300, 760, 600, 0.0, "pop")
    s.add(f'tl.fromTo("#{d}n",{{rotation:150,svgOrigin:"380 380"}},{{rotation:372,duration:1.0,ease:"power3.out"}},{s.L(14)});tl.fromTo("#{d}a",{{strokeDashoffset:1424}},{{strokeDashoffset:110,duration:1.0,ease:"power3.out"}},{s.L(14)});'); s.fx("riser", 0.0, .3, ms=1.95)
    s.odo("120", 640, 210, 14, dur_=.9, pre="", suf="PS"); s.txt("KUASA KUDA", 866, 84, 15, "slam", cls="box")
    s.car("saga-ruby-red", 230, 950, 620, .1, "left", sweep=None, snd=False)
    s = A.scene(17, "whip")                          # lampu LED
    s.stage(y=1010, rays=False, halo=(780, 900, 800)); s.txt("LAMPU *LED*", 320, 150, 17, "slam"); s.txt("projektor, semua varian", 494, 56, 18, "pop", cls="dbox")
    i = s.car("saga-marine-blue", 20, 640, 1040, 0.0, "cut", sweep=None, snd=False)
    s.add(f'tl.fromTo("#{i} img",{{filter:"brightness(.28)"}},{{filter:"brightness(1)",duration:.25}},{s.L(18)});')
    for fx, fy, r in ((.69, .53, 380), (.975, .57, 260)): s.el("", 20 + 1040 * fx - r / 2, 640 + 490 * fy - r / 2, r, r, 18, "pop", css="border-radius:50%;background:radial-gradient(closest-side,#fff,rgba(214,234,255,.75) 16%,rgba(150,190,255,.25) 45%,rgba(0,0,0,0))", snd=None, z=4)
    s.el("", 20 + 1040 * .69 - 420, 640 + 490 * .53 - 4, 840, 8, 18, "pop", css="border-radius:8px;background:linear-gradient(90deg,rgba(0,0,0,0),rgba(230,242,255,.95),rgba(0,0,0,0))", snd=None, z=4); s.flash(18, .5); s.fx("click-soft", 18, .8); s.fx("impact-bass-1", 18, .4)
    s = A.scene(19, "whipl")                         # meter digital
    s.stage(y=1020); s.photo("saga-kabin-1", 60, 300, 960, 800, 0.0, None, "zoom", "Meter *digital*", "Skrin 7 inci, semua varian", "meter", pos="92% 40%", zoom=1.45)
    s = A.scene(21, "slash")                         # varian atas
    s.stage(y=1020); s.txt("VARIAN ATAS ADA", 296, 74, 21, "up", ls=.04)
    s.photo("saga-kabin-2", 60, 400, 960, 740, .1, 25, "right", "Wireless *CarPlay*", "", "screen", pos="85% 40%"); s.photo("f-saga-key", 60, 400, 960, 740, 25, 27, "left", "Kunci *pintar*", "", "key"); s.photo("f-saga-airbag", 60, 400, 960, 740, 27, None, "up", "*6* beg udara", "", "airbag")
    s = A.scene(31, "flash")                         # bulanan
    s.stage(y=1000, halo=(540, 640, 1000)); s.txt("BULANAN BERMULA", 300, 60, 31, "up", ls=.12); s.odo("436", 376, 330, 33, dur_=.9); s.txt("JE!", 690, 110, 34, "slam", x=700, w=300, cls="rbox", rot=-8); s.car("saga-ruby-red", 90, 800, 900, .1, "left", sweep=.9)
    s = A.scene(35, "slash"); s.cta("saga-marine-blue", 35, 36, 37, 38, 40, f=(("GAJI BULANAN", "RM 2,___"), ("MODEL IDAMAN", "Proton Saga 1.5"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Saga 1.5 Baru', pill='RM38,990 Je!', sub='Anggaran RM436 Sebulan', objs=[dict(img=K + "cars/saga-marine-blue_m.webp", x=50, y=735, w=990, h=500)])
