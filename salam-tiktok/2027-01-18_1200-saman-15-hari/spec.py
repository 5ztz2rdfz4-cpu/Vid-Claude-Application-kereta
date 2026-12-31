import sys; KIT = "/home/user/Vid-Claude-Application-kereta/_kit/"; sys.path.insert(0, KIT); import tips_salam as T

BGM = "ads_punchy.mp3"; OUTRO = ("SAMAN: BAYAR DALAM 15 HARI", "#SalamAutomobile")
GOLD = ["rm150.", "belas", "peratus.", "myjpj", "mybayar", "pdrm", "simpan,", "bio"]; RED = ["rm300,", "penuh.", "mahkamah,", "senarai", "hitam."]
NOTE = [(0, 34, "Kira dari tarikh notis. Saman yang tak boleh dikompaun tak dapat potongan."), (35, 58, "Kadar JPJ & PDRM mulai 1 Januari 2026. Semak status terkini di MyJPJ / MyBayar PDRM."), (59, None, "Maklumat setakat Januari 2027.")]
def build(A):
    G, Y, R = "linear-gradient(90deg,#0f7a43,#2ee07f)", "linear-gradient(90deg,#b9883d,#f7e2ad)", "linear-gradient(90deg,#8f0f22,#ff5a6e)"
    s = A.scene(0); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("KENA SAMAN?", 290, 116, 0.0, "in"); T.f0(s); s.strike("RM300", 440, 220, 0.0, 2); s.txt("BAYAR *RM150*", 740, 128, 2, "slam"); s.txt("15 HARI JE!", 960, 124, 6, "slam", cls="rbox")
    def part(at, tr, a, b, col, price, off, tone, c1, c2, ptone=""):
        s = A.scene(at, tr); s.stage(y=1080, halo=(540, 760, 1100), tone=tone); s.txt(f"HARI *{a} - {b}*", 290, 124, 0.0, "slam"); T.days(s, 470, a, b, col, c1); s.txt(off, 650, 118, c2, "slam"); s.txt("CONTOH SAMAN RM300", 820, 40, c2, "fade", snd=False); s.txt(price, 880, 190, c2, "slam"); return s
    part(11, "slash", 1, 15, G, "~RM150~", "POTONG *50%*", "", 12, 16)
    part(20, "whip", 16, 30, Y, "*RM201*", "POTONG *33%*", "", 21, 26)
    part(31, "whip", 31, 60, R, "!RM300!", "BAYAR !PENUH!", "red", 0.1, 33)
    s = A.scene(35, "flash"); s.stage(y=1080, halo=(540, 760, 1100), tone="red"); s.txt("LEBIH !60 HARI?!", 290, 110, 0.0, "slam"); T.line(s, 480, ICO("doc", 130), "Mahkamah", "Boleh kena tindakan", 41, "red", h=230, size=74, tick="!"); T.line(s, 760, ICO("warn", 130), "Senarai hitam", "Urusan JPJ boleh tersekat", 43, "red", h=230, size=74, tick="!")
    s = A.scene(45, "slash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("SEMAK *MALAM NI*", 290, 104, 0.0, "slam"); T.line(s, 480, ICO("phone", 130), "MyJPJ", "Saman JPJ", 47, h=230, size=80); T.line(s, 760, ICO("phone", 130), "MyBayar PDRM", "Saman polis", 49, h=230, size=72); 
    s = A.scene(52, "flash"); s.stage(y=1080, halo=(540, 760, 1100)); s.txt("*SIMPAN* JADUAL NI", 285, 92, 0.0, "slam")
    for k, (a, b, t) in enumerate((("Hari 1 - 15", "50%", "green"), ("Hari 16 - 30", "33%", "gold"), ("Hari 31 - 60", "0%", "red"))): T.line(s, 430 + k * 180, ICO("calendar", 100), a, "Potongan" if k < 2 else "Bayar penuh", .12 + k * .12, t, h=160, size=62, tick=b)
    s.txt("HANTAR KAT KAWAN", 1010, 84, 53, "slam", cls="box")
    s = A.scene(59, "zoom"); s.cta("saga-marine-blue", 63, 64, 66, 63, (66, .15), kicker="NAK TANYA PASAL KERETA?", l2="*KAT BIO*", foot="LINK KAT BIO", form="Tanya aku", f=(("MODEL IDAMAN", "Saga / Bezza / Axia"), ("BAJET SEBULAN", "RM ___"), ("NO. WHATSAPP", "01_-___ ____")), btn="TANYA AKU")
COVER = dict(title="Saman RM300", pill="BAYAR RM150", sub="15 Hari Je", objs=[dict(img=KIT + "objs/saman.png", x=170, y=740, w=760, h=520)])
