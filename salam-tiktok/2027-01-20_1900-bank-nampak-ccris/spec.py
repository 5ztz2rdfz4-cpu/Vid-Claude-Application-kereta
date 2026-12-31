import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_tense.mp3"; OUTRO = ("SEMAK CCRIS SEBELUM APPLY", "#SalamAutomobile")
GOLD = ["ccris,", "eccris,", "percuma.", "tiga", "bank.", "bio,"]; RED = ["lewat", "jangan"]
NOTE = [(11, 26, "eCCRIS: portal rasmi Bank Negara Malaysia."), (27, 42, "Laporan contoh sahaja, bukan data sebenar."), (43, 57, "Keputusan loan dibuat oleh bank masing-masing."), (58, None, "Jangan letak laporan CCRIS kau dalam komen.")]
def build(A):
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("SEBELUM *APPLY LOAN*", 290, 90, 0.0, "in"); T.f0(s); s.el(T.report(0), 120, 430, 840, 616, 0.0, "cut"); T.f0(s); s.el(ICO("eye", 300), 390, 590, 300, 300, 5, "slam", z=7); s.txt("BANK NAMPAK NI", 1080, 96, 7, "slam", cls="box")
    s = A.scene(11, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("NAMA DIA", 290, 70, 0.0, "slam"); s.txt("*CCRIS*", 370, 210, 13, "slam"); s.obj("bank", 340, 620, 400, 0.1); s.txt("REKOD PINJAMAN KAU", 1070, 78, 14, "slam"); s.stamp("PERCUMA", 560, 800, 100, 20)
    s = A.scene(21, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("BUKA *eCCRIS*", 290, 112, 0.0, "slam"); s.obj("phone", 340, 480, 400, 0.05); s.txt("DAFTAR", 910, 84, 23, "slam", cls="box"); s.txt("TENGOK *3 BENDA*", 1060, 96, 24, "slam")
    for at, n, t, c, foot, fc in ((27, 1, "LOAN *MASIH HIDUP*", 28, "BERAPA LOAN KAU ADA?", 30), (32, 2, "BULAN !LEWAT BAYAR!", 33, "BULAN MANA LEWAT?", 36), (38, 3, "BELUM *SELESAI*", 39, "PERMOHONAN TERGANTUNG?", 41)):
        s = A.scene(at, "slash"); s.stage(y=1080, halo=(540, 760, 1050)); T.num(s, n, t, 0.05); s.el(T.report(n), 90, 440, 900, 660, 0.0, "fade" if n > 1 else "pop", snd=None if n > 1 else "pop"); s.txt(foot, 1130, 58, fc, "slam", cls="box")
    s = A.scene(43, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("BANK NEGARA", 290, 92, 0.0, "slam"); s.txt("TAK SENARAI HITAM", 400, 82, 45, "slam", cls="rbox"); s.who("bank", 310, 570, 440, 0.0, "down", "one", "calm"); s.txt("YANG PUTUSKAN: *BANK*", 1085, 72, 49, "slam")
    s = A.scene(53, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("TAK *FAHAM?*", 290, 130, 56, "slam"); s.who("kau", 290, 500, 500, 0.0, "head", "head", "worry")
    s = A.scene(58, "zoom"); s.cta("saga-snow-white", 58, 59, 61, 62, (61, .3), kicker="AKU TERANGKAN SATU-SATU", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("GAJI BULANAN", "RM _,___"), ("MODEL IDAMAN", "Saga / Bezza / Axia"), ("NO. WHATSAPP", "01_-___ ____")), btn="AKU TERANGKAN")
COVER = dict(title="Sebelum Apply", pill="BANK NAMPAK NI", sub="Semak Percuma", objs=[dict(img=KIT + "objs/report.png", x=150, y=700, w=800, h=560)])
