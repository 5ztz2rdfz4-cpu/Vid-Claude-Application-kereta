BGM = "ads_punchy.mp3"
OUTRO = ("PERODUA BEZZA", "#SalamAutomobile")
GOLD = ["bezza", "auto", "percuma", "sekarang", "kereta"]
RED = ["habis"]
NOTE = [(11, None, "Bezza 1.0 G (auto): anggaran RM430 sebulan ÷ 30 hari. Deposit 10%, 9 tahun,|termasuk insurans. Tertakluk kepada bank & profil.")]
CUP = '''<svg viewBox="0 0 300 300" width="{w}" height="{w}"><defs><linearGradient id="%%c" x1="0" x2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#cfc6b6"/></linearGradient></defs><ellipse cx="140" cy="262" rx="120" ry="18" fill="#d9cfbd"/><path d="M58 110h164v70c0 48-34 76-82 76s-82-28-82-76z" fill="url(#%%c)"/><path d="M222 126c50-8 58 70-6 72" fill="none" stroke="#e9e1d2" stroke-width="16"/><ellipse cx="140" cy="110" rx="82" ry="18" fill="#efe7d8"/><ellipse cx="140" cy="112" rx="70" ry="13" fill="#5b3114"/><path d="M96 158h88v46H96z" fill="#8f1424"/><path d="M112 182h56" stroke="#f3dca4" stroke-width="8"/><g stroke="#f3dca4" stroke-width="8" fill="none" stroke-linecap="round" opacity=".85"><path id="%%s1" d="M108 84c-14-20 14-26 0-50"/><path id="%%s2" d="M142 78c-14-20 14-26 0-50"/><path id="%%s3" d="M176 84c-14-20 14-26 0-50"/></g></svg>'''
NL = '''<svg viewBox="0 0 300 300" width="{w}" height="{w}"><path d="M20 196L150 60l130 136-40 66H60z" fill="#2f7d3b"/><path d="M20 196L150 60l130 136" fill="none" stroke="#52a95c" stroke-width="8"/><path d="M60 262L150 60l90 202" fill="none" stroke="#24652e" stroke-width="5"/><ellipse cx="150" cy="196" rx="104" ry="56" fill="#1f5a29"/><path d="M78 196c4-52 140-58 146 0-20 34-126 34-146 0z" fill="#fbf7ec"/><g fill="#e8e0cc"><circle cx="110" cy="182" r="5"/><circle cx="136" cy="170" r="5"/><circle cx="160" cy="184" r="5"/><circle cx="126" cy="196" r="5"/></g><ellipse cx="196" cy="186" rx="36" ry="26" fill="#b81f1a"/><circle cx="188" cy="180" r="7" fill="#d9503a"/><circle cx="204" cy="190" r="6" fill="#d9503a"/><ellipse cx="146" cy="220" rx="32" ry="20" fill="#fff"/><circle cx="146" cy="220" r="11" fill="#f2a91d"/><g fill="#6fae4f"><circle cx="92" cy="214" r="12"/><circle cx="108" cy="224" r="12"/></g></svg>'''
def steam(s, i, t=0.0):
    for k in range(1, 4): s.add(f'tl.fromTo("#{i}s{k}",{{y:14,opacity:.1}},{{y:-14,opacity:.95,duration:.55,yoyo:true,repeat:7,ease:"sine.inOut"}},{t+k*.12:.2f});')
def build(A):
    s = A.scene(0)                                   # HOOK RM14
    s.stage(y=1060, halo=(540, 620, 1100)); s.back("RM14", 620, 420)
    a = s.txt("*RM14*", 340, 330, 0.0, "in"); s.txt("SEHARI", 690, 150, 1, "slam"); s.txt("KAU BELANJA APA?", 900, 92, 3, "slam", cls="rbox", rot=-3); s.burst(540, 540, .12, 560); s.fx("cash", .05, .4); s.shake(.12, 10); s.zoom(3, 1.06)
    s = A.scene(5, "zoom")                           # kopi + nasi lemak
    s.stage(y=1060, tone="red"); s.txt("RM14 =", 300, 100, .05, "pop")
    c = s.el(CUP.replace("{w}", "390") + '<div style="position:absolute;left:0;width:100%;bottom:26px;text-align:center;font-size:50px;font-weight:900">KOPI SATU</div>', 60, 440, 460, 560, 5, "left", cls="panel", rot=-3); s.h[-1] = s.h[-1].replace('<svg viewBox="0 0 300 300"', '<svg style="position:absolute;left:36px;top:36px" viewBox="0 0 300 300"', 1); steam(s, c, .1)
    n = s.el(NL.replace("{w}", "400") + '<div style="position:absolute;left:0;width:100%;bottom:26px;text-align:center;font-size:50px;font-weight:900">NASI LEMAK</div>', 560, 440, 460, 560, 7, "right", cls="panel", rot=3); s.h[-1] = s.h[-1].replace('<svg viewBox="0 0 300 300"', '<svg style="position:absolute;left:30px;top:30px" viewBox="0 0 300 300"', 1)
    s.stamp("HABIS!", 210, 620, 190, 10, rot=-12); s.fx("wrong", 10, .4)
    s = A.scene(11, "slash")                         # Bezza masuk
    s.stage(y=1010, speed=1.8); s.back("BEZZA", 540, 330); s.txt("TAPI", 300, 70, 11, "up", ls=.2, until=15); s.txt("*RM14* SEHARI", 380, 120, 12, "slam", until=15); s.txt("JUGAK!", 520, 120, 14, "slam", until=15, cls="box", rot=-3)
    s.txt("BAWA BALIK", 304, 88, 15, "left"); s.txt("*BEZZA BARU!*", 412, 160, 19, "slam"); s.car("bezza-ocean-blue", 20, 670, 1040, .1, "left", sweep=2.4, dark=15); s.zoom(19, 1.05); s.burst(540, 500, (19, .2), 420)
    s = A.scene(21, "whip")                          # auto + bulanan
    s.stage(y=1000); s.back("AUTO", 520, 380); s.txt("GEAR *AUTO*", 330, 160, 21, "slam", until=23); s.car("bezza-garnet-red", 40, 700, 1000, .05, "left", sweep=.8)
    s.txt("ANGGARAN SEBULAN", 300, 60, 23, "up", ls=.1); s.odo("430", 372, 310, 24, dur_=.9)
    s = A.scene(26, "slash")                         # boot, minyak, kerja
    s.stage(y=1020); s.back("508L", 540, 400); s.txt("BOOT *BESAR*", 310, 140, 26, "slam", until=28); s.txt("508 liter", 480, 72, 27, "pop", cls="box", until=28)
    s.txt("JIMAT *MINYAK*", 310, 130, 28, "slam", until=30); s.txt("enjin 1.0L", 480, 66, 29, "pop", cls="dbox", until=30)
    s.txt("NGAM UNTUK", 306, 90, 30, "up"); s.txt("*PERGI KERJA*", 414, 136, 32, "slam")
    s.swap(["bezza-ivory-white", "bezza-garnet-red", "bezza-ocean-blue"], [0.0, 28, 30], 30, 660, 1020)
    s = A.scene(34, "flash")                         # banding
    s.stage(y=1040, halo=(540, 900, 900))
    k = s.el(CUP.replace("{w}", "250") + '<div style="position:absolute;left:300px;top:66px;font-size:76px;font-weight:900">KOPI</div><div style="position:absolute;left:300px;top:158px;font-size:46px;font-weight:800;color:#ff7a88" id="%%t">habis sekejap</div>', 70, 300, 940, 270, 34, "left", cls="panel"); steam(s, k); s.ft(f"#{k}t", "opacity:0,x:60", "opacity:1,x:0", .25, s.L(35))
    s.add(f'tl.to("#{k}",{{opacity:.35,scale:.94,duration:.3}},{s.L(37)});')
    s.txt("*KERETA*", 600, 120, 37, "slam", x=60, w=960); s.txt("GUNA HARI-HARI", 730, 80, 38, "slam", cls="box"); s.car("bezza-ocean-blue", 130, 830, 820, .1, "left", sweep=2.2, dark=37)
    s = A.scene(40, "slash"); s.cta("bezza-ocean-blue", 40, 41, 42, 43, 45, f=(("GAJI BULANAN", "RM 2,___"), ("MODEL IDAMAN", "Perodua Bezza"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Bezza Baru', pill='RM14 Sehari!', sub='Anggaran RM430 Sebulan', objs=[dict(img=K + "cars/bezza-ocean-blue_m.webp", x=50, y=735, w=990, h=500)])
