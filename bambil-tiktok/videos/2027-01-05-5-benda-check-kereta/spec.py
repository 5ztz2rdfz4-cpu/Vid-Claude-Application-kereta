BGM = "curious"
HOT = ["jangan", "cat", "calar", "tayar", "lampu", "skrin", "casis", "geran", "simpan"]
NOTE = []
def build(A):
    s = A.scene(tone="r"); s.plain(); s.txt("JANGAN AMBIL|_KUNCI DULU!_", 256, 200, 0.0, "now"); s.prop("key", 120, 730, 520, 0.0, "cut", idle="swing"); s.prop("x", 560, 760, 380, .25, "slam", idle="pulse", z=8)
    s = A.scene("check", "zoom", "k"); s.plain(); s.txt("CHECK|*5 BENDA* NI", 300, 230, 0.0, "slam"); s.car("saga-snow-white", 110, 840, 860, 0.0, "left")
    s = A.scene("satu", "bars", "y"); s.plain(); s.txt("`1` CAT KELILING", 256, 165, 0.0, "slam"); s.car("saga-ruby-red", 40, 560, 1000, 0.0, "left"); s.prop("torch", 60, 900, 380, ("cari", 0.0), "left", idle="swing", z=8); s.stamp("CALAR?", 520, 1080, 150, "calar", -6)
    s = A.scene("dua", "whip", "n"); s.plain(); s.txt("_2_ TAYAR & RIM", 256, 165, 0.0, "slam")
    for j, (x, y) in enumerate(((130, 460), (570, 460), (130, 870), (570, 870))): s.prop("wheel", x, y, 380, ("tayar", j * .13), "left" if j % 2 == 0 else "right", idle="spin"); s.prop("tick", x + 130, y + 130, 130, ("empat", j * .12), "pop", z=8, idle=None)
    s = A.scene("tiga", "whipl", "w"); s.plain(); s.txt("`3` BUKA SATU-SATU", 256, 150, 0.0, "slam")
    for j, (q, a, b) in enumerate((("lampu", "LAMPU", "lamp"), ("tingkap", "TINGKAP", "tick"), ("aircond", "AIRCOND", "tick"))): s.row('<div style="width:14px"></div>', a, 470 + j * 268, (q, 0.0), h=220, size=120, inv=True, frm="left" if j % 2 == 0 else "right"); s.prop(b, 760, 472 + j * 268, 210, (q, .25), "pop", z=8)
    s = A.scene("empat", "bars", "y"); s.plain(); s.txt("`4` SKRIN & KAMERA", 256, 150, 0.0, "slam"); s.prop("screen", 60, 460, 460, .2, "left"); s.prop("cam", 560, 460, 460, .55, "right"); s.el('<div style="width:100%;height:100%;border-radius:50%;background:#1F6BFF;border:12px solid #fff;display:flex;align-items:center;justify-content:center"><svg width="150" height="190" viewBox="0 0 100 130"><path d="M20 38 L78 92 L50 118 V12 L78 38 L20 92" fill="none" stroke="#fff" stroke-width="11" stroke-linejoin="round" stroke-linecap="round"/></svg></div>', 400, 940, 280, 280, ("bluetooth", -.3), "pop", idle="pulse")
    s = A.scene("lima", "brush", "k"); s.plain(); s.txt("_5_ NOMBOR CASIS", 256, 165, 0.0, "slam"); s.txt("PM2 XXXX XXXX", 520, 130, ("nombor", 0.0), "pop", cls="bx wb"); s.prop("doc", 330, 760, 420, ("kena", 0.0), "up"); s.txt("~SAMA DENGAN GERAN~", 1160, 105, ("sama", 0.0), "slam", z=8)
    s = A.scene("kalau", "zoom", "r"); s.plain(); s.txt("ADA MASALAH?|_CAKAP TERUS!_", 256, 185, 0.0, "slam"); s.who("dude", 110, 700, 590, .1, "left", "down", "up", "angry", "waveR"); s.bubble("JANGAN|BALIK DULU!", 420, 740, 600, ("jangan", 0.0), 130, .12)
    s = A.scene("simpan", "whip", "y"); s.plain(); s.txt("`SIMPAN`|VIDEO NI", 300, 270, 0.0, "slam"); s.el('<svg width="300" height="360" viewBox="0 0 100 120"><path d="M14 8 H86 V112 L50 84 L14 112z" fill="#F43B30" stroke="#10141B" stroke-width="8" stroke-linejoin="round"/></svg>', 390, 930, 300, 340, .15, "drop", idle="pulse")
    s = A.scene("nak", "bars", "n"); s.env("showroom", sun=None); s.txt("NAK ORANG YANG|*CHECK SEKALI?*", 256, 170, 0.0, "slam"); s.who("dude", 190, 720, 580, 0.0, "left", "down", "wave", "smile", "waveR"); s.who("sa", 600, 720, 580, .15, "right", "wave", "hold", "smile", "waveL")
    A.cta("saga-ruby-red", 1.3, tag="PERCUMA!", form="NAK BELI KERETA")
