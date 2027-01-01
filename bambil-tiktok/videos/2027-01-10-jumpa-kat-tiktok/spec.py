MAXD = 60
BGM = "warm"
HOT = ["tiktok", "kunci", "borang", "biru", "reply", "lulus", "loan", "okey", "lancarlah", "komen", "kelayakan", "proton", "nabil"]
NOTE = [(0, 72, "Kongsian customer sendiri. Pengalaman setiap orang boleh berbeza."), (73, None, "Kelulusan tertakluk kepada bank & profil.")]
def build(A):
    s = A.scene(tone="c"); s.txt("SAYA KENAL DIA|DARI *TIKTOK*", 870, 112, 0.0, "now"); s.tw = [q.replace("{opacity:0},{opacity:1,duration:0.01", "{opacity:1},{opacity:1,duration:0.01") for q in s.tw]
    s = A.scene(5, "bars", "y"); s.plain(); s.txt("DARI SCROLL", 250, 190, 0.0, "slam"); s.prop("phone", 70, 560, 430, .1, "left"); s.prop("key", 560, 560, 440, 10, "drop", idle="swing"); s.txt("`PEGANG KUNCI!`", 1040, 150, 10, "slam")
    s = A.scene(12, "check", "c"); s.txt("TENGOK *TIKTOK*", 970, 110, 13, "slam", until=17); s.txt("ISI *BORANG BIRU*", 970, 120, 17, "slam")
    s = A.scene(20, "zoom2", "c"); s.txt("ESOKNYA", 970, 120, 22, "slam", until=24); s.txt("AKU TERUS *REPLY*", 970, 120, 24, "slam")
    s = A.scene(29, "bars", "n"); s.plain(); s.txt("LOAN DIA|*MACAM MANA?*", 250, 180, 0.0, "slam"); s.prop("bank", 120, 680, 560, .1, "pop"); s.prop("q", 680, 640, 300, 32, "slam", idle="swing")
    s = A.scene(34, "check", "c"); s.stamp("LULUS!", 560, 300, 130, 37, 8, col=G, z=12); s.txt("TIBA-TIBA *DAH LULUS!*", 970, 104, 36, "slam")
    s = A.scene(40, "zoom2", "c"); s.txt("SEMUANYA *OKEY*", 970, 120, 42, "slam", until=46); s.txt("PERJALANAN *LANCAR*", 970, 112, 46, "slam")
    s = A.scene(48, "check", "c"); s.txt("NAK CARI *PROTON?*", 970, 112, 51, "slam", until=56); s.txt("CARI *NABIL!*", 950, 132, 58, "slam")
    s = A.scene(63, "brush", "k"); s.plain(); s.txt("DIA MULA DARI|*VIDEO MACAM NI*", 250, 150, 0.0, "slam"); s.who("dude", 130, 620, 640, 0.0, "up", "down", "think", "smile"); s.prop("phone", 560, 640, 400, .2, "pop", idle="swing")
    s = A.scene(73, "bars", "w"); s.plain(); s.txt("USHA PROTON *APA?*", 250, 150, 0.0, "slam"); s.car("saga-ruby-red", 40, 480, 560, .1, "left"); s.car("s70-marine-blue", 480, 690, 560, 75, "right"); s.car("x50-teal-bayou-green", 50, 900, 540, 76, "left"); s.stamp("KOMEN!", 590, 1010, 120, 78, -6)
    s = A.scene(79, "check", "k"); s.plain(); s.txt("NAK SEMAK|*KELAYAKAN?*", 260, 190, 0.0, "slam"); s.prop("docs", 250, 740, 480, .05, "pop"); s.prop("mag", 600, 860, 330, .2, "pop", idle="swing")
    A.cta("saga-snow-white", "bio", tag="PERCUMA!", model="Saga / S70")
