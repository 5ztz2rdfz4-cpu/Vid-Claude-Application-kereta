import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_drive.mp3"; OUTRO = ("RENEW INSURANS: SEMAK NCD DULU", "#SalamAutomobile")
GOLD = ["ncd", "diskaun", "peratus.", "mycarinfo,", "enquiry,", "simpan", "bio"]; RED = ["jangan", "lebih,"]
NOTE = [(11, 23, "Kadar NCD kereta persendirian: 25%, 30%, 38.33%, 45%, 55%."), (24, 60, "Contoh sahaja. NCD sebenar ikut rekod insurans kau."), (64, None, "Maklumat umum. Sebut harga ikut syarikat insurans.")]
def build(A):
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("RENEW *INSURANS?*", 290, 104, 0.0, "in"); T.f0(s); s.el(T.quote("?"), 260, 440, 560, 596, 0.0, "cut"); T.f0(s); s.stamp("JANGAN BAYAR LAGI", 90, 740, 96, 4)
    s = A.scene(7, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("SEMAK", 300, 100, 0.0, "slam"); s.txt("*NCD*", 400, 230, 8, "slam"); s.who("sa", 330, 640, 420, 0.0, "down", "one", "talk"); s.txt("DULU!", 1095, 100, 10, "slam", cls="box")
    s = A.scene(11, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); s.txt("*DISKAUN* TAK CLAIM", 285, 84, 0.0, "slam")
    for k, (v, h) in enumerate((("25%", 190), ("30%", 250), ("38%", 330), ("45%", 410), ("55%", 520))):
        c = 15 if k == 0 else (15, .25 * k) if k < 4 else 20; i = s.el("", 70 + k * 192, 1050 - h, 172, h, c, "fade", css=f"border-radius:22px 22px 0 0;transform-origin:50% 100%;background:linear-gradient(180deg,{'#7dedaa,#0f7a43' if k == 4 else '#f7e2ad,#7a5420'})", snd="whoosh-short"); s.add(f'tl.fromTo("#{i}",{{scaleY:.03}},{{scaleY:1,duration:.4,ease:"power3.out"}},{s.L(c)});'); s.txt(v, 1050 - h - 66, 56, c, "pop", x=60 + k * 192, w=192, snd=False)
    s.txt("BOLEH SAMPAI *55%*", 1100, 80, 18, "slam")
    s = A.scene(24, "whip"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("ADA ORANG", 280, 74, 0.0, "slam"); s.txt("!BAYAR LEBIH!", 360, 124, 27, "slam"); s.el(T.quote("0%"), 280, 520, 520, 553, 0.05, "pop"); s.txt("NCD TAK MASUK!", 1090, 82, 30, "slam", cls="rbox")
    s = A.scene(37, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("CARA *SEMAK*", 290, 110, 0.0, "slam"); T.line(s, 450, ICO("screen", 110), "1. MyCarInfo", "mycarinfo.com.my", 38, h=195, size=66); T.line(s, 670, ICO("search", 110), "2. NCD Enquiry", "Tekan menu ni", 40, h=195, size=66); T.line(s, 890, ICO("car", 110), "3. Nombor plat + IC", "Isi, tekan semak", 43, h=195, size=60)
    s = A.scene(48, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KELUAR *PERATUS KAU*", 285, 82, 0.0, "slam"); s.txt("MyCarInfo", 470, 50, 49, "up", x=80, w=430); s.el(T.tile("45%", 380, "green"), 105, 560, 380, 380, 49, "slam"); s.txt("Sebut harga", 470, 50, 51, "up", x=570, w=430); s.el(T.tile("0%", 380, "red"), 595, 560, 380, 380, 53, "slam"); s.txt("*BANDING*", 1010, 110, 51, "slam")
    s = A.scene(55, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("TAK SAMA?", 290, 124, 0.0, "slam"); s.txt("*TANYA EJEN* DULU", 430, 84, 57, "slam"); s.who("kau", 310, 560, 440, 0.0, "phone", "down", "worry"); s.txt("*SIMPAN* VIDEO NI", 1085, 86, 61, "slam", cls="")
    s = A.scene(64, "zoom"); s.cta("myvi-ivory-white", 68, 69, 71, 68, (71, .15), kicker="NAK TANYA PASAL KERETA?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("MODEL IDAMAN", "Myvi / Saga / Bezza"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="TANYA AKU")
COVER = dict(title="Renew Insurans?", pill="JANGAN BAYAR LAGI", sub="Semak NCD Dulu", objs=[dict(img=KIT + "objs/quote.png", x=290, y=690, w=520, h=560)])
