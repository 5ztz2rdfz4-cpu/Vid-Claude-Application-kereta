BGM = "punchy"
HOT = ["lima", "sa", "silap", "bank", "susah", "satu", "betul", "lengkap"]
NOTE = []
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("SUBMIT `5 SA`|SEKALI?", 256, 220, 0.0, "now"); xs = [20, 215, 410, 605, 800]
    for j in range(5): s.who("sa", xs[j], 760 + (j % 2) * 30, 520, 0.0 if j < 3 else .1 * j, "cut" if j < 3 else "up", "hold", "up" if j % 2 else "point", "talk", "jump" if j % 2 else "nod")
    s = A.scene("kau", "whip", "n"); s.env("home", sun=None); s.who("red", 90, 660, 630, 0.0, "left", "down", "think", "smile", "nod"); s.bubble("LAGI CEPAT|LULUS KAN?", 380, 380, 620, ("lagi", 0.0), 120, .15); s.prop("bolt", 660, 780, 260, ("cepat", 0.0), "pop", idle="jit")
    s = A.scene("silap", "zoom", "r"); s.plain(); s.txt("SILAP!", 380, 340, 0.0, "slam"); s.prop("x", 370, 830, 340, .1, "slam", idle="pulse")
    s = A.scene("setiap", "bars", "k"); s.env("bank", sun=None); s.txt("BANK BOLEH|_NAMPAK_", 256, 200, ("bank", 0.0), "slam"); s.who("bank", 140, 700, 590, 0.0, "left", "down", "hold", "flat", "nod"); s.prop("doc", 560, 760, 300, ("permohonan", 0.0), "right"); s.prop("mag", 640, 840, 320, ("nampak", 0.0), "spin", idle="swing", z=8)
    s = A.scene("bila", "check", "w"); s.plain(); s.txt("!5 MASUK! SERENTAK", 256, 160, 0.0, "slam"); s.prop("bank", 340, 860, 400, 0.0, "up", idle=None)
    for j in range(5): s.prop("doc", 40 + j * 200, 480 + (j % 2) * 60, 190, ("lima", j * .09), "drop", rot=(-12, 8, -4, 10, -8)[j], idle="jit", vol=.2)
    s.prop("q", 740, 960, 220, ("tertanya", 0.0), "spin", idle="swing", z=8); s.prop("q", 120, 960, 220, ("tertanya", .15), "spin", idle="swing", z=8)
    s = A.scene("kenapa", "whip", "n"); s.env("bank", sun=None); s.who("bank", 640, 660, 630, 0.0, "right", "think", "hip", "angry", "shake"); s.bubble("KENAPA|MOHON BANYAK|SANGAT?", 80, 340, 660, .1, 120, .8)
    s = A.scene("peluang", "bars", "k"); s.plain(); s.txt("PELUANG KAU", 262, 180, 0.0, "slam"); i = s.el('<svg width="860" height="560" viewBox="0 0 860 560" style="overflow:visible"><path d="M40 60 L240 150 L380 120 L560 340 L790 480" fill="none" stroke="#fff" stroke-width="44" stroke-linecap="round" stroke-linejoin="round"/><path id="%%p" d="M40 60 L240 150 L380 120 L560 340 L790 480" fill="none" stroke="#F43B30" stroke-width="28" stroke-linecap="round" stroke-linejoin="round" stroke-dasharray="1200" stroke-dashoffset="1200"/><path id="%%a" d="M806 400 L812 500 L712 494" fill="none" stroke="#F43B30" stroke-width="28" stroke-linecap="round" stroke-linejoin="round"/></svg>', 110, 520, 860, 560, .05, "fade")
    s.to(f"#{i}p", "strokeDashoffset:0", .7, .2, "power2.in"); s.ft(f"#{i}a", "scale:0", "scale:1", .2, .85); s.stamp("LAGI SUSAH", 220, 1060, 150, ("susah", -.1), -5)
    s = A.scene("cara", "zoom", "y"); s.plain(); s.txt("CARA|~BETUL?~", 380, 300, 0.0, "slam")
    s = A.scene("pilih", "bars", "w"); s.plain(); s.txt("BUAT MACAM NI", 252, 120, 0.0, "pop", cls="bx kb"); ys = [440 + j * 268 for j in range(3)]; s.slots(ys, 220)
    for j, (q, a, z, b) in enumerate((("pilih", "SATU SA JE", "Jangan sebar nama", "tick"), ("bagi", "DOKUMEN LENGKAP", "Sekali hantar", "docs"), ("biar", "DIA SUSUN BANK", "Ikut profil kau", "bank"))): s.row(str(j + 1), a, ys[j], (q, 0.0), z, h=220, size=84, frm="left" if j % 2 == 0 else "right", inv=True); s.prop(b, 810, ys[j] - 4, 210, (q, .25), "pop", z=8)
    s = A.scene("satu#2", "brush", "k"); s.env("road", drive=480, sun=(860, 560, 90)); s.txt("1 ORANG URUS|*1 JALAN*", 256, 180, 0.0, "slam"); s.car("saga-ruby-red", 60, 780, 960, 0.0, "left", rumble=True); s.prop("tick", 780, 640, 220, ("jalan", 0.0), "pop", idle="pulse", z=8)
    s = A.scene("nak", "whip", "n"); s.env("showroom", sun=None); s.txt("NAK MULA|DENGAN *BETUL?*", 256, 190, 0.0, "slam"); s.who("dude", 190, 700, 590, 0.0, "left", "down", "wave", "smile", "waveR"); s.who("sa", 600, 700, 590, .1, "right", "wave", "hold", "smile", "waveL")
    A.cta("saga-ruby-red", "semak", tag="AKU SEMAK DULU")
