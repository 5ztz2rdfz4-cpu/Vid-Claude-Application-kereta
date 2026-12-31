import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T
BGM = "ads_tense.mp3"; OUTRO = ("KIRA IKUT KADAR MINGGU NI", "#SalamAutomobile")
GOLD = ["opr.", "opr", "opr,", "2.75%.", "ansuran", "bio."]; RED = ["naik", "naik."]
NOTE = [(0, 38, "Keputusan OPR: Bank Negara Malaysia, 21 Januari 2027. Untuk loan kadar tetap."), (39, None, "Anggaran sahaja, tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("OPR *HARI NI*", 285, 120, 0.0, "in"); T.f0(s); s.obj("bank", 300, 440, 480, 0.0, "slam", snd=None); s.tw = [q.replace("scale:2.4,opacity:0", "scale:1.12,opacity:1", 1) for q in s.tw]; s.txt("KEPUTUSAN 3 PETANG", 1010, 74, 3, "slam", cls="box")
    s = A.scene(7, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("LOAN *KERETA* KAU", 290, 92, 0.0, "slam"); s.txt("!NAIK TAK?!", 395, 130, 10, "slam"); s.who("kau", 290, 580, 500, 0.0, "chin", "down", "worry", enter="cut")
    s = A.scene(12, "slash"); s.stage(y=1080, halo=(540, 700, 1100), tone="red"); s.txt("OPR", 330, 170, 0.0, "slam"); s.txt("!NAIK!", 520, 260, 13, "slam"); s.shake(13, 14); s.txt("RELAKS DULU", 960, 104, 15, "slam", cls="box")
    s = A.scene(17, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("LOAN KERETA *KADAR TETAP*", 290, 66, 0.0, "slam"); s.car("saga-marine-blue", 170, 400, 740, 0.0, "cut"); T.line(s, 880, ICO("shield", 130), "Ansuran sama", "Loan yang dah jalan, tak berubah", 24, "green", h=220, size=72, tick="✓")
    s = A.scene(28, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("YANG SELALU !TERKESAN!", 290, 74, 0.0, "slam"); T.line(s, 460, ICO("home", 130), "Loan rumah", "Semak surat dari bank kau", 31, "red", h=250, size=76)
    T.line(s, 770, ICO("doc", 130), "Baru nak apply", "Kira guna kadar baru", 34, "red", h=250, size=76)
    s = A.scene(39, "zoom"); s.cta("saga-marine-blue", 44, 45, 47, 44, (47, .15), kicker="TENGAH NAK APPLY LOAN KERETA?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Kira ansuran", f=(("MODEL IDAMAN", "Saga / Bezza / Myvi"), ("GAJI SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="KIRA ANSURAN AKU")
COVER = dict(title="OPR Hari Ni", pill="LOAN KAU NAIK?", sub="Keputusan 3 Petang", objs=[dict(img=KIT + "ads/cars/saga-marine-blue.webp", x=120, y=740, w=840, h=500)])
