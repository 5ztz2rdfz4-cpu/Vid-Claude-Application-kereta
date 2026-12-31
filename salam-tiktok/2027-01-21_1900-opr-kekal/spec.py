import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
BGM = "ads_tense.mp3"; OUTRO = ("KIRA IKUT KADAR MINGGU NI", "#SalamAutomobile")
GOLD = ["opr.", "opr", "opr,", "2.75%.", "ansuran", "bio."]; RED = ["naik", "naik."]
NOTE = [(0, 35, "Keputusan OPR: Bank Negara Malaysia, 21 Januari 2027. Untuk loan kadar tetap."), (36, None, "Anggaran sahaja, tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("OPR *HARI NI*", 285, 120, 0.0, "in"); T.f0(s); s.obj("bank", 300, 440, 480, 0.0, "slam", snd=None); s.tw = [q.replace("scale:2.4,opacity:0", "scale:1.12,opacity:1", 1) for q in s.tw]; s.txt("KEPUTUSAN 3 PETANG", 1010, 74, 3, "slam", cls="box")
    s = A.scene(7, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("LOAN *KERETA* KAU", 290, 92, 0.0, "slam"); s.txt("!NAIK TAK?!", 395, 130, 10, "slam"); s.who("kau", 290, 580, 500, 0.0, "chin", "down", "worry", enter="cut")
    s = A.scene(12, "slash"); s.stage(y=1080, halo=(540, 700, 1100)); s.txt("OPR *KEKAL*", 300, 130, 0.0, "slam"); s.txt("*2.75%*", 500, 270, 14, "slam"); s.txt("TAKDE APA BERUBAH", 960, 84, 16, "slam", cls="box")
    s = A.scene(20, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("LOAN KERETA *KADAR TETAP*", 290, 66, 0.0, "slam"); s.car("saga-marine-blue", 170, 400, 740, 0.0, "cut"); T.line(s, 880, ICO("shield", 130), "Ansuran sama", "Bulan ni sampai habis loan", 25, "green", h=220, size=72, tick="✓")
    s = A.scene(30, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("YANG SELALU !IKUT OPR!", 290, 74, 0.0, "slam"); T.line(s, 560, ICO("home", 130), "Loan rumah", "Semak surat dari bank kau", 34, "red", h=250, size=76)
    s = A.scene(36, "zoom"); s.cta("saga-marine-blue", 41, 42, 44, 41, (44, .15), kicker="TENGAH NAK APPLY LOAN KERETA?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Kira ansuran", f=(("MODEL IDAMAN", "Saga / Bezza / Myvi"), ("GAJI SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="KIRA ANSURAN AKU")
COVER = dict(title="OPR Hari Ni", pill="LOAN KAU NAIK?", sub="Keputusan 3 Petang", objs=[dict(img=KIT + "ads/cars/saga-marine-blue.webp", x=120, y=740, w=840, h=500)])
