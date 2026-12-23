BGM = "ads_tense.mp3"
OUTRO = ("SEMAK DULU, BARU HANTAR", "#SalamAutomobile")
GOLD = ["semak", "percuma", "sekarang", "gaji", "komitmen", "ngam"]
RED = ["jangan", "tolak", "ccris", "pening"]
NOTE = [(5, 21, "Rekod permohonan pinjaman dipaparkan dalam laporan CCRIS (Bank Negara Malaysia)."), (22, None, "Semakan awal sahaja, bukan kelulusan. Keputusan muktamad tertakluk kepada bank.")]
TAPE = "background:repeating-linear-gradient(115deg,#ffcf3f 0 60px,#15110a 60px 120px);box-shadow:0 14px 34px rgba(0,0,0,.6)"
def build(A):
    s = A.scene(0)                                   # HOOK: amaran
    s.stage(y=1060, tone="red", halo=(540, 660, 1250))
    for y, r, d in ((262, -4, 1), (1090, 3, -1)): i = s.el("", -300, y, 1700, 74, 0.0, "cut", snd=None, css=TAPE, z=6, rot=r); s.add(f'tl.fromTo("#{i}",{{x:{-110*d}}},{{x:{110*d},duration:{s.D},ease:"none"}},0);')
    s.txt("!JANGAN!", 390, 230, 0.0, "in"); s.txt("APPLY LOAN", 640, 150, 1, "slam"); s.txt("KERETA DULU!", 820, 116, 3, "slam", cls="rbox", rot=-3); s.shake(.1, 16); s.fx("impact-bass-2", .05, .55); s.fx("wrong", .08, .4); s.zoom(4, 1.05)
    s = A.scene(5, "whip")                           # hantar sana sini, kena tolak
    s.stage(y=1130, tone="red"); s.txt("RAMAI ORANG", 298, 110, 5, "slam", until=7); s.txt("HANTAR SANA SINI", 298, 92, 7, "slam", until=10); s.txt("KENA !TOLAK!", 298, 120, 10, "slam")
    for k, (x, y) in enumerate(((70, 470), (555, 470), (70, 830), (555, 830))):
        i = s.el(f'<div style="position:absolute;left:0;top:26px;width:100%;display:flex;justify-content:center">{ICO("bank", 120)}</div><div style="position:absolute;left:0;top:166px;width:100%;text-align:center;font-size:50px;font-weight:900">BANK {"ABCD"[k]}</div><div style="position:absolute;left:0;top:236px;width:100%;text-align:center;font-size:30px;font-weight:700;color:#a4a4ad">Permohonan dihantar</div>', x, y, 455, 320, .12 + k * .3, "pop", cls="panel")
        s.stamp("DITOLAK", x + 40, y + 110, 72, (10, .05 + k * .17), rot=-12)
    s.fx("wrong", 10, .45)
    s = A.scene(14, "slash")                         # CCRIS
    s.stage(y=1150, tone="red"); s.txt("BANK BOLEH *NAMPAK*", 292, 84, 17, "slam")
    rw = "".join(f'<div class="rr" style="position:absolute;left:36px;right:36px;top:{150+k*118}px;height:102px;border-radius:20px;background:#1e1518;border:2px solid rgba(255,90,110,.45)"><div style="position:absolute;left:28px;top:16px;font-size:36px;font-weight:900">Permohonan {k+1}</div><div style="position:absolute;left:28px;top:60px;font-size:28px;font-weight:700;color:#a4a4ad">Pinjaman kereta · Bank {"ABCD"[k]}</div><div style="position:absolute;right:28px;top:29px;font-size:34px;font-weight:900;color:#ff6a7b">Ditolak</div></div>' for k in range(4))
    p = s.el(f'<div style="position:absolute;left:36px;top:36px;font-size:62px;font-weight:900;letter-spacing:.02em">CCRIS</div><div style="position:absolute;right:36px;top:56px;font-size:32px;font-weight:700;color:#d4a856">Rekod kredit kau</div>{rw}<div id="%%s" style="position:absolute;left:0;right:0;top:130px;height:90px;background:linear-gradient(180deg,rgba(255,90,110,0),rgba(255,90,110,.35));border-bottom:4px solid #ff5a6e"></div>', 70, 430, 940, 650, .05, "up", cls="panel", css="overflow:hidden")
    s.add(f'tl.fromTo("#{p} .rr",{{x:900,opacity:0}},{{x:0,opacity:1,duration:.28,ease:"power4.out",stagger:.2}},.3);tl.fromTo("#{p}s",{{y:0,opacity:0}},{{y:440,opacity:1,duration:.8,yoyo:true,repeat:2,ease:"sine.inOut"}},{s.L(17)});')
    for k in range(4): s.fx("key-press", .32 + k * .2, .6)
    s.el(ICO("eye", 160), 470, 1000, 160, 160, 19, "slam", rot=6, z=8); s.zoom(21, 1.04)
    s = A.scene(22, "flash")                         # penyelesaian
    s.stage(y=1060, halo=(540, 640, 1200)); s.txt("*SEMAK* DULU", 330, 140, .0, "in"); s.el('<svg viewBox="0 0 24 24" width="300" height="300" fill="none" stroke="#5fd38a" stroke-width="3.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="10.200" stroke-width="1.600"/><path d="M7 12.500l3.500 3.500L17 9"/></svg>', 390, 530, 300, 300, (24, 0), "pop"); s.fx("ping", 24, .4); s.txt("BARU HANTAR", 890, 120, 25, "slam", cls="box", rot=-3); s.burst(540, 680, (24, .1), 380)
    s = A.scene(27, "slash")                         # cara kami
    s.stage(y=1150); s.txt("CARA *KAMI*", 292, 100, 27, "slam")
    for k, (cue, ic, t, sb) in enumerate(((28, "money", "Tengok *gaji*", "berapa bersih sebulan"), (31, "doc", "Tengok *komitmen*", "loan lain, kad, PTPTN"), (34, "car", "Pilih model *ngam*", "bulanan tak semput"), (38, "bank", "Mohon bank *sesuai*", "ikut profil kau"))):
        g = t.replace("*", "|").split("|"); i = s.el(f'<div style="position:absolute;left:28px;top:26px">{ICO(ic, 138)}</div><div style="position:absolute;left:196px;top:32px;font-size:58px;font-weight:900;letter-spacing:-.02em">{g[0]}<span class="g-text">{g[1]}</span></div><div style="position:absolute;left:198px;top:112px;font-size:36px;font-weight:700;color:#c9c9d0">{sb}</div>', 70, 424 + k * 204, 940, 190, cue, "left" if k % 2 == 0 else "right", cls="panel", snd="whoosh-short"); s.fx("ping", (cue, .2), .28)
    s = A.scene(45, "slash"); s.cta("bezza-ocean-blue", 45, 46, 47, 48, 50, kicker="SEMAK SEBELUM HANTAR", f=(("GAJI BULANAN", "RM 2,___"), ("KOMITMEN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")))
K = "/home/user/Vid-Claude-Application-kereta/_kit/ads/"
COVER = dict(title='Jangan Apply Loan!', pill='Semak Dulu!', sub='Ramai Silap Kat Sini', objs=[dict(img=K + "cars/bezza-ocean-blue_m.webp", x=50, y=735, w=990, h=500)])
