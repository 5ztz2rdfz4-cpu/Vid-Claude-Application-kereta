import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
BGM = "ads_punchy.mp3"; OUTRO = ("KIRA 24 JAM, TAK PENGSAN", "#SalamAutomobile")
GOLD = ["website", "salam", "automobile", "bio.", "bulanan", "percuma."]; RED = ["salesman", "pengsan.", "berhenti."]
NOTE = [(0, 40, "Lakonan animasi. Watak rekaan."), (41, None, "Anggaran sahaja, tertakluk kepada bank & profil.")]
def build(A):
    Z = lambda n: KIT + f"site/{n}.jpg"
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("SALESMAN PUN", 285, 104, 0.0, "in"); T.f0(s); s.txt("ADA *LIMIT!*", 390, 128, 0.0, "in"); T.f0(s); s.who("sa5", 270, 560, 540, 0.0, "phone", "down", "smile", enter="cut", snd=False); T.f0(s)
    for k, (x, y) in enumerate(((60, 640), (800, 700), (90, 900), (790, 940))): s.obj("chat", x, y, 190, (3, k * .3), "pop", snd="ping")
    s = A.scene(8, "slash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.who("sa5", 300, 640, 480, 0.0, "phone", "down", "worry", enter="cut", until=16, exit="swap"); s.who("sa5", 300, 640, 480, 16, "head", "head", "stress", enter="cut")
    T.chat(s, "Bang, kira Saga 9 tahun?", 60, 290, 520, 8); T.chat(s, "Eh, Bezza pula?", 590, 420, 430, 13); T.chat(s, "Kalau deposit RM3,000?", 60, 550, 500, 16); T.chat(s, "Myvi pula bang!", 640, 690, 400, 20); T.chat(s, "Kira balik 7 tahun?", 40, 830, 350, 23, 38)
    for a, b, t in ((8, 16, "9:00 MALAM"), (16, 23, "11:30 MALAM"), (23, None, "1:45 PAGI")): s.txt(t, 1115, 76, a, "pop", cls="box" if b else "rbox", until=b)
    s = A.scene(27, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("!2:00 PAGI!", 290, 130, 0.0, "slam"); i = s.who("sa5", 270, 520, 540, 0.0, "head", "head", "stress", enter="cut"); s.add(f'tl.to("#{i}",{{rotation:38,x:260,y:760,opacity:0,duration:.6,ease:"power2.in",transformOrigin:"50% 90%"}},{s.L(31)-.25:.2f});'); s.fx("impact-bass-1", (31, .3), .8); s.shake((31, .3), 16); s.el(T.crash(), 110, 590, 860, 330, (31, .3), "slam", z=9)
    s = A.scene(32, "whipl"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("*WEBSITE* DATANG!", 285, 92, 0.0, "slam"); s.who("sa5", 20, 640, 440, 0.0, "down", "down", "worry", enter="cut"); T.phone(s, ASSET, 500, 440, 500, 740, [(Z("A"), 0)], 34)
    s.el('<div style="background:linear-gradient(180deg,#f7e2ad,#dcb064 55%,#b9883d);border-radius:34px 34px 34px 8px;padding:24px 32px;font-size:56px;font-weight:900;color:#1b1407;line-height:1.08;text-align:left;box-shadow:0 14px 26px rgba(0,0,0,.5)">Rehat bang,<br>biar aku kira.</div>', 60, 430, 480, None, 36, "pop", z=9)
    s = A.scene(41, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KIRA *100 KALI* PUN", 290, 92, 0.0, "slam"); T.phone(s, ASSET, 240, 420, 600, 770, [(Z("C10"), 0), (Z("C14"), 42), (Z("C20"), 43), (Z("D20"), 44), (Z("Cs"), 46), (Z("Ds"), 47)], fx="cut"); T.f0(s)
    for c in (42, 43, 44, 46, 47): s.fx("click-soft", c, .6)
    s.txt("24 JAM, TAK PENGSAN", 1085, 82, 49, "slam", cls="box")
    s = A.scene(51, "zoom"); s.cta("saga-ruby-red", 51, 52, 54, 58, 68, kicker="KIRA BULANAN SENDIRI", l2="*KAT BIO*", foot="LINK KAT BIO", btn="ISI GAJI KAU")
COVER = dict(title="Salesman", pill="SAMPAI PENGSAN", sub="Website Selamatkan", objs=[dict(img=KIT + "objs/penat.png", x=60, y=650, w=520, h=640), dict(img=KIT + "objs/webA.png", x=590, y=700, w=410, h=530)])
