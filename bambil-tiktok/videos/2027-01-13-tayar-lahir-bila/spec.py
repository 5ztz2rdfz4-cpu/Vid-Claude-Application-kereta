import tips as T
BGM = "punchy"
HOT = ["tayar", "bila", "dot", "empat", "minggu", "tahun", "3522", "2022", "semak", "simpan", "komen", "umur"]
NOTE = [("contoh", "nak", "Contoh kod: 3522 = minggu 35, tahun 2022.")]
def build(A):
    side = lambda s, code="3522", hot=False: s.el(T.tyre(code, hot), 0, 625, 1080, 700, 0.0, "cut", snd=None, z=3)
    s = A.scene(tone="y"); s.plain(); s.txt("TAYAR NAMPAK|`ELOK`", 250, 165, 0.0, "now", x=150, w=780, until="tapi"); side(s, hot=True); T.f0(s); s.txt("LAHIR TAHUN|!BILA?!", 236, 190, "tapi", "slam")
    s = A.scene("pergi", "bars", "k"); s.plain(); s.txt("TENGOK *TEPI TAYAR*", 236, 140, 0.0, "slam", until="cari"); side(s); s.txt("CARI TULISAN|*DOT*", 236, 170, "cari", "slam"); s.prop("mag", 60, 800, 330, "tulisan", "pop", idle="swing", z=8)
    s = A.scene("tengok", "zoom", "k"); s.plain(); s.txt("*4 NOMBOR* HUJUNG", 236, 150, 0.0, "slam"); T.boxes(s, "3522", 560, at=.15); s.txt("MINGGU", 880, 120, "minggu", "slam", x=60, w=470, cls="bx rb"); s.txt("TAHUN", 880, 120, "tahun", "slam", x=560, w=470, cls="bx bb"); s.prop("wheel", 420, 1040, 240, .3, "pop")
    s = A.scene("contoh", "bars", "n"); s.plain(); s.txt("CONTOH *3522*", 236, 160, 0.0, "slam"); T.boxes(s, "3522", 480, 190, cues=["3522", ("3522", .5), ("3522", 1.05), ("3522", 1.4)]); s.prop("cal", 90, 780, 300, "minggu", "pop"); T.lab(s, "35", 90, 885, 300, 120, ("minggu", .15)); s.txt("MINGGU KE-35", 800, 120, "minggu", "slam", x=410, w=620, cls="bx rb"); s.txt("TAHUN 2022", 1000, 120, "tahun", "slam", x=410, w=620, cls="bx bb")
    s = A.scene("nak", "whip", "w"); s.plain(); s.txt("BELI TAYAR BARU?", 236, 150, 0.0, "slam"); s.prop("wheel", 100, 520, 430, .1, "left", idle="swing"); s.prop("mag", 560, 540, 400, "semak", "pop", idle="swing"); s.txt("SEMAK DULU|_SEBELUM PASANG_", 980, 130, "semak", "slam")
    s = A.scene("simpan", "zoom", "k"); s.plain(); s.txt("_SIMPAN!_", 250, 190, 0.0, "slam"); s.txt("TUNJUK KAT KEDAI", 480, 105, "tunjuk", "pop"); s.prop("phone", 320, 690, 440, .1, "up", idle="bob"); T.lab(s, "DOT<br>3522", 320, 800, 440, 74, .4)
    s = A.scene("sekarang", "check", "y"); s.plain(); s.txt("KOMEN|`4 NOMBOR` KAU", 236, 160, 0.0, "slam"); s.bubble("2423?", 70, 600, 480, "komen", 130, .2); s.bubble("0819?", 530, 790, 480, ("komen", .4), 130, .7); s.txt("AKU BAGITAHU|!UMUR DIA!", 1010, 125, "aku", "slam")
    s = A.scene("nak#2", "bars", "n"); s.plain(); s.txt("ADA|*SOALAN?*", 250, 210, 0.0, "slam"); s.prop("speech", 330, 760, 420, .05, "pop", idle="bob"); T.lab(s, "?", 330, 820, 420, 170, .2)
    A.cta("saga-ruby-red", "bio", tag="TANYA JE!", model="Saga", form="TANYA AKU")
