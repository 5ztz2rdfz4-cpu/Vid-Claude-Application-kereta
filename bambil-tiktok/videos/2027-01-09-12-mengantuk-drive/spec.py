import tips as T, noon as N
BGM = "curious"
HOT = ["mengantuk", "tingkap", "radio", "tak", "sekejap", "tidur", "tiga", "sembilan", "puluh", "tertutup", "r&r", "kopi", "rumah", "hantar"]
NOTE = [("terlelap", "yang", "Kira pada 110 km/j: 30.6 meter sesaat."), ("yang", "lambat", "Nasihat umum (NHTSA). Kalau masih mengantuk, jangan drive.")]
def build(A):
    def lids(s, at=0.0):  # eyelids closing over the frame
        for k, (y, f) in enumerate(((0, -1), (960, 1))): i = s.el('<div style="position:absolute;inset:0;background:#000"></div>', 0, y, 1080, 960, at, "cut", snd=None, z=20); s.add(f'tl.fromTo("#{i}",{{y:{960*f}}},{{y:{620*f},duration:.5,ease:"sine.inOut",yoyo:true,repeat:{max(1,int(s.D/.5))},immediateRender:true}},{s.L(at):.3f});')
    s = A.scene(tone="n"); s.env("road", drive=420); s.txt("MENGANTUK|*MASA DRIVE?*", 236, 180, 0.0, "now"); s.car("saga-snow-white", 130, 760, 820, 0.0, "cut", rumble=True, sweep=None, snd=False); s.bubble("ZZZ...", 590, 600, 380, 0.0, 150, .2); T.f0(s)
    s = A.scene("buka", "bars", "k"); s.plain(); s.txt("ORANG SELALU *BUAT:*", 246, 125, 0.0, "slam"); s.row("1", "BUKA TINGKAP", 450, "buka", h=200, size=108, tick="x"); s.row("2", "KUATKAN RADIO", 690, "kuatkan", h=200, size=108, tick="x"); s.stamp("TAK JALAN!", 150, 980, 180, "tak", -6)
    s = A.scene("kau", "whip", "y"); s.plain(); s.txt("SEGAR *SEKEJAP* JE", 250, 140, 0.0, "slam", until="tapi"); s.txt("OTAK KAU|`NAK TIDUR`", 240, 185, "tapi", "slam"); s.who("dude", 290, 670, 620, 0.0, "up", "think", "down", "o", act="nod")
    s = A.scene("terlelap", "zoom", "k"); s.plain(False); s.txt("TERLELAP *3 SAAT*", 250, 145, 0.0, "slam", z=25); s.odo("90", 480, 360, "sembilan", .9, pre="", suf="METER", z=25); s.car("saga-snow-white", 200, 900, 680, .1, "left", rumble=True, sweep=None, z=22)
    s = A.scene("dengan", "cut", "k"); s.env("road", drive=700); s.txt("!MATA TERTUTUP!", 560, 150, "mata", "slam", z=30); lids(s)
    s = A.scene("yang", "check", "y"); s.plain(); s.txt("YANG ~JALAN:~", 250, 160, 0.0, "slam"); s.row("1", "BERHENTI R&R", 480, "berhenti", "Parking tempat terang", h=190, size=104, tick="tick"); s.row("2", "MINUM KOPI", 710, "minum", "Ambil masa nak berkesan", h=190, size=104, tick="tick"); s.row("3", "TIDUR 15-20 MINIT", 940, "tidur", "Pasang alarm", h=190, size=104, tick="tick"); s.txt("BARU SAMBUNG", 1165, 90, "baru", "pop", cls="bx gb")
    s = A.scene("lambat", "bars", "n"); s.env("home"); s.txt("LAMBAT, *TAKPE*", 250, 150, 0.0, "slam", until="kat#2"); s.txt("ADA ORANG|*TUNGGU KAU*", 240, 175, "kat#2", "slam"); s.who("mum", 250, 720, 540, .05, "up", "wave", "down", "smile", act="waveL"); s.who("kid", 560, 800, 460, .15, "up", "up", "up", "smile", act="jump")
    s = A.scene("hantar", "whip", "y"); s.plain(); s.txt("HANTAR KAT|`KAKI DRIVE MALAM`", 240, 165, 0.0, "slam"); N.phone(s, 100, 640, 480, "REHAT DULU BRO!"); s.prop("teh", 580, 720, 400, .15, "pop", idle="swing")
    A.cta("saga-snow-white", "bio", tag="TANYA JE!", model="Saga", form="TANYA AKU")
