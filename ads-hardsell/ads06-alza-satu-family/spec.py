BGM = "ads_family.mp3"
OUTRO = ("PERODUA ALZA", "#SalamAutomobile")
GOLD = ["alza", "tujuh", "enam", "selesa", "tenang", "percuma", "sekarang"]
RED = ["himpit"]
NOTE = [(26, 33, "6 beg udara dan brek automatik (Perodua A.S.A.) ada pada semua varian Alza."), (34, None, "Alza X. Harga OTR tanpa insurans. Anggaran: deposit 10%, 9 tahun, termasuk insurans. Tertakluk kepada bank & profil.")]
def man(h, c1="#f7e2ad", c2="#b9883d"): return f'<svg viewBox="0 0 100 220" height="{h}" width="{h*100/220:.0f}" style="display:block"><defs><linearGradient id="%%g{h}" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient></defs><g fill="url(#%%g{h})"><circle cx="50" cy="30" r="26"/><path d="M14 98c0-24 16-34 36-34s36 10 36 34v52c0 9-12 9-12 0v60c0 8-20 8-20 0v-46h-8v46c0 8-20 8-20 0v-60c0 9-12 9-12 0z"/></g></svg>'
KET = '<svg viewBox="0 0 160 260" width="{w}"><path d="M80 0V60M80 190l-20 60M80 190v66M80 190l20 60" stroke="#8bbf4a" stroke-width="7" fill="none"/><g transform="translate(80 125) rotate(45)"><rect x="-52" y="-52" width="104" height="104" rx="8" fill="#5f9a2f"/><g fill="#a8d25a"><rect x="-52" y="-52" width="26" height="26"/><rect x="0" y="-52" width="26" height="26"/><rect x="-26" y="-26" width="26" height="26"/><rect x="26" y="-26" width="26" height="26"/><rect x="-52" y="0" width="26" height="26"/><rect x="0" y="0" width="26" height="26"/><rect x="-26" y="26" width="26" height="26"/><rect x="26" y="26" width="26" height="26"/></g></g></svg>'
def build(A):
    s = A.scene(0)                                   # HOOK: himpit
    s.stage(y=1020, tone="red"); s.txt("ANAK DAH *TIGA*", 300, 124, 0.0, "in", until=3)
    ps = [(150, 330, .0, "#fff", "#b9b9c2"), (318, 300, .0, "#fff", "#b9b9c2"), (490, 230, .35, "#f7e2ad", "#b9883d"), (630, 200, .6, "#f7e2ad", "#b9883d"), (760, 170, .85, "#f7e2ad", "#b9883d")]
    ids = [s.el(man(h, a, b), x, 820 - h, at=max(.0, t), fx="pop" if t else "cut", snd="pop" if t else None, z=4) for x, h, t, a, b in ps]
    s.txt("MASIH *HIMPIT*", 300, 124, 3, "slam"); s.txt("DALAM KERETA KECIL?", 440, 76, 6, "up"); s.car("axia-ivory-white", 190, 800, 700, 3, "left", sweep=None, dark=9.0, z=5)
    for k, i in enumerate(ids): s.to("#" + i, f"x:{[190, 130, 60, -10, -60][k]},y:{[70, 66, 60, 56, 50][k]},scale:.72", .35, s.L(5), "back.in(1.4)")
    for k in range(5): s.shake((5, .4 + k * .22), 9)
    s.fx("impact-bass-2", (5, .3), .45)
    s = A.scene(9, "whip")                           # raya, konvoi
    s.stage(y=960, speed=2.4)
    for k, (x, w) in enumerate(((70, 120), (860, 140))):
        i = s.el(KET.format(w=w), x, 250, at=.05, fx="down", snd=None, z=3); s.add(f'tl.fromTo("#{i} svg",{{rotation:-9,transformOrigin:"50% 0%"}},{{rotation:9,duration:.8,yoyo:true,repeat:4,ease:"sine.inOut"}},{k*.2});')
    s.txt("*RAYA* NANTI", 320, 110, 9, "slam", x=200, w=680); s.txt("TAKKAN KONVOI", 520, 96, 11, "up"); s.txt("2 KERETA?", 624, 150, 14, "slam", cls="rbox", rot=-3)
    a = s.car("saga-snow-white", -30, 880, 540, .1, "left", sweep=None, dark=9.0); b = s.car("axia-ivory-white", 540, 850, 560, .35, "left", sweep=None, dark=9.0)
    for k, i in enumerate((a, b)): s.add(f'tl.fromTo("#{i} img",{{y:0}},{{y:-7,duration:.16,yoyo:true,repeat:15,ease:"sine.inOut"}},{k*.05});')
    s = A.scene(16, "slash")                         # ALZA
    s.stage(y=1010, speed=1.6); s.back("ALZA", 520, 420); s.txt("PERODUA", 300, 62, 17, "up", ls=.3); s.txt("*ALZA*", 366, 200, 18, "slam"); s.car("alza-ivory-white", 0, 620, 1060, .05, "left"); s.zoom(18, 1.05)
    s = A.scene(19, "zoom")                          # 7 tempat duduk
    s.stage(y=1080); s.txt("*7* TEMPAT DUDUK", 300, 120, 19, "slam", until=22)
    pn = s.el("", 210, 450, 660, 740, .05, "pop", cls="panel", css="border-radius:120px 120px 60px 60px"); st = []
    for r, (n, y) in enumerate(((2, 500), (3, 730), (2, 960))):
        for c in range(n): st.append((540 - (n * 180 - 20) / 2 + c * 180, y))
    for k, (x, y) in enumerate(st): s.el('<div style="position:absolute;left:22px;top:0;width:116px;height:52px;border-radius:24px;background:linear-gradient(180deg,#fff3cf,#e0b766)"></div><div style="position:absolute;left:6px;top:44px;width:148px;height:142px;border-radius:26px;background:linear-gradient(180deg,#f7e2ad,#b9883d);display:flex;align-items:center;justify-content:center;font-size:84px;font-weight:900;color:#1b1407">' + str(k + 1) + '</div>', x, y, 160, 190, (19, .1 + k * .13), "pop", z=6)
    s.txt("1 FAMILY", 310, 80, 22, "slam", x=60, w=460); s.txt("*1 KERETA*", 310, 80, 24, "slam", x=545, w=470)
    s = A.scene(26, "slash")                         # selamat
    s.stage(y=1020); s.photo("alza-kabin-0", 60, 300, 960, 620, 0.0, 29, "zoom", "*6* beg udara", "", "airbag"); s.photo("alza-dash-0", 60, 300, 960, 620, 29, None, "right", "Brek *automatik*", "", "brake"); s.car("alza-garnet-red", 250, 760, 780, .1, "right"); s.stamp("SEMUA VARIAN ADA", 100, 560, 74, 31, rot=-6, color="#5fd38a")
    s = A.scene(34, "whip")                          # harga
    s.stage(y=1010); s.back("ALZA", 520, 420, 90); s.txt("HARGA BERMULA", 302, 60, 34, "up", ls=.12, until=37); s.odo("65,200", 376, 220, 36, dur_=1.3, until=37); s.txt("ANGGARAN SEBULAN", 302, 60, 37, "up", ls=.1); s.odo("692", 374, 300, 39, dur_=.95); s.swap(["alza-vintage-brown", "alza-ivory-white"], [0.0, 37], 50, 680, 980)
    s = A.scene(40, "flash")                         # emosi
    s.stage(y=1010, halo=(540, 700, 1150)); s.txt("ANAK *SELESA*", 306, 130, 40, "left"); s.txt("KAU *TENANG*", 450, 130, 42, "right"); s.car("alza-garnet-red", 30, 640, 1010, .1, "up", sweep=.9)
    s = A.scene(45, "slash"); s.cta("alza-ivory-white", 45, 46, 47, 48, 50, f=(("GAJI BULANAN", "RM _,___"), ("MODEL IDAMAN", "Perodua Alza"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Anak Dah Tiga?', pill='Alza 7 Seater!', sub='Anggaran RM692 Sebulan', objs=[dict(img=K + "cars/alza-ivory-white_m.webp", x=50, y=735, w=990, h=500)])
