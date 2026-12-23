BGM = "ads_drive.mp3"
OUTRO = ("PERODUA MYVI", "#SalamAutomobile")
GOLD = ["myvi", "percuma", "sekarang", "padu", "luas"]
NOTE = [(19, 28, "Myvi 1.3 G. Harga OTR tanpa insurans."), (29, None, "Anggaran Myvi 1.3 G: deposit 10%, 9 tahun, termasuk insurans.|Tertakluk kepada bank & profil.")]
CL = ["myvi-electric-blue", "myvi-granite-grey", "myvi-cranberry-red", "myvi-glittering-silver", "myvi-ivory-white"]
def lane(s, y, w, dur, off, n, seq):   # satu lorong Myvi bergerak ke kanan
    gap = w * 1.12; i = s.el("".join(f'<img src="{ASSET("cars", CL[(k+seq)%5]+".webp")}" alt="" style="position:absolute;left:{k*gap:.0f}px;top:0;width:{w}px" />' for k in range(n)), 0, y, None, None, 0.0, "cut", snd=None, z=3)
    s.add(f'tl.fromTo("#{i}",{{x:{-(gap*n-1080):.0f}}},{{x:{off},duration:{dur},ease:"none"}},0);')
def build(A):
    s = A.scene(0)                                   # HOOK: jalan penuh Myvi
    s.stage(y=520, rays=False, speed=2.4, halo=(540, 520, 1200))
    lane(s, 560, 370, s.D, 0, 6, 0); lane(s, 696, 480, s.D, 0, 6, 2); lane(s, 866, 640, s.D, 0, 5, 1)
    s.txt("CUBA KAU KELUAR", 296, 84, 0.0, "in", until=5); s.txt("*JALAN SEKARANG*", 396, 104, 3, "slam", until=5)
    s.txt("KIRA BERAPA", 296, 84, 5, "up"); s.txt("*MYVI*", 380, 170, 7, "slam"); s.fx("car-pass", .3, .4); s.fx("car-pass", 1.7, .4); s.fx("car-pass", 3.0, .4)
    s = A.scene(10, "zoom")                          # dinding Myvi
    s.stage(y=1300, rays=False, hz=False, grid=False)
    for r in range(5):
        for c in range(3): s.el(f'<img src="{ASSET("cars", CL[(r*3+c*2)%5]+".webp")}" alt="" style="width:350px" />', 8 + c * 354, 300 + r * 180, 350, None, .02 + (r * 3 + c) * .03, "pop", snd="pop" if (r * 3 + c) % 4 == 0 else None, z=2, d=.2)
    s.el("", 0, 0, 1080, 1920, 10, "fade", css="background:radial-gradient(760px 520px at 50% 38%,rgba(8,6,4,.88),rgba(8,6,4,.35) 70%,rgba(8,6,4,.1))", z=3, snd=None)
    s.txt("BANYAK, KAN?", 500, 150, 10, "slam", until=12); s.txt("ADA", 440, 130, 12, "slam"); s.txt("*SEBAB DIA*", 590, 170, 13, "slam"); s.zoom(12, 1.08)
    s = A.scene(15, "slash")                         # ruang + enjin
    s.stage(y=1020); s.photo("myvi-kabin-0", 60, 300, 960, 640, 0.0, 17, "zoom", "Ruang *luas*", "", "seat"); s.photo("myvi-meter-0", 60, 300, 960, 640, 17, None, "right", "Enjin *padu*", "", "engine", zoom=1.35); s.car("myvi-cranberry-red", 240, 800, 780, .1, "right"); s.fx("riser", 17, .3, ms=1.95)
    s = A.scene(19, "whip")                          # 4 airbag
    s.stage(y=1010); s.back("MYVI", 520, 400); s.txt("*4* BEG UDARA", 306, 140, 19, "slam"); s.txt("DARI VARIAN PALING BAWAH", 470, 58, 22, "up", cls="", snd=True)
    s.car("myvi-electric-blue", 60, 740, 940, .05, "left")
    for k, (x, y) in enumerate(((222, 570), (392, 570), (562, 570), (732, 570))): s.el(ICO("airbag", 128), x, y, 128, 128, (19, .12 + k * .14), "pop", z=6)
    s = A.scene(26, "slash")                         # harga + bulanan
    s.stage(y=1010); s.back("MYVI", 520, 400, 90); s.txt("HARGA BERMULA", 302, 60, 26, "up", ls=.12, until=29); s.odo("48,700", 376, 220, 28, dur_=1.3, until=29)
    s.txt("ANGGARAN SEBULAN", 302, 60, 29, "up", ls=.1); s.odo("541", 374, 310, 31, dur_=.95); s.swap(["myvi-ivory-white", "myvi-cranberry-red"], [0.0, 29], 40, 700, 1000)
    s = A.scene(32, "flash")                         # jiran, kawan, kau
    s.stage(y=1080, halo=(540, 940, 1000))
    for w_, y, nm, col, tk in ((32, 300, "JIRAN", CL[3], 34), (35, 530, "KAWAN", CL[0], 37)):
        i = s.el(f'<img src="{ASSET("cars", col+".webp")}" alt="" style="position:absolute;left:24px;top:26px;width:330px" /><div style="position:absolute;left:390px;top:40px;font-size:74px;font-weight:900">{nm}</div><div style="position:absolute;left:390px;top:124px;font-size:42px;font-weight:800;color:#5fd38a">dah ada</div><div id="%%k" style="position:absolute;left:800px;top:52px;width:104px;height:104px;border-radius:50%;background:#2fa35f;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="70" height="70" fill="none" stroke="#fff" stroke-width="3.4" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12l5 5 9-10"/></svg></div>', 70, y, 940, 208, w_, "left", cls="panel")
        s.ft(f"#{i}k", "scale:0,rotation:-60", "scale:1,rotation:0", .28, s.L(tk), "back.out(2.2)"); s.fx("ping", tk, .3)
    s.txt("KAU *BILA LAGI?*", 780, 120, 38, "slam", x=60, w=960); s.zoom(38, 1.05)
    s.el(f'<svg width="700" height="270" viewBox="0 0 700 270"><path d="M50 250L130 20H570L650 250Z" fill="rgba(212,168,86,.10)" stroke="#f3dca4" stroke-width="7" stroke-dasharray="34 20"/><text x="350" y="190" text-anchor="middle" font-size="150" font-weight="900" fill="#f3dca4" font-family="Montserrat">?</text></svg>', 190, 940, 700, 270, .15, "fade", snd=None)
    s = A.scene(41, "slash"); s.cta("myvi-cranberry-red", 41, 42, 43, 44, 46, f=(("GAJI BULANAN", "RM 2,___"), ("MODEL IDAMAN", "Perodua Myvi"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Jiran Dah Ada Myvi', pill='Kau Bila Lagi?', sub='Anggaran RM541 Sebulan', objs=[dict(img=K + "cars/myvi-cranberry-red_m.webp", x=50, y=735, w=990, h=500)])
