import tips as T
BGM = "punchy"
HOT = ["sign", "satu", "baru", "lama", "berubah", "baki", "berat", "2027", "awal", "penting", "tanyakan"]
NOTE = [("sejak", "cara#4", "Akta Sewa Beli (Pindaan) 2026, perjanjian baru mulai 1 Jun 2026."), ("cara#4", "tapi", "Rajah gambaran sahaja, bukan kadar sebenar."), ("tapi", "plan", "Tempoh peralihan sampai 31 Mac 2027. Ikut bank masing-masing.")]
def bars(s, y, hot, ht, at):   # 9 yearly bars: height = interest share
    for j, h in enumerate(ht):
        s.el(f'<div style="position:absolute;inset:0;background:{hot if h > .55 else "#FFC629"};border:7px solid #10141B;border-radius:14px 14px 0 0"></div>', 96 + j * 100, y + 460 - 460 * h, 84, 460 * h, at + j * .06, "up", snd=None if j % 3 else "pop", vol=.2)
    s.el('<div style="position:absolute;inset:0;background:#fff;border-radius:9px"></div>', 76, y + 460, 928, 14, 0.0, "fade", snd=None); s.txt("TAHUN 1", y + 490, 46, .1, "now", x=76, w=240, align="left", snd=False); s.txt("TAHUN 9", y + 490, 46, .1, "now", x=764, w=240, align="right", snd=False)
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("NAK SIGN|`LOAN KERETA?`", 250, 175, 0.0, "now", x=130, w=820); s.who("dude", 80, 640, 650, 0.0, "cut", "down", "think", "o", snd=None); s.prop("docs", 470, 690, 500, 0.0, "cut", snd=None); T.f0(s); s.stamp("TUNGGU DULU!", 400, 1130, 110, "tanya", -5)
    s = A.scene("satu", "zoom", "k"); s.plain(); s.txt("TANYA BANK|_1 SOALAN NI_", 260, 185, 0.0, "slam"); s.prop("q", 330, 740, 420, .1, "pop", idle="swing")
    s = A.scene("loan#2", "bars", "n"); s.plain(); s.txt("*\"LOAN AKU NI...\"*", 236, 120, 0.0, "pop"); s.bubble("KIRA CARA BARU?", 60, 430, 700, "kira", 100, .2); s.bubble("ATAU CARA LAMA?", 320, 660, 700, "atau", 100, .7); s.who("dude", 60, 850, 450, .05, "left", "down", "hold", "talk"); s.who("bank", 740, 850, 450, .05, "right", "think", "down", "o")
    s = A.scene("sejak", "whip", "k"); s.plain(); s.txt("MULA *1 JUN 2026*", 250, 150, 0.0, "slam"); s.prop("cal", 330, 460, 420, .1, "drop"); T.lab(s, "1", 330, 610, 420, 170, .5); s.txt("CARA KIRA FAEDAH|_DAH BERUBAH_", 950, 125, "cara", "slam")
    s = A.scene("cara#4", "bars", "k"); s.plain(); s.txt("~CARA BARU~", 236, 150, 0.0, "slam"); s.txt("FAEDAH IKUT BAKI YANG TINGGAL", 445, 70, "faedah", "pop"); bars(s, 640, "#2ECC71", [.62, .55, .48, .41, .34, .27, .2, .13, .07], .35)
    s = A.scene("cara#5", "bars", "k"); s.plain(); s.txt("!CARA LAMA!", 236, 150, 0.0, "slam"); s.txt("FAEDAH BERAT KAT TAHUN AWAL", 445, 70, "faedah", "pop"); bars(s, 640, "#F43B30", [1, .87, .74, .61, .46, .33, .22, .13, .06], .35); s.stamp("BERAT!", 610, 700, 130, "berat", 6)
    s = A.scene("tapi", "whip", "n"); s.plain(); s.txt("BANK MASIH BOLEH|GUNA !CARA LAMA!", 236, 140, 0.0, "slam"); s.prop("bank", 330, 570, 420, .15, "drop"); s.txt("SAMPAI 31 MAC 2027", 1070, 115, "sampai", "slam", cls="bx yb")
    s = A.scene("plan", "check", "w"); s.plain(); s.txt("NAK HABISKAN|LOAN *AWAL?*", 236, 165, 0.0, "slam"); s.tw = s.tw; s.prop("hourglass", 130, 700, 380, .1, "pop"); s.prop("cash", 560, 700, 380, .25, "pop"); s.stamp("PENTING NI!", 210, 1110, 130, "jawapan", -4)
    s = A.scene("nak#3", "zoom", "k"); s.plain(); s.txt("AKU TOLONG|*TANYAKAN*", 236, 185, 0.0, "slam"); s.prop("phone", 330, 720, 430, .05, "pop", idle="bob"); T.lab(s, "CARA<br>BARU<br>/LAMA?", 330, 805, 430, 56, .25)
    A.cta("saga-ruby-red", "bio", tag="PERCUMA!", model="Saga")
