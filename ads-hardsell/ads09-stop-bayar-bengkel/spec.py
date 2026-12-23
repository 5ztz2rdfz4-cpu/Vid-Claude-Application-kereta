BGM = "ads_tense.mp3"
OUTRO = ("TRADE-IN KERETA LAMA", "#SalamAutomobile")
GOLD = ["deposit", "trade-in", "nilai", "percuma", "sekarang"]
RED = ["rosak", "bengkel", "aircond", "absorber", "gearbox"]
NOTE = [(0, 8, "Contoh anggaran kos bengkel. Harga sebenar ikut model & kerosakan."), (9, 19, "Contoh: deposit 10% Proton Saga 1.5 Standard = RM4,037. Tertakluk kepada bank & profil."), (20, None, "Nilai trade-in ikut keadaan kereta & baki pinjaman.")]
def build(A):
    s = A.scene(0)                                   # HOOK: resit keluar dari mesin
    s.stage(y=1120, tone="red", halo=(540, 620, 1150)); s.txt("RESIT *BENGKEL*", 262, 84, 0.0, "in")
    s.el('<div style="position:absolute;left:36px;right:36px;top:34px;height:14px;border-radius:8px;background:#000"></div>', 90, 362, 900, 84, 0.0, "cut", snd=None, z=6, css="border-radius:26px;background:linear-gradient(180deg,#3a3a42,#17171b);border:2px solid rgba(255,255,255,.18)")
    row = lambda n, ic, l, p: f'<div id="%%r{n}" style="position:absolute;left:44px;right:44px;top:{70+n*196}px;height:176px;border-bottom:5px dashed #b9ae97"><div style="position:absolute;left:0;top:34px;width:104px;height:104px;border-radius:22px;background:#d1203a;display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="70" height="70" fill="none" stroke="#fff" stroke-width="2.1" stroke-linecap="round" stroke-linejoin="round">{ic}</svg></div><div style="position:absolute;left:132px;top:58px;font-size:54px;font-weight:900">{l}</div><div style="position:absolute;right:0;top:52px;font-size:64px;font-weight:900;color:#c2182f">{p}</div></div>'
    AC = '<rect x="2" y="5" width="20" height="8" rx="2"/><path d="M6 10h12M7 16c-1 2 1 2 0 4M12 16c-1 2 1 2 0 4M17 16c-1 2 1 2 0 4"/>'; AB = '<path d="M12 2v3M12 19v3M7 5h10M7 19h10M7 8l10 3-10 3 10 3"/>'
    w = s.el('<div id="%%p" class="rcp" style="position:absolute;left:0;top:0;width:820px;height:800px">' + row(0, AC, "Aircond", "RM800") + row(1, AB, "Absorber", "RM1,200") + row(2, IC["gear"], "Gearbox", "RM2,500") + '<div style="position:absolute;left:44px;top:682px;font-size:58px;font-weight:900;color:#1c1a17">JUMLAH</div><div style="position:absolute;right:44px;top:676px;font-size:66px;font-weight:900;color:#c2182f">RM????</div></div>', 130, 404, 820, 800, 0.0, "cut", snd=None, css="overflow:hidden", z=5)
    CL = lambda h: f'clipPath:"inset(0px 0px {800-h}px 0px)"'
    s.add(f'tl.set("#{w}p",{{{CL(60)}}},0);')
    for k, (c, h) in enumerate(((0.0, 262), (3, 458), (5, 654))): s.add(f'tl.to("#{w}p",{{{CL(h)},duration:.5,ease:"steps(9)"}},{s.L(c)});'); s.fx("printer", c, .55)
    s.add(f'tl.to("#{w}p",{{{CL(800)},duration:.3,ease:"steps(6)"}},{s.D-1.0:.3f});'); s.fx("printer", s.D - 1.0, .5)
    for k, (c, m) in enumerate(((2, 0), (4, 1), (6, 2))): s.add(f'tl.fromTo("#{w}r{m} div:last-child",{{scale:1}},{{scale:1.25,duration:.1,yoyo:true,repeat:1,transformOrigin:"100% 50%",immediateRender:false}},{s.L(c)});'); s.fx("impact-bass-1", c, .45); s.shake(c, 9); s.flash(c, .18)
    s = A.scene(7, "zoom")                           # jumlah
    s.stage(y=1080, tone="red", halo=(540, 640, 1200)); s.back("RM RM RM", 700, 300); s.txt("JUMLAH?", 330, 140, 7, "slam"); s.odo("4,500", 520, 300, 8, dur_=1.1, cls="r-text"); s.txt("LESAP KAT BENGKEL", 900, 80, (8, .75), "slam", cls="rbox", rot=-3); s.zoom((8, 1.1), 1.05)
    s = A.scene(9, "slash")                          # jadi deposit
    s.stage(y=1030); s.back("DEPOSIT", 560, 260); s.txt("TAHU TAK?", 330, 160, 9, "slam", until=11); s.txt("RM4,500 TU BOLEH JADI", 306, 72, 11, "up"); s.txt("*DEPOSIT*", 396, 176, 17, "slam"); s.txt("KERETA BARU", 584, 96, 18, "slam", cls="box", rot=-3); s.car("saga-ruby-red", 20, 700, 1040, .1, "left", sweep=3.6, dark=17); s.pill("Deposit Saga: RM4,037", 250, 1140, (18, .3), "check", frm="up", size=40)
    s = A.scene(20, "whip")                          # kereta lama ada nilai
    s.stage(y=1010); s.txt("KERETA LAMA KAU", 304, 92, 20, "up", until=27); s.txt("MASIH ADA *NILAI*", 420, 104, 24, "slam", until=27)
    o = s.car("myvi-granite-grey", 90, 640, 900, .05, "left", sweep=None, until=27, exit="left"); s.add(f'tl.set("#{o} img",{{filter:"grayscale(1) brightness(.62) sepia(.25)"}},0);')
    s.el('<div style="position:absolute;left:26px;top:50%;margin-top:-13px;width:26px;height:26px;border-radius:50%;background:#0d0b08"></div><span style="margin-left:36px">RM?</span>', 660, 600, 300, 130, 26, "pop", until=27, rot=9, z=7, css="border-radius:26px;background:linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d);color:#1b1407;font-size:76px;font-weight:900;display:flex;align-items:center;justify-content:center", snd="cash")
    s.txt("*TRADE-IN*", 300, 160, 27, "slam"); s.txt("TERUS JADI *DEPOSIT*", 484, 84, 28, "up"); s.car("saga-marine-blue", 20, 660, 1040, (27, .12), "left", sweep=.9); s.zoom(30, 1.04)
    s = A.scene(31, "flash")                         # punch
    s.stage(y=1010); s.strike("BAYAR BENGKEL", 316, 104, 31, cut=(33, .1)); s.txt("BAYAR KERETA", 456, 104, 34, "slam"); s.txt("SENDIRI", 582, 130, 37, "slam", cls="box", rot=-3); s.car("saga-ruby-red", 20, 730, 1000, .1, "left", sweep=1.6)
    s = A.scene(38, "slash"); s.cta("saga-marine-blue", 38, 39, 40, 41, 44, kicker="KERETA LAMA KAU BERAPA?", form="Semak nilai trade-in", f=(("KERETA SEKARANG", "Model & tahun"), ("NAK TUKAR KE", "Saga / Bezza / Myvi"), ("NO. WHATSAPP", "01_-___ ____")), btn="SEMAK TRADE-IN")
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='RM4,500 Kat Bengkel?', pill='Jadikan Deposit!', sub='Trade-In Kereta Lama Kau', objs=[dict(img=K + "cars/saga-ruby-red_m.webp", x=50, y=735, w=990, h=500)])
