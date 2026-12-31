import json, os
P = os.path.abspath(__import__("sys").argv[1])
BGM = "curious"
HOT = ["suv", "harga", "hint", "rm49,990", "rm89,800", "ama02", "adaptive", "cruise", "360", "petrol", "hybrid", "belum", "jangan", "deposit", "komen", "mention"]
CR = "Video: Proton (@protoncarsofficial)"
NOTE = [("suv", "hint", CR), ("saga", "tengah-tengah", "Harga atas jalan tanpa insurans, Semenanjung. Harga AMA02 belum diumumkan Proton."), ("dalam", "hybrid", CR + ". Spesifikasi akhir belum diumumkan."), ("harga#2", "mention", "Harga & varian AMA02 belum diumumkan Proton setakat 31 Dis 2026.")]
def build(A):
    FT = []
    def clip(s, src, at, d): FT.append(dict(src=src, t=round(s.s0 + at, 3), d=round(d, 3), x=70, y=562, w=940, h=508, look="white"))
    def slot(s, y, size, at, n=5):  # price reels that never stop
        cell = "".join(f'<div style="height:1em;line-height:1em">{(q*7+3)%10}</div>' for q in range(41)); box = lambda j: f'<div style="width:.62em;height:1em;overflow:hidden;background:#fff;color:#10141B;border:7px solid #10141B;border-radius:.12em;text-align:center"><div id="%%r{j}">{cell}</div></div>'
        i = s.el(f'<div style="display:flex;gap:.07em;align-items:center;justify-content:center;font-family:Anton;font-size:{size}px;line-height:1"><span style="color:{"#10141B" if s.lt else "#FFC629"};margin-right:.08em">RM</span>{box(0)}{box(1)}<span style="color:{"#10141B" if s.lt else "#fff"}">,</span>{box(2)}{box(3)}{box(4)}</div>', 40, y, 1000, size, at, "pop", z=7)
        for j in range(5): s.add(f'tl.fromTo("#{i}r{j}",{{yPercent:0}},{{yPercent:{-100*(30+j*2)/41:.2f},duration:{s.D:.2f},ease:"none"}},0);')
        s.fx("counter", at, .25); return i
    s = A.scene(tone="y"); s.plain(); s.txt("SUV BARU PROTON|_BERAPA HARGA?_", 236, 165, 0.0, "now"); s.car("ama02", 60, 640, 960, 0.0, "cut", bob=True); s.tw = [q.replace("{opacity:0},{opacity:1,duration:0.01", "{opacity:1},{opacity:1,duration:0.01") for q in s.tw]; slot(s, 1072, 168, 0.0)
    s = A.scene("aku", "zoom", "k"); s.plain(); s.txt("AKU BAGI|*HINT*", 300, 250, 0.0, "slam"); s.prop("mag", 330, 830, 420, .1, "pop", idle="swing")
    s = A.scene("saga", "bars", "k"); s.plain(); s.txt("SAGA *PALING ATAS*", 256, 150, 0.0, "slam"); s.car("saga-ruby-red", 100, 470, 880, .05, "left"); s.txt("VARIAN PREMIUM", 900, 62, "atas", "pop", cls="bx yb"); s.odo("49,990", 995, 240, "rm49,990")
    s = A.scene("x50", "whip", "n"); s.plain(); s.txt("X50 *PALING BAWAH*", 256, 150, 0.0, "slam"); s.car("x50-teal-bayou-green", 100, 460, 880, .05, "right"); s.txt("VARIAN EXECUTIVE", 910, 62, "bawah", "pop", cls="bx yb"); s.odo("89,800", 1005, 235, "rm89,800")
    s = A.scene("ama02", "check", "y"); s.plain(); s.txt("AMA02 `TENGAH-TENGAH?`", 246, 130, 0.0, "slam")       # price ladder
    step = lambda x, y, w, col, lab, at, c="#fff": s.el(f'<div style="position:absolute;inset:0;background:{col};border:8px solid #10141B;border-radius:22px 22px 0 0;display:flex;flex-direction:column;align-items:center;padding-top:22px;font-family:Anton;color:{c};line-height:1.15">{lab}</div>', x, y, w, 1230 - y, at, "up", z=4)
    t = lambda a, b, z=62: f'<div style="font-size:46px">{a}</div><div style="font-size:{z}px">{b}</div>'
    step(50, 1000, 310, "#10141B", t("SAGA", "RM49,990"), 0.0); step(720, 700, 310, "#10141B", t("X50", "RM89,800"), 0.0); step(375, 850, 330, "#F43B30", t("AMA02", "RM?", 150), "dijangka")
    s.car("saga-ruby-red", 40, 838, 330, .1, "pop", z=6); s.car("x50-teal-bayou-green", 710, 528, 330, .2, "pop", z=6); s.car("ama02", 345, 690, 390, "duduk", "drop", z=7); s.txt("DIJANGKA", 420, 100, "dijangka", "pop", x=60, w=560, cls="bx rb", rot=-4)
    s = A.scene("dalam", "bars", "k"); s.plain(); s.txt("DAH NAMPAK|DALAM *TEASER*", 226, 130, 0.0, "slam"); a, b = 1.45, 2.95; clip(s, "sisi", 0.0, a); clip(s, "dekat", a, min(1.35, b - a)); clip(s, "lampu", a + min(1.35, b - a), s.D - a - min(1.35, b - a)); s.flash(a, .5); s.flash(a + 1.35, .5)
    s.txt("ADAPTIVE CRUISE", 1118, 110, "adaptive", "slam", cls="bx yb", until=("kamera", 0.0)); s.txt("KAMERA 360", 1112, 120, "kamera", "slam", cls="bx rb")
    s = A.scene("ada", "whip", "n"); s.plain(); s.txt("ADA *2 PILIHAN*", 256, 180, 0.0, "slam"); s.prop("fuel", 70, 540, 430, .1, "left"); s.txt("PETROL", 1020, 150, "petrol", "pop", x=60, w=450, cls="bx rb"); s.prop("plug", 580, 540, 430, .3, "right"); s.txt("HYBRID", 1020, 150, "hybrid", "pop", x=570, w=450, cls="bx gb")
    s = A.scene("harga", "check", "w"); s.plain(); s.txt("HARGA RASMI", 256, 190, 0.0, "slam"); s.stamp("BELUM KELUAR", 130, 500, 170, "belum", -5); s.txt("JANGAN BAGI|!DEPOSIT!", 760, 165, "jangan", "slam", x=60, w=600, align="left"); s.prop("cash", 660, 790, 340, "jangan", "pop"); s.prop("x", 690, 810, 280, "deposit", "slam", idle="pulse", z=8)
    s = A.scene("komen", "zoom", "k"); s.plain(); s.txt("KOMEN *NOMBOR KAU*", 256, 150, 0.0, "slam"); s.bubble("RM 65,???", 70, 480, 620, .15, 120, .2); s.bubble("RM 72,???", 390, 700, 620, .5, 120, .7); s.txt("PALING DEKAT,|_AKU MENTION!_", 930, 140, "paling", "slam")
    s = A.scene("nak", "bars", "n"); s.plain(); s.txt("NAK TAHU|*DULU?*", 270, 230, 0.0, "slam"); s.prop("bell", 310, 780, 440, .05, "drop", idle="swing")
    A.cta("ama02", "bio", tag="PERCUMA!", model="AMA02", form="UPDATE HARGA")
    json.dump(FT, open(os.path.join(P, "footage.json"), "w"))
