import tips as T
BGM = "curious"
HOT = ["melayu", "faham", "aisyah", "tingkap", "tujuh", "empat", "ribu", "pertama", "dunia", "komen", "test", "drive"]
NOTE = [("nama", "cakap#2", "Skrin Proton X50. Sumber: Proton, Julai 2025."), ("tujuh", "mak", "Sumber: kenyataan Proton, Julai 2025."), ("kau#3", None, "Ilustrasi. Tanya SA untuk fungsi setiap varian.")]
def build(A):
    def pintu(s, at):
        i = s.el(T.door(), 190, 640, 660, 540, 0.0, "cut", snd=None); s.add(f'tl.fromTo("#{i}gs",{{y:0}},{{y:250,duration:.55,ease:"power2.inOut"}},{s.L(at)+.1:.3f});'); s.fx("whoosh", at, .4); return i
    s = A.scene(tone="y"); s.plain(); s.txt("KAU CAKAP|`MELAYU`", 240, 175, 0.0, "now"); s.car("x50-teal-bayou-green", 90, 680, 900, 0.0, "cut", sweep=.4, snd=False); T.f0(s); s.txt("KERETA NI *FAHAM!*", 1095, 125, "kereta", "slam", cls="bx kb"); s.stamp("SERIUS!", 560, 640, 120, "serius", 7)
    s = A.scene("nama", "zoom", "k"); s.plain(); s.txt("NAMA DIA|*AISYAH*", 240, 185, 0.0, "slam"); s.photo("x50-skrin-0", 90, 670, 900, 470, .1, label="PROTON X50 BARU", pos="50% 45%", frm="up"); T.wave(s, 1175, "aisyah", h=110)
    s = A.scene("cakap#2", "whip", "n"); s.plain(); s.bubble("BUKA TINGKAP", 110, 260, 860, "buka", 130, .25); pintu(s, "tingkap"); s.stamp("DIA FAHAM", 330, 1090, 110, "faham", -5, col="#1F9D55")
    s = A.scene("cakap#3", "whip", "k"); s.plain(); s.bubble("BUKAKAN TINGKAP", 110, 260, 860, "bukakan", 130, .6); pintu(s, "tingkap"); s.stamp("FAHAM JUGA!", 330, 1090, 110, "faham", 5, col="#1F9D55")
    s = A.scene("tujuh", "bars", "y"); s.plain(); s.txt("`7 BULAN`|PROTON SIAPKAN", 240, 175, 0.0, "slam", until="lebih"); s.prop("cal", 320, 680, 440, .1, "pop", until="lebih"); s.el('<div style="font-family:Anton;font-size:230px;line-height:1;color:#10141B;text-align:center">7</div>', 320, 830, 440, None, .3, "slam", until="lebih", z=7); s.txt("LEBIH|`4,000 CARA`", 240, 190, "lebih", "slam"); s.txt("KITA BERCAKAP", 670, 105, "cara", "slam", cls="bx kb"); s.crowd("orang", 850, 420)
    s = A.scene("proton#3", "zoom", "k"); s.plain(); s.txt("*PERTAMA*|DI DUNIA", 240, 200, "pertama", "slam", until="mak"); s.txt("PROTON KATA...", 250, 130, 0.0, "slam", until="pertama"); s.txt("DALAM BAHASA MELAYU", 1110, 100, "dalam", "slam", cls="bx yb", until="mak"); s.car("x50-snow-white", 110, 720, 860, .1, "left", until="mak"); s.txt("MAK NAIK PUN", 240, 150, "mak", "slam"); s.txt("_TAK PAYAH SPEAKING_", 430, 115, "tak", "slam"); s.who("mak", 360, 620, 640, "mak", "up", "up", "hold", "talk")
    s = A.scene("kau#3", "check", "n"); s.plain(); s.txt("SURUH AISYAH|*BUAT APA?*", 240, 165, 0.0, "slam"); s.bubble("PASANG LAGU", 60, 640, 560, .25, 90, .2); s.bubble("SEJUKKAN KERETA", 400, 830, 620, .5, 90, .7); s.txt("*KOMEN!*", 975, 120, "komen", "slam", x=40, w=1000); T.follow(s, ("komen", .2), 1125, "FOLLOW BAM BIL")
    A.cta("x50-teal-bayou-green", "bio", tag="TEST DRIVE", model="X50", form="BOOK TEST DRIVE")
