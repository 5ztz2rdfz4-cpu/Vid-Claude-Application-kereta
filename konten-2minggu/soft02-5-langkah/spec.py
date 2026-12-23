BGM = "ads_punchy.mp3"
OUTRO = ("LIMA LANGKAH JE", "#SalamAutomobile")
GOLD = ["lima", "kelayakan", "seminit", "model", "lulus", "kunci", "satu", "percuma", "bio", "siap"]
RED = ["pening"]
NOTE = [(6, None, "Semakan awal sahaja, bukan kelulusan. Keputusan & tempoh tertakluk kepada bank dan stok.")]
def num(s, n, title, c0, c1, until=None):                        # kepala langkah: nombor besar + bar kemajuan
    s.txt(title, 292, 104, c1, "slam", until=until)
    s.h.append("".join(f'<div style="position:absolute;left:{70 + k * 192}px;top:408px;width:172px;height:14px;border-radius:8px;background:{"linear-gradient(90deg,#f7e2ad,#dcb064)" if k < n else "rgba(255,255,255,.14)"};z-index:4"></div>' for k in range(5)))
    s.el(f'<div style="width:190px;height:190px;border-radius:50%;background:linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d);display:flex;align-items:center;justify-content:center;font-size:138px;font-weight:900;color:#1b1407;box-shadow:0 18px 44px rgba(0,0,0,.55),0 0 0 6px rgba(255,242,208,.45) inset">{n}</div>', 60, 452, 190, 190, c0, "slam", snd="impact-bass-1", z=9)
def build(A):
    s = A.scene(0)                                   # HOOK
    s.stage(y=1110, halo=(540, 700, 1250)); s.txt("BELI KERETA BARU", 252, 106, 0.0, "in"); s.txt("5 LANGKAH JE!", 376, 134, 3, "slam", cls="box", rot=-3); s.car("ativa-pearl-delima-red", 40, 560, 1000, .1, "zoom", sweep=1.2); s.shake((3, .15), 13); s.burst(540, 800, (3, .2), 420)
    for k in range(5): s.el(f'<div style="width:120px;height:120px;border-radius:50%;background:linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d);display:flex;align-items:center;justify-content:center;font-size:78px;font-weight:900;color:#1b1407;box-shadow:0 12px 30px rgba(0,0,0,.55)">{k+1}</div>', 90 + k * 195, 1076, 120, 120, (3, .1 + k * .12), "pop", z=8, snd="key-press")
    s = A.scene(6, "slash")                          # 1 semak kelayakan
    s.stage(y=1150); num(s, 1, "SEMAK *KELAYAKAN*", 6, (6, .3))
    fs = "".join(f'<div class="fr" style="position:absolute;left:40px;right:40px;top:{160 + k * 138}px;height:118px;border-radius:22px;background:#fff;border:2px solid #d9d2c0"><div style="position:absolute;left:26px;top:14px;font-size:24px;font-weight:800;letter-spacing:.1em;color:#9a8b66">{a}</div><div style="position:absolute;left:26px;top:48px;font-size:44px;font-weight:900;color:#17130b;white-space:nowrap">{b}</div></div>' for k, (a, b) in enumerate((("NAMA", "Nama kau"), ("GAJI BERSIH", "RM 2,___"), ("MODEL", "Ativa"))))
    p = s.el(f'<div style="position:absolute;left:44px;top:40px;font-size:50px;font-weight:900;color:#17130b">Semak Kelayakan</div><div style="position:absolute;left:44px;top:102px;font-size:28px;font-weight:700;color:#8a7a55">Percuma, tak terikat</div>{fs}<div style="position:absolute;left:40px;right:40px;top:580px;height:104px;border-radius:24px;background:linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d);display:flex;align-items:center;justify-content:center;font-size:44px;font-weight:900;color:#1b1407">HANTAR</div>', 270, 470, 730, 724, (6, .18), "right", css="border-radius:36px;background:linear-gradient(180deg,#fbf8f0,#efe8d8);box-shadow:0 30px 70px rgba(0,0,0,.6)", z=5)
    s.add(f'tl.fromTo("#{p} .fr",{{opacity:.25,scale:.96}},{{opacity:1,scale:1,duration:.24,ease:"back.out(2)",stagger:.3}},{s.L(9)});')
    for k in range(3): s.fx("key-press", (9, .05 + k * .3), .7)
    s.star("SEMINIT", "SIAP", 60, 900, 260, (11, .05))
    s = A.scene(13, "whip")                          # 2 pilih model ikut bajet
    s.stage(y=1150); num(s, 2, "PILIH *MODEL*", 13, (13, .3), 16); s.txt("IKUT *BAJET* KAU", 292, 104, 16, "slam")
    for k, (c, n, w) in enumerate((("axia-coral-blue", "Axia", 330), ("saga-ruby-red", "Saga", 360), ("myvi-electric-blue", "Myvi", 340), ("x50-teal-bayou-green", "X50", 350))):
        x, y = 300 + (k % 2) * 366 if k < 2 else 70 + (k % 2) * 480, 460 if k < 2 else 800
        W, H = (346, 300) if k < 2 else (460, 380); s.el(f'<div style="position:absolute;left:0;right:0;bottom:20px;text-align:center;font-size:44px;font-weight:900">{n}</div>', x, y, W, H, (13, .25 + k * .16), "pop", cls="panel", snd="pop"); s.car(c, x + 14, y + (30 if k < 2 else 40), W - 28, (13, .31 + k * .16), "pop" if 0 else "zoom", z=6)
    i = s.el("", 70, 800, 460, 380, (16, 0), "cut", css="border-radius:34px;border:8px solid #f7d98c;box-shadow:0 0 60px rgba(247,217,140,.55)", z=9, snd="ping")
    s = A.scene(20, "whipl")                         # 3 hantar dokumen
    s.stage(y=1150); num(s, 3, "HANTAR *DOKUMEN*", 20, (20, .3))
    for k, (t, x, y, r) in enumerate((("IC", 300, 470, -5), ("LESEN", 540, 490, 3), ("SLIP GAJI", 780, 470, 6))): s.el("".join(f'<div style="position:absolute;left:24px;top:{84+q*34}px;width:{(150,120,160)[q]}px;height:14px;border-radius:7px;background:#cfc8b6"></div>' for q in range(3)) + f'<div style="position:absolute;left:0;right:0;top:22px;text-align:center;font-size:36px;font-weight:900;color:#17130b">{t}</div>', x, y, 210, 230, (20, .25 + k * .2), "pop", css="border-radius:18px;background:#fbf8f0;box-shadow:0 20px 44px rgba(0,0,0,.6)", rot=r, snd="key-press")
    for k, (ic, t, sb, cue) in enumerate((("doc", "Kami *susun*", "semak lengkap ke tak", 23), ("bank", "Kami *hantar*", "terus ke bank", 25))):
        g = t.replace("*", "|").split("|"); s.el(f'<div style="position:absolute;left:28px;top:28px">{ICO(ic, 164)}</div><div style="position:absolute;left:226px;top:42px;font-size:68px;font-weight:900;letter-spacing:-.02em">{g[0]}<span class="g-text">{g[1]}</span></div><div style="position:absolute;left:228px;top:134px;font-size:38px;font-weight:700;color:#c9c9d0">{sb}</div>', 70, 760 + k * 236, 940, 220, cue, "left" if k == 0 else "right", cls="panel", snd="whoosh-short"); s.fx("ping", (cue, .22), .28)
    s = A.scene(29, "slash")                         # 4 lulus baru sign
    s.stage(y=1150, halo=(540, 800, 1200)); num(s, 4, "LULUS, *BARU SIGN*", 29, (32, -.05)); s.txt("BANK DAH *JAWAB?*", 292, 98, (29, .25), "slam", until=(32, -.05))
    s.el(f'<div style="position:absolute;left:50px;top:46px">{ICO("bank", 130)}</div><div style="position:absolute;left:214px;top:56px;font-size:44px;font-weight:900;color:#17130b">Keputusan Bank</div><div style="position:absolute;left:214px;top:114px;font-size:32px;font-weight:700;color:#8a7a55">Permohonan pinjaman</div>' + "".join(f'<div style="position:absolute;left:50px;top:{226+q*54}px;width:{(560,500,540)[q]}px;height:20px;border-radius:10px;background:#d6cfbd"></div>' for q in range(3)) + '<div style="position:absolute;left:50px;right:50px;top:530px;height:4px;background:#b8ad92"></div><div style="position:absolute;left:50px;top:544px;font-size:30px;font-weight:700;color:#8a7a55">Tandatangan pembeli</div>', 200, 520, 700, 620, .1, "up", css="border-radius:30px;background:linear-gradient(180deg,#fbf8f0,#efe8d8);box-shadow:0 30px 70px rgba(0,0,0,.6)", z=5)
    s.stamp("LULUS", 430, 700, 112, 32, rot=-9, z=10, color="#2f9e5c"); s.fx("ping", 32, .4)
    q = s.html('<svg id="%%" viewBox="0 0 1080 1920" width="1080" height="1920" style="position:absolute;left:0;top:0;z-index:11"><path id="%%a" d="M270 1030c40-90 70-80 60-20s-30 60 10 10 60-70 70-20 20 30 60-20 50-40 60 0 40 20 90-20" fill="none" stroke="#1d3f8f" stroke-width="10" stroke-linecap="round" stroke-linejoin="round" pathLength="100" stroke-dasharray="100" stroke-dashoffset="100"/></svg>')
    s.add(f'tl.fromTo("#{q}a",{{strokeDashoffset:100}},{{strokeDashoffset:0,duration:.6,ease:"power1.inOut"}},{s.L((34, 0)):.3f});')
    s = A.scene(35, "flash")                         # 5 ambil kunci
    s.stage(y=1130, halo=(540, 800, 1250)); num(s, 5, "AMBIL *KUNCI*", 35, (35, .3))
    s.photo(KIT + "ads/img/f-saga-key.webp", 270, 470, 740, 520, (35, .22), until=(38, -.02), frm="right", label="Kunci kau", icon="key"); s.car("ativa-pearl-delima-red", 40, 600, 1000, (38, -.05), "zoom", sweep=.5); s.txt("KAU PUNYA!", 1080, 128, (42, .1), "slam", cls="box", rot=-3); s.burst(540, 820, 42, 480); s.shake((42, .12), 12); s.fx("sparkle", 42, .25)
    s = A.scene(44, "slash")                         # satu WhatsApp sampai siap
    s.stage(y=1130, halo=(540, 760, 1200)); s.txt("TAK PAYAH !PENING!", 288, 100, 44, "slam", until=47); s.txt("1 WHATSAPP, *SIAP*", 288, 98, 47, "slam")
    for k, (t, me, cue) in enumerate((("Bang, nak semak Ativa.", 1, (44, .12)), ("Boleh. Isi borang dulu ye.", 0, (47, 0)), ("Dokumen dah lengkap, aku hantar bank.", 0, (48, .35)), ("Update: boleh sign.", 0, (51, 0)))):
        s.el(f'<div style="padding:30px 36px;font-size:44px;font-weight:800;color:#14251a;line-height:1.2">{t}</div>', 300 if me else 70, 440 + k * 160 + (0 if k < 3 else 56), 710 if me or k != 3 else 560, 118 if k != 2 else 174, cue, "right" if me else "left", css=f"border-radius:34px;background:{'#d5f7c7' if me else '#ffffff'};box-shadow:0 18px 40px rgba(0,0,0,.5)", snd="pop")
    s = A.scene(53, "slash"); s.cta("ativa-pearl-delima-red", 53, 54, 55, 57, 60, kicker="LANGKAH PERTAMA PALING SENANG", l2="*KAT BIO*", btn="MULA LANGKAH 1", foot="LINK KAT BIO", f=(("NAMA", "Nama kau"), ("GAJI BERSIH", "RM 2,___"), ("NO. WHATSAPP", "01_-___ ____")))
KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"
COVER = dict(title='Beli Kereta Baru', pill='5 Langkah Je!', sub='Langkah 1: Seminit Siap', objs=[dict(img=KIT + "ads/cars/ativa-pearl-delima-red_m.webp", x=50, y=720, w=990, h=520)])
