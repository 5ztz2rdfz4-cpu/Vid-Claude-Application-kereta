exec(open("/home/user/Vid-Claude-Application-kereta/_kit/raya.py").read())
BGM = "ads_family.mp3"
OUTRO = ("MAK, KAMI BALIK RAYA NI", "#SalamAutomobile")
GOLD = ["raya", "balik.", "baru", "sekarang", "percuma", "rm378", "rm430", "rm692", "axia", "bezza", "alza"]
RED = ["uzur", "jangan"]
NOTE = [(25, None, "Anggaran bulanan Axia G, Bezza 1.0 G (auto), Alza X: deposit 10%, 9 tahun, termasuk insurans. Tertakluk kepada bank & profil.")]
def chat(s, y=430, h=700, at=0.0, fx="up"):          # tetingkap chat dengan mak
    return s.el('<div style="position:absolute;left:0;right:0;top:0;height:128px;background:#1f2c33;border-radius:44px 44px 0 0"></div><div style="position:absolute;left:34px;top:20px;width:88px;height:88px;border-radius:50%;background:linear-gradient(180deg,#f7e2ad,#b9883d);display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="58" height="58" fill="#1b1407"><path d="M12 2.500c-4.600 0-7 3.200-7 7.500 0 3.400.2 6.500-1.500 9.500h17c-1.700-3-1.500-6.100-1.500-9.500 0-4.300-2.400-7.500-7-7.500z"/><ellipse cx="12" cy="9.500" rx="3.700" ry="4.300" fill="#f7e2ad"/></svg></div><div style="position:absolute;left:146px;top:20px;font-size:46px;font-weight:900;color:#fff">Mak</div><div style="position:absolute;left:147px;top:76px;font-size:28px;font-weight:700;color:#8fd6a8">online</div>', 90, y, 900, h, at, fx, css="border-radius:44px;background:#0b141a;border:3px solid rgba(212,168,86,.55);box-shadow:0 34px 80px rgba(0,0,0,.65)", snd=None, z=3)
def bub(s, text, y, at, me=False, big=54, extra="", h=None, w=None, until=None):
    c = "#005c4b" if me else "#202c33"; side = "right:0" if me else "left:0"; r = "34px 34px 8px 34px" if me else "34px 34px 34px 8px"
    s.fx("ping" if not me else "pop", at, .4)
    return s.el(f'<div style="position:absolute;{side};top:0;padding:24px 34px 26px;border-radius:{r};background:{c};font-size:{big}px;font-weight:800;color:#fff;white-space:nowrap;line-height:1.15;box-shadow:0 14px 30px rgba(0,0,0,.45)">{text}{extra}</div>', 126, y, 828, h or 120, at, "pop", snd=None, z=5, until=until, css=f"transform-origin:{'100%' if me else '0%'} 100%")
def dots(s, y, at, until, me=False):
    side = "right:0" if me else "left:0"; i = s.el(f'<div style="position:absolute;{side};top:0;width:150px;height:84px;border-radius:34px;background:{"#005c4b" if me else "#202c33"};display:flex;align-items:center;justify-content:center;gap:14px">' + '<div class="dt" style="width:18px;height:18px;border-radius:50%;background:#cfd8dc"></div>' * 3 + '</div>', 126, y, 828, 84, at, "fade", snd=None, z=5, until=until, d=.12)
    s.add(f'tl.fromTo("#{i} .dt",{{y:0}},{{y:-14,duration:.16,yoyo:true,repeat:7,stagger:.09,ease:"sine.inOut"}},{s.L(at):.3f});')
def build(A):
    s = A.scene(0)                                   # HOOK: mesej mak
    s.stage(y=1170, halo=(540, 560, 1200)); ketupat(s, ((40, 40, 108, 0), (930, 60, 112, 0)))
    s.txt("*MAK* TANYA...", 268, 122, 0.0, "in"); chat(s, at=0.0, fx="cut"); s.el('<div style="display:inline-block;padding:14px 30px;border-radius:999px;background:#3a1620;border:2px solid rgba(255,90,110,.55);font-size:34px;font-weight:800;color:#ff8a97">3 panggilan tak dijawab: Mak</div>', 126, 584, 828, 80, 0.0, "cut", snd=None, z=5, css="text-align:center"); dots(s, 696, .1, (2, -.05)); bub(s, "Raya ni, balik tak?", 696, 2, big=66)
    dots(s, 880, (6, -.1), (8, -.02), me=True); bub(s, "Tengok dulu, mak...", 880, 8, me=True, big=60); s.fx("impact-bass-1", .05, .4)
    s = A.scene(10, "slash")                         # kereta uzur
    s.stage(y=1060, tone="red"); s.txt("SEBAB KERETA", 292, 96, 10, "slam"); s.txt("DAH !UZUR!", 402, 170, 13, "slam")
    c = s.car("myvi-granite-grey", 80, 650, 920, .05, "left", sweep=None); s.add(f'tl.set("#{c} img",{{filter:"grayscale(1) brightness(.62) contrast(.95)"}},0);tl.fromTo("#{c} img",{{rotation:-.7}},{{rotation:.7,duration:.07,yoyo:true,repeat:22,ease:"none"}},.55);')
    for k in range(7):
        q = s.el("", 730 + k % 3 * 40, 660, 150, 150, 0.0, "cut", snd=None, z=4, css="border-radius:50%;background:radial-gradient(closest-side,rgba(215,215,222,.62),rgba(180,180,190,0))"); s.add(f'tl.fromTo("#{q}",{{x:0,y:60,scale:.3,opacity:0}},{{x:{-40+k*14},y:{-190-k*12},scale:2.1,opacity:0,keyframes:{{opacity:[0,.9,0]}},duration:.95,ease:"power1.out"}},{.5+k*.16:.2f});')
    for k, (ic, x) in enumerate((("warn", 150), ("engine", 465), ("wrench", 780))): s.el(ICO(ic, 150, "background:linear-gradient(180deg,#ff7a8a,#c81d36 60%,#8f0f22);box-shadow:0 12px 34px rgba(255,60,85,.4)"), x, 1080, 150, 150, (12, k * .14), "pop", z=6)
    s.fx("wrong", 14, .4); s.shake((14, .1), 14)
    s = A.scene(15, "flash")                         # jawab lain
    s.stage(y=1190, halo=(540, 600, 1250)); ketupat(s, ((800, 24, 90, 1), (930, 74, 104, 1))); s.txt("KALI NI, *JAWAB LAIN*", 284, 88, 15, "slam", until=22); s.txt("*KERETA BARU!*", 274, 112, 22, "slam"); chat(s, 410, 800, at=0.0, fx="up")
    bub(s, "Raya ni, balik tak?", 560, .1, big=46); dots(s, 676, (17, 0), (19, -.03), me=True); bub(s, "Mak, kami balik!", 676, 19, me=True, big=66)
    car = asset_img = ASSET("cars", "saga-marine-blue_m.webp")
    s.el(f'<div style="position:absolute;right:0;top:0;width:560px;height:296px;border-radius:34px 34px 8px 34px;background:#005c4b;padding:12px;box-shadow:0 14px 30px rgba(0,0,0,.45)"><div style="width:536px;height:272px;border-radius:26px;background:radial-gradient(400px 260px at 50% 40%,#5a4420,#15110c);display:flex;align-items:center;justify-content:center;overflow:hidden"><img src="{car}" alt="" style="width:500px" /></div></div>', 126, 814, 828, 296, 22, "pop", snd="pop", z=6, css="transform-origin:100% 100%")
    bub(s, "Alhamdulillah!", 1106, (24, .02), big=42); bunga_api(s, ((250, 420, (22, .2)), (860, 460, (24, .1))))
    def pick(cue, tr, who, name, cn, car_, num, pp, c_name, c_num, side, x=60, y=690, w=960, c_seb=None, extra=None):
        s = A.scene(cue, tr); s.stage(y=1040, speed=1.7); s.back(cn, 560, 400); s.txt(who, 278, 80, cue, "slam", cls="dbox", rot=-2, until=c_num if extra else None)
        s.txt(f"{name} *{cn}*", 392, 100, c_name, "slam", until=c_num if extra else None)
        s.car(car_, x, y, w, .05, side)
        return s
    s = pick(25, "whip", "BUJANG?", "AMBIL", "AXIA", "axia-lava-red", "378", None, 26, 28, "left"); s.odo("378", 500, 190, 28, dur_=.8, suf="sebulan")
    s = pick(30, "whipl", "BARU KAHWIN?", "PERODUA", "BEZZA", "bezza-ocean-blue", "430", None, 32, 33, "right"); s.odo("430", 500, 190, 33, dur_=.6, suf="sebulan")
    s = pick(34, "whip", "ANAK DAH RAMAI?", "PERODUA", "ALZA", "alza-ivory-white", "692", None, 37, 41, "left", x=50, y=668, w=980); s.txt("*7* TEMPAT DUDUK", 516, 88, 38, "slam", until=(41, -.02)); s.odo("692", 500, 190, 41, dur_=.7, suf="sebulan")
    s = A.scene(42, "flash")                         # masih sempat
    kampung(s, sun=(690, 520), speed=.8, night=True); ketupat(s, ((800, 30, 92, 1), (930, 84, 108, 1))); pelita(s, 1076)
    s.txt("MASIH *SEMPAT*", 296, 112, 42, "slam", until=46); s.txt("SEBELUM RAYA", 412, 104, 44, "slam", cls="box", rot=-3, until=46); s.txt("JANGAN TUNGGU", 296, 104, 47, "slam"); s.txt("MINGGU AKHIR!", 408, 118, 49, "slam", cls="rbox", rot=-3)
    s.car("alza-garnet-red", 40, 660, 1000, .05, "left", z=4); bunga_api(s, ((220, 420, (43, .1)), (850, 460, (45, .1))))
    s = A.scene(51, "slash"); s.cta("bezza-ocean-blue", 51, 52, 53, 54, 56, kicker="BALIK RAYA NAIK KERETA BARU", f=(("GAJI BULANAN", "RM 2,___"), ("MODEL IDAMAN", "Axia / Bezza / Alza"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Mak Tanya: Balik Tak?', pill='Mak, Kami Balik!', sub='Raya Ni Naik Kereta Baru', objs=[dict(img=K + "cars/alza-ivory-white_m.webp", x=50, y=715, w=990, h=520)])
