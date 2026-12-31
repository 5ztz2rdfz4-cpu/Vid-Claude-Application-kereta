import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_punchy.mp3"; OUTRO = ("5 TEMPAT RENEW ROAD TAX", "#SalamAutomobile")
GOLD = ["lima", "myjpj,", "portal", "kios,", "kaunter,", "pos.", "insurans", "bio"]; RED = ["tak", "gantung"]
NOTE = [(0, 26, "Kenderaan persendirian. JPJ gantung perkhidmatan MyEG mulai 5 Oktober 2026."), (27, 51, "Semak saluran & waktu terkini di laman rasmi JPJ."), (62, None, "Maklumat setakat Januari 2027.")]
PL = [("phone", "App MyJPJ", "Dalam telefon", 32), ("screen", "Portal awam JPJ", "Di website JPJ", 33), ("doc", "Kios JPJ", "Layan diri", 36), ("seat", "Kaunter JPJ", "Cawangan JPJ", 37), ("home", "Pejabat pos", "Kaunter Pos Malaysia", 39)]
def build(A):
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("RENEW ROAD TAX", 300, 100, 0.0, "in"); s.txt("KAT *MyEG?*", 415, 120, 0.0, "in"); T.f0(s); s.el(T.slip(), 180, 600, 720, 490, 0.0, "cut"); T.f0(s); s.stamp("TAK BOLEH!", 260, 790, 120, 7)
    s = A.scene(9, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("SEJAK", 300, 70, 0.0, "slam"); s.txt("*5 OKTOBER*", 385, 150, 10, "slam"); s.obj("doc", 340, 580, 400, 0.05); s.txt("JPJ GANTUNG", 1030, 92, 13, "slam", cls="rbox")
    s = A.scene(16, "slash"); s.stage(y=1080, halo=(540, 760, 1050), tone="red"); s.txt("KAT SITU, DAH !TAK BOLEH!", 300, 74, 0.0, "slam")
    for k, (ic, a, c) in enumerate((("road", "Road tax", 16), ("doc", "Lesen", 18), ("warn", "Saman JPJ", 19))): T.line(s, 440 + k * 205, ICO(ic, 110), a, "", c if k else 0.05, "red", h=180, size=66, tick="✕")
    s = A.scene(27, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("PERGI", 330, 90, 0.0, "slam"); s.txt("*5*", 430, 440, 28, "slam"); s.txt("TEMPAT NI", 930, 130, 29, "slam", cls="box")
    s = A.scene(31, "slash"); s.stage(y=1130, halo=(540, 760, 1050)); s.txt("RENEW KAT *SINI*", 285, 88, 0.0, "slam")
    for k, (ic, a, b, c) in enumerate(PL): T.line(s, 405 + k * 152, ICO(ic, 92), f"{k+1}. {a}", b, c if k else 0.1, h=138, size=50, tick="✓")
    s = A.scene(41, "whip"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("TAPI *INGAT*", 300, 110, 0.0, "slam"); T.line(s, 480, ICO("shield", 130), "1. Insurans", "Kena hidup dulu", 43, "green", h=230, size=72); T.line(s, 760, ICO("road", 130), "2. Road tax", "Baru boleh renew", 48, h=230, size=72); s.txt("INSURANS *DULU*", 1030, 84, 46, "up")
    s = A.scene(52, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("HANTAR KAT", 300, 92, 0.0, "slam"); s.txt("*MAK AYAH* KAU", 400, 112, 56, "slam"); s.obj("phone", 200, 590, 380, 0.1); s.obj("chat", 540, 560, 340, 55); s.txt("SEBELUM TERLEPAS TARIKH", 1040, 62, 59, "up", cls="rbox")
    s = A.scene(62, "zoom"); s.cta("bezza-garnet-red", 66, 67, 69, 66, (69, .2), kicker="NAK TANYA PASAL KERETA?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("MODEL IDAMAN", "Bezza / Saga / Axia"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="TANYA AKU")
COVER = dict(title="Road Tax", pill="MYEG TAK BOLEH", sub="Pergi 5 Tempat Ni", objs=[dict(img=KIT + "objs/slip.png", x=170, y=740, w=760, h=520)])
