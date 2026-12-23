BGM = "curious"
HOT = ["persona", "tamat", "s70", "lite", "carplay", "6", "500", "percuma"]
NOTE = [("persona#2", "jadi", "Sumber: Proton. 473,346 unit Persona sejak 2007."), ("harga", "6", "Harga atas jalan tanpa insurans. Tertakluk kepada harga semasa & kelulusan bank. Gambar untuk ilustrasi.")]
def build(A):
    s = A.scene(tone="k"); s.env("city", sun=(860, 560, 100)); s.txt("CARI *PERSONA*|BARU?", 262, 210, 0.0, "now"); s.who("dude", 110, 700, 590, 0.0, "cut", "down", "think", "o", "nod"); s.prop("mag", 420, 800, 260, .1, "pop", idle="swing"); s.stamp("DAH TAK ADA!", 120, 860, 180, ("dah", 0.0), -8)
    s = A.scene("persona#2", "bars", "w"); s.plain(); s.txt("PERSONA|!TERAKHIR!", 256, 190, 0.0, "slam"); s.prop("key", 90, 700, 420, ("diserahkan", 0.0), "left", idle="swing"); s.prop("cal", 580, 690, 420, .3, "right"); s.txt("BULAN 11", 1110, 110, ("sebelas", 0.0), "pop", cls="bx kb")
    s = A.scene("sembilan", "whip", "n"); s.plain(); s.odo("19", 262, 340, 0.0, .6, pre="", suf="TAHUN"); s.odo("473,346", 700, 260, "473,000", .9, pre=""); s.txt("UNIT DI JALAN RAYA", 1060, 110, "unit", "pop", cls="bx yb"); s.prop("trophy", 60, 470, 200, .3, "pop"); s.prop("trophy", 820, 470, 200, .4, "pop")
    s = A.scene("tamat", "zoom", "r"); s.plain(); s.txt("TAMAT.", 540, 330, 0.0, "slam")
    s = A.scene("jadi", "bars", "w"); s.env("showroom", sun=None); s.txt("SIAPA|*GANTI DIA?*", 256, 190, 0.0, "slam"); s.car("s70-marine-blue", 60, 760, 960, 0.0, "drop", dark=("ini", 0.0)); s.burst(540, 980, ("ini", 0.0), 700)
    s = A.scene("s70", "brush", "y"); s.plain(); s.txt("PROTON `S70 LITE`", 262, 180, 0.0, "slam"); s.car("s70-marine-blue", 60, 480, 960, 0.0, "left"); s.txt("HARGA BERMULA", 945, 74, "harga", "up"); s.odo("59,800", 1040, 210, "rm59,800", .7)
    s = A.scene("6", "check", "n"); s.plain(); s.txt("KAU DAPAT:", 252, 120, 0.0, "pop", cls="bx yb"); ys = [430 + j * 212 for j in range(4)]; s.slots(ys, 180)
    for j, (q, a, b) in enumerate((("6", "6 BEG UDARA", "airbag"), ("carplay", "CARPLAY WAYARLES", "screen"), ("amaran", "AMARAN TITIK BUTA", "sensor"), ("boot", "BOOT 500 LITER", "luggage"))): s.row(str(j + 1), a, ys[j], (q, 0.0), h=180, size=72, frm="left" if j % 2 == 0 else "right"); s.prop(b, 820, ys[j] - 6, 184, (q, .2), "pop", z=8)
    s = A.scene("sedan", "bars", "k"); s.env("kampung", drive=0, sun=(840, 540, 120)); s.txt("SEDAN KELUARGA|*VERSI BARU*", 256, 170, 0.0, "slam"); s.car("s70-snow-white", 220, 880, 800, 0.0, "right"); s.who("abah", 20, 700, 520, .1, "left", "wave", "down", "smile", "waveL"); s.who("kid", 210, 940, 340, .2, "left", "up", "up", "smile", "jump", z=6)
    s = A.scene("nak", "whip", "y"); s.plain(); s.txt("ANSURAN KAU|`BERAPA?`", 256, 200, 0.0, "slam"); s.who("mum", 390, 700, 580, 0.0, "up", "shrug", "shrug", "o", "nod"); s.prop("coin", 100, 760, 240, .15, "pop", idle="swing"); s.prop("coin", 750, 760, 240, .25, "pop", idle="swing")
    A.cta("s70-marine-blue", "percuma", model="S70 Lite", form="KIRA ANSURAN")
