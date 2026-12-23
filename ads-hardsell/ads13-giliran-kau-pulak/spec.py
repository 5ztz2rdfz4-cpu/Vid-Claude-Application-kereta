BGM = "ads_family.mp3"
OUTRO = ("GILIRAN KAU PULAK", "#SalamAutomobile")
GOLD = ["kunci", "proton", "perodua", "percuma", "sekarang", "giliran", "senyum"]
NOTE = [(7, 19, "Gambar serahan kereta customer Salam Automobile."), (47, None, "Kelulusan tertakluk kepada bank & profil.")]
def wide(s, n, at, until=None, frm="zoom", pos="50% 60%", h=900, y=296, lab=None):
    return s.photo("del-%02d" % n, 60, y, 960, h, at, until, frm, pos=pos, exit="fade", zoom=1.12, snd=False)
def build(A):
    s = A.scene(0)                                   # HOOK
    s.stage(y=1100); wide(s, 18, 0.0, 4, pos="50% 72%", y=446, h=784); s.txt("KUNCI DAH", 236, 84, 0.0, "in", until=4); s.txt("*KAT TANGAN!*", 322, 100, 3, "slam", until=4); s.fx("shutter", .05, .7)
    wide(s, 9, 4, None, pos="50% 70%", y=446, h=784); s.txt("SENYUM SAMPAI", 236, 84, 4, "slam"); s.txt("*TELINGA!*", 322, 108, 6, "slam"); s.fx("shutter", 4, .8); s.flash(4, .9)
    s = A.scene(7, "zoom")                           # dinding gambar
    s.stage(y=1240); P_ = [(17, 40, 420, -7), (3, 380, 400, 4), (12, 720, 430, -4), (2, 60, 760, 6), (20, 400, 780, -5), (8, 730, 750, 7), (16, 220, 590, -3), (6, 560, 600, 5)]
    for k, (n, x, y, r) in enumerate(P_): s.el(f'<img src="{ASSET("img", "del-%02d.webp" % n)}" alt="" style="object-position:50% 70%" />', x, y, 320, 400, .08 + k * .26, "slam", cls="pol", rot=r, z=3 + k, snd=None); s.fx("shutter", .2 + k * .26, .75); s.shake(.28 + k * .26, 5)
    s.txt("CUSTOMER", 286, 70, 9, "up", ls=.1, z=20); s.txt("SALAM AUTOMOBILE", 1100, 88, 10, "slam", cls="box", rot=-2, z=20)
    s = A.scene(12, "whip")                          # Proton
    s.stage(y=1100); s.txt("ADA AMBIL *PROTON*", 296, 88, 12, "slam"); wide(s, 17, 0.0, (12, .5), pos="50% 74%", y=410, h=810); wide(s, 5, (12, .5), (12, 1.0), "right", pos="50% 74%", y=410, h=810); wide(s, 20, (12, 1.0), None, "left", pos="50% 74%", y=410, h=810)
    for c in (0.0, .5, 1.0): s.fx("shutter", (12, c), .8)
    s = A.scene(16, "whipl")                         # Perodua
    s.stage(y=1100); s.txt("ADA AMBIL *PERODUA*", 296, 88, 16, "slam"); wide(s, 3, 0.0, (16, .5), pos="50% 74%", y=410, h=810); wide(s, 2, (16, .5), (16, 1.0), "left", pos="50% 74%", y=410, h=810); wide(s, 8, (16, 1.0), None, "right", pos="50% 74%", y=410, h=810)
    for c in (0.0, .5, 1.0): s.fx("shutter", (16, c), .8)
    s = A.scene(20, "slash")                         # proses
    s.stage(y=1150); s.txt("DARI *A SAMPAI Z*", 292, 100, 20, "slam")
    ln = s.el('<div id="%%l" style="width:12px;height:560px;border-radius:6px;background:linear-gradient(180deg,#f7e2ad,#b9883d);transform-origin:50% 0"></div>', 152, 500, 12, 560, .05, "cut", snd=None, z=2); s.ft(f"#{ln}l", "scaleY:0", "scaleY:1", max(.6, s.L(27) - s.L(21)), s.L(21), "none")
    for k, (cue, ic, t) in enumerate(((21, "search" if "search" in IC else "check", "Semak kelayakan"), (23, "bank", "Urus bank"), (25, "key", "Serah kunci"))): s.el(f'<div style="position:absolute;left:26px;top:25px">{ICO(ic, 126)}</div><div style="position:absolute;left:186px;top:50px;font-size:70px;font-weight:900;letter-spacing:-.02em">{t}</div>', 70, 420 + k * 204, 940, 180, cue, "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short"); s.fx("ping", (cue, .2), .3)
    s.el(f'<div style="position:absolute;left:24px;top:17px;width:106px;height:106px;border-radius:30px;background:rgba(255,255,255,.16);display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 24 24" width="76" height="76" fill="none" stroke="#fff" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{IC["wa"]}</svg></div><div style="position:absolute;left:156px;top:36px;font-size:54px;font-weight:900;color:#fff">1 nombor WhatsApp je</div>', 70, 1040, 940, 140, 30, "slam", css="border-radius:36px;background:linear-gradient(180deg,#2bb866,#128a49);box-shadow:0 20px 50px rgba(20,140,70,.4)")
    s = A.scene(33, "whip")                          # tak payah
    s.stage(y=1010); s.strike("PUSING SHOWROOM", 330, 96, 33, cut=(36, .1)); s.strike("PENING DOKUMEN", 474, 96, 37, cut=(41, .05)); s.car("saga-ruby-red", 20, 680, 1030, .05, "left", sweep=1.4)
    s = A.scene(42, "flash")                         # giliran kau
    s.stage(y=1150, halo=(540, 760, 1200)); s.txt("LEPAS NI", 292, 80, 42, "up")
    e = s.el('<div style="position:absolute;left:14px;top:14px;right:14px;bottom:58px;background:linear-gradient(180deg,#2a2115,#15110a);display:flex;align-items:center;justify-content:center"><svg viewBox="0 0 200 220" width="330" height="363"><circle cx="100" cy="66" r="46" fill="none" stroke="#f3dca4" stroke-width="7" stroke-dasharray="16 11"/><path d="M20 214c0-62 34-90 80-90s80 28 80 90" fill="none" stroke="#f3dca4" stroke-width="7" stroke-dasharray="16 11"/><text x="100" y="90" text-anchor="middle" font-family="Montserrat" font-weight="900" font-size="66" fill="#f7e2ad">?</text></svg></div>', 290, 410, 500, 600, 42, "slam", cls="pol", rot=-4, z=3); s.fx("shutter", (42, .2), .8)
    s.txt("GILIRAN KAU PULAK!", 1040, 112, 44, "slam", cls="box", rot=-3, z=9); s.burst(540, 720, 44, 560); s.zoom(44, 1.05)
    s = A.scene(47, "slash"); s.cta("saga-marine-blue", 47, 48, 49, 50, 52, kicker="NAK SENYUM MACAM NI?")
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Giliran Kau Pulak!', pill='Kunci Kat Tangan', sub='Customer Salam Automobile', objs=[dict(img=K + "img/del-18.webp", x=235, y=690, w=620, h=600, style="height:640px;object-fit:cover;object-position:50% 74%;border:14px solid #fff;border-radius:14px;transform:rotate(-3deg);box-shadow:0 24px 50px rgba(0,8,35,.6)")])
