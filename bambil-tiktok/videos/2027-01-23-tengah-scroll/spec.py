MAXD = 60
BGM = "curious"
HOT = ["scroll", "tiktok", "kelayakan", "loan", "whatsapp", "butang", "tekan", "mudah", "jawab", "lancar", "baik", "bila", "seminit", "proton", "nabil"]
NOTE = [(0, 73, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (74, None, "Kelulusan tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(tone="c"); i = s.txt("TENGAH *SCROLL* TIKTOK", 970, 92, 0.0, "now", until=6); s.tw = [q.replace("{opacity:0},{opacity:1,duration:0.01", "{opacity:1},{opacity:1,duration:0.01") for q in s.tw]; s.txt("NAMPAK|^SEMAK KELAYAKAN^", 860, 108, 6, "slam")
    s = A.scene(10, "zoom2", "c"); s.txt("ISI *BORANG*", 970, 124, 11, "slam", until=14); s.txt("AKU TERUS *WHATSAPP*", 970, 98, 14, "slam")
    s = A.scene(21, "bars", "y"); s.plain(); s.txt("1 BUTANG JE", 250, 210, 0.0, "slam"); s.el('<div style="height:100%;display:flex;align-items:center;justify-content:center;background:#1F6BFF;border:12px solid #fff;border-radius:60px;box-shadow:0 0 0 9px #10141B,14px 20px 0 9px rgba(0,0,0,.25);font-family:Anton;font-size:96px;color:#fff">SEMAK KELAYAKAN</div>', 110, 650, 860, 220, .1, "pop"); s.prop("hand", 610, 780, 330, 24, "up", z=12); s.fx("click-soft", (25, .1), .9); s.burst(620, 790, (25, .1), 420, 12)
    s = A.scene(26, "check", "c"); s.txt("BAGI DIA, *MUDAH*", 970, 120, 28, "slam")
    s = A.scene(30, "zoom2", "c"); s.txt("BANYAK DIA *TANYA*", 970, 114, 33, "slam")
    s = A.scene(37, "zoom2", "c"); s.txt("SEMUA AKU *JAWAB*", 970, 116, 40, "slam")
    s = A.scene(44, "bars", "n"); s.plain(); s.txt("TANYA *BANYAK PUN*", 250, 140, 0.0, "slam"); s.bubble("REBAT ADA?", 60, 470, 560, .1, 86, .2); s.bubble("BULANAN BERAPA?", 330, 680, 690, .45, 86, .7); s.txt("AKU JAWAB!", 940, 170, 47, "slam", cls="bx yb")
    s = A.scene(50, "check", "c"); s.txt("SEMUA LAYANAN *BAIK*", 970, 100, 52, "slam")
    s = A.scene(55, "zoom2", "c"); s.txt("NAK CARI *PROTON?*", 970, 112, 58, "slam", until=65); s.txt("*PM NABIL!*", 950, 136, 65, "slam", until=71); s.txt("URUSAN *LANCAR*", 970, 124, 71, "slam")
    s = A.scene(74, "brush", "k"); s.plain(); s.txt("DIA TENGAH SCROLL", 250, 150, 0.0, "slam"); s.txt("*MACAM KAU!*", 430, 190, 77, "slam"); s.who("dude", 130, 690, 580, 0.0, "up", "down", "think", "smile"); s.prop("phone", 560, 720, 380, .2, "pop", idle="swing"); s.stamp("KAU BILA?", 500, 1080, 120, 80, -6)
    s = A.scene(83, "check", "w"); s.plain(); s.txt("NAK SEMAK|*KELAYAKAN?*", 260, 190, 0.0, "slam"); s.prop("docs", 250, 740, 480, .05, "pop"); s.prop("mag", 600, 860, 330, .2, "pop", idle="swing")
    A.cta("saga-marine-blue", "je", tag="SEMINIT JE!", model="Saga / S70")
