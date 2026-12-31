import tips as T
BGM = "warm"
HOT = ["dokumen", "satu", "dua", "tiga", "ic", "lesen", "gaji", "kerajaan", "kwsp", "ssm", "sendiri", "screenshot", "lengkap"]
NOTE = [("semua", "screenshot", "Senarai asas. Bank boleh minta dokumen tambahan.")]
def build(A):
    s = A.scene(tone="y"); s.plain(); s.txt("DOKUMEN|`LOAN KERETA`", 250, 175, 0.0, "now", x=130, w=820); s.prop("docs", 330, 665, 400, 0.0, "cut", snd=None); T.f0(s)
    for j, c in enumerate(("satu", "dua", "tiga")): s.el(f'<div style="position:absolute;inset:0;background:#10141B;border:9px solid #fff;border-radius:34px;font-family:Anton;font-size:150px;line-height:176px;text-align:center;color:#FFC629">{j+1}</div>', 160 + j * 270, 1080, 220, 200, c, "slam")
    s = A.scene("semua", "bars", "k"); s.plain(); s.txt("SEMUA ORANG", 240, 170, 0.0, "slam"); s.prop("ic", 70, 520, 450, "ic", "left"); s.txt("IC", 1010, 120, "ic", "pop", x=70, w=450, cls="bx yb", snd=False); s.prop("lesen", 560, 520, 450, "lesen", "right"); s.txt("LESEN", 1010, 120, "lesen", "pop", x=560, w=450, cls="bx yb", snd=False)
    R = lambda s, j, n, t, c, sub="": s.row(n, t, 615 + j * 212, c, sub, h=178, size=88, tick="tick")
    s = A.scene("kumpulan#2", "whip", "n"); s.plain(); T.head(s, 1, "MAKAN|*GAJI*"); R(s, 0, "1", "SLIP GAJI", "slip", "3 bulan terkini"); R(s, 1, "2", "PENYATA BANK", "penyata", "3 bulan terkini"); R(s, 2, "3", "KWSP", "kwsp", "Penyata caruman")
    s = A.scene("kumpulan#3", "whip", "k"); s.plain(); T.head(s, 2, "KERJA|*KERAJAAN*"); R(s, 0, "1", "SLIP GAJI", "slip", "Yang terkini"); R(s, 1, "2", "SAH JABATAN", "pengesahan", "Pengesahan, kalau bank minta"); s.prop("doc", 410, 1040, 260, .3, "pop")
    s = A.scene("kumpulan#4", "whip", "n"); s.plain(); T.head(s, 3, "KERJA|*SENDIRI*"); R(s, 0, "1", "PENYATA BANK", "penyata", "6 bulan terkini"); R(s, 1, "2", "BORANG B", "borang", "Dengan resit cukai"); R(s, 2, "3", "SSM", "ssm", "Kalau ada")
    s = A.scene("screenshot", "check", "y"); s.plain(); s.txt("`SCREENSHOT!`", 236, 170, 0.0, "slam")
    for j, (a, b) in enumerate((("MAKAN GAJI", "Slip gaji 3 bln + penyata bank 3 bln + KWSP"), ("KERAJAAN", "Slip gaji + pengesahan jabatan"), ("KERJA SENDIRI", "Penyata 6 bln + Borang B & resit + SSM"))): s.row(str(j + 1), a, 470 + j * 190, .1 + j * .1, b, h=162, size=70)
    s.txt("HANTAR *LENGKAP* SEKALI", 1060, 100, "lengkap", "slam")
    s = A.scene("tak#2", "zoom", "k"); s.cta("saga-ruby-red", "bio", tag="PERCUMA!", model="Saga")
