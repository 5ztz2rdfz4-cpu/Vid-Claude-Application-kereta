exec(open("/home/user/Vid-Claude-Application-kereta/_kit/raya.py").read())
BGM = "ads_drive.mp3"
OUTRO = ("RAYA NANTI, NAIK KERETA BARU", "#SalamAutomobile")
GOLD = ["raya", "baru", "sekarang", "percuma", "rm378", "rm430", "rm436", "axia", "bezza", "saga"]
RED = ["semput", "habis", "lambat"]
NOTE = [(29, 44, "Tempoh sebenar ikut bank, stok & pendaftaran."), (45, None, "Axia G, Bezza 1.0 G (auto), Saga 1.5 Standard: deposit 10%, 9 tahun, termasuk insurans. Tertakluk kepada bank & profil.")]
BUS = '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="13" rx="2.500"/><path d="M3 11h18M12 4v7"/><circle cx="7.500" cy="18.500" r="1.800"/><circle cx="16.500" cy="18.500" r="1.800"/></svg>'
KTP = lambda w: '<svg viewBox="-60 -80 120 160" width="%d"><path d="M0 50l-14 26M0 50v28M0 50l14 26" stroke="#5f9a2f" stroke-width="6" fill="none"/><g transform="rotate(45)"><rect x="-40" y="-40" width="80" height="80" rx="7" fill="#5f9a2f"/><g fill="#b9e06a"><rect x="-40" y="-40" width="20" height="20"/><rect x="0" y="-40" width="20" height="20"/><rect x="-20" y="-20" width="20" height="20"/><rect x="20" y="-20" width="20" height="20"/><rect x="-40" y="0" width="20" height="20"/><rect x="0" y="0" width="20" height="20"/><rect x="-20" y="20" width="20" height="20"/><rect x="20" y="20" width="20" height="20"/></g></g></svg>' % w
def build(A):
    s = A.scene(0)                                   # HOOK: jalan kampung waktu senja
    kampung(s, speed=1.5); ketupat(s, ((44, 50, 112, 0), (920, 66, 116, 0)))
    s.txt("*RAYA* NANTI", 268, 128, 0.0, "in"); s.txt("BALIK KAMPUNG", 408, 112, 3, "slam"); s.txt("NAIK APA?", 548, 156, 5, "slam", cls="rbox", rot=-3)
    c = s.car("saga-snow-white", 110, 800, 860, .05, "left", sweep=None, dark=30.0); s.add(f'tl.fromTo("#{c} img",{{y:0}},{{y:-7,duration:.15,yoyo:true,repeat:17,ease:"sine.inOut"}},.5);'); s.txt("?", 850, 250, (5, .1), "pop", z=6); s.fx("impact-bass-2", .05, .5)
    s = A.scene(7, "whip")                           # tiga pilihan, semua pangkah
    s.stage(y=1150, tone="red"); s.txt("BALIK NAIK !APA!?", 292, 88, .0, "in")
    for k, (cue, x_, ic, t, sb) in enumerate(((7, 10, ICO("wrench", 176), "Kereta lama", "semput tengah highway"), (11, 14, f'<div class="ic" style="width:176px;height:176px">{BUS}</div>', "Tiket bas", "dah habis"), (16, 18, ICO("family", 176), "Tumpang orang", "balik ikut jadual dia"))):
        s.el(f'<div style="position:absolute;left:32px;top:30px">{ic}</div><div style="position:absolute;left:240px;top:58px;font-size:58px;font-weight:900;letter-spacing:-.02em;white-space:nowrap">{t}</div><div style="position:absolute;left:242px;top:138px;font-size:38px;font-weight:700;color:#c9c9d0;white-space:nowrap">{sb}</div>', 70, 430 + k * 258, 940, 236, (cue, .02), "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short")
        s.el('<svg viewBox="0 0 24 24" width="150" height="150" fill="none" stroke="#ff5a6e" stroke-width="4.600" stroke-linecap="round"><path d="M5 5l14 14M19 5L5 19"/></svg>', 846, 473 + k * 258, 150, 150, (x_, .08), "slam", z=8); s.fx("wrong", (x_, .1), .34); s.shake((x_, .2), 8)
    s = A.scene(19, "slash")                         # kalendar: minggu akhir berebut
    s.stage(y=1170, tone="red"); s.txt("RAMAI MULA CARI", 288, 100, 19, "slam", until=24); s.txt("!SEMINGGU! SEBELUM RAYA", 288, 88, 24, "slam")
    cl = "".join(f'<div class="d w{r}" style="position:absolute;left:{30+c*126}px;top:{122+r*132}px;width:114px;height:118px;border-radius:18px;background:{"#f3ead6" if r < 3 else "#f7c9cf"};display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:900;color:#17171b">{KTP(78) if (r, c) == (3, 6) else 28 - (r * 7 + c) - 1}</div>' for r in range(4) for c in range(7))
    p = s.el(f'<div style="position:absolute;left:0;right:0;top:0;height:96px;border-radius:30px 30px 0 0;background:linear-gradient(180deg,#e0b766,#b9883d)"></div><div style="position:absolute;left:0;right:0;top:22px;text-align:center;font-size:44px;font-weight:900;color:#1b1407;letter-spacing:.06em">BERAPA HARI LAGI NAK RAYA?</div>{cl}<div id="%%b" style="position:absolute;left:18px;top:510px;width:894px;height:140px;border:8px solid #ff3d55;border-radius:26px;box-shadow:0 0 40px rgba(255,61,85,.6)"></div>', 75, 420, 930, 668, .05, "up", css="border-radius:30px;background:#fffdf7;box-shadow:0 30px 70px rgba(0,0,0,.6)")
    s.add(f'tl.fromTo("#{p} .d",{{scale:.4,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"back.out(1.6)",stagger:.025}},.2);tl.fromTo("#{p}b",{{scale:1.5,opacity:0}},{{scale:1,opacity:1,duration:.22,ease:"power4.in"}},{s.L((24, .1)):.3f});tl.to("#{p} .w3",{{backgroundColor:"#ff6a7b",duration:.2}},{s.L((24, .3)):.3f});')
    s.stamp("DAH LAMBAT!", 110, 640, 124, 27, rot=-9, z=20); s.fx("wrong", 27, .4); s.zoom(27, 1.05)
    s = A.scene(29, "slash")                         # sebab: semua makan masa
    s.stage(y=1150); s.txt("KENAPA KENA *AWAL*?", 292, 88, .0, "in")
    for k, (cue, ic, t, sb) in enumerate(((29, "bank", "Loan kena *proses*", "bank semak dokumen dulu"), (32, "doc", "Kereta kena *daftar*", "nombor plat, insurans, road tax"), (35, "clock", "Semua makan *masa*", "minggu raya lagi sesak"))):
        g = t.replace("*", "|").split("|"); i = s.el(f'<div style="position:absolute;left:32px;top:30px" class="ici">{ICO(ic, 176)}</div><div style="position:absolute;left:240px;top:52px;font-size:62px;font-weight:900;letter-spacing:-.02em;white-space:nowrap">{g[0]}<span class="g-text">{g[1]}</span></div><div style="position:absolute;left:242px;top:138px;font-size:37px;font-weight:700;color:#c9c9d0;white-space:nowrap">{sb}</div>', 70, 430 + k * 258, 940, 236, (cue, .02), "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short"); s.fx("ping", (cue, .22), .26)
    s = A.scene(38, "flash")                         # raya dengan kereta baru
    kampung(s, sun=(690, 520), speed=.9, night=True); ketupat(s, ((800, 30, 92, 1), (930, 84, 108, 1))); pelita(s, 1076)
    s.txt("NAK RAYA DENGAN", 292, 78, .0, "in", x=150, w=780); s.txt("*KERETA BARU?*", 392, 140, 41, "slam"); s.car("saga-marine-blue", 30, 690, 1020, .1, "left", z=4); s.txt("MULA SEKARANG!", 560, 112, 43, "slam", cls="box", rot=-3, z=6)
    bunga_api(s, ((230, 380, (41, .2)), (860, 420, (43, .1)), (540, 330, (44, .1))))
    s = A.scene(45, "whip")                          # tiga harga laju
    s.stage(y=1010, speed=1.6); s.back("AXIA", 520, 420); s.txt("PERODUA *AXIA*", 292, 96, 45, "slam"); s.odo("378", 420, 210, 46, dur_=.8); s.txt("SEBULAN", 640, 64, (48, -.1), "up", ls=.2); s.car("axia-lava-red", 40, 690, 1000, .05, "left")
    s = A.scene(49, "whipl"); s.stage(y=1010, speed=1.6); s.back("BEZZA", 520, 400); s.txt("PERODUA *BEZZA*", 292, 96, 49, "slam"); s.odo("430", 420, 210, 50, dur_=.6); s.txt("SEBULAN", 640, 64, (50, .7), "up", ls=.2); s.car("bezza-ocean-blue", 40, 710, 1000, .05, "right")
    s = A.scene(51, "whip"); s.stage(y=1010, speed=1.6); s.back("SAGA", 520, 420); s.txt("PROTON *SAGA*", 292, 96, 51, "slam"); s.odo("436", 420, 210, 52, dur_=.6); s.txt("SEBULAN", 640, 64, (52, .8), "up", ls=.2); s.car("saga-ruby-red", 40, 710, 1000, .05, "left")
    s = A.scene(53, "slash"); s.cta("saga-ruby-red", 53, 54, 55, 56, 58, kicker="SEMPAT LAGI SEBELUM RAYA", f=(("GAJI BULANAN", "RM 2,___"), ("MODEL IDAMAN", "Axia / Bezza / Saga"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Raya Nanti Naik Apa?', pill='Mula Dari Sekarang!', sub='Jangan Tunggu Minggu Akhir', objs=[dict(img=K + "cars/saga-ruby-red_m.webp", x=50, y=735, w=990, h=500)])
