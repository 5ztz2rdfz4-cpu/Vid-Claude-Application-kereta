#!/usr/bin/env python3
"""Build the B-roll / delivery recording guide (HTML slides -> PDF)."""
import pathlib, sys

D = pathlib.Path(__file__).parent
OUT = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else D / "guide.pdf"

# (no, nama, img, lensa/angle, gerakan, rakam_s, guna_s, tip)
SHOTS = {
 "LUAR KERETA": [
  ("01", "HERO DEPAN (HOOK)", "hero", "0.5x · telefon paras lutut / hampir lantai", "Tolak perlahan ke depan ke arah kereta", 6, 2.5, "Shot pertama = hook. Tinggal ruang kosong atas kereta untuk tulisan 3D."),
  ("02", "LAMPU DEPAN", "headlamp", "1x / 2x · rapat ke lampu", "Slide kiri → kanan perlahan", 5, 1.5, "Hidupkan lampu / DRL dulu. Lagi cantik waktu redup."),
  ("03", "LOGO & GRILLE", "badge", "1x · paras logo", "Push-in perlahan ke logo", 5, 1.5, "Pastikan logo fokus (tekan lama skrin)."),
  ("04", "RIM / TAYAR", "rim", "0.5x · rendah, sisi tayar", "Slide melepasi tayar sampai skrin gelap", 5, 1.5, "Akhir gelap = saya boleh buat transition 'wipe tayar'."),
  ("05", "GARIS BADAN SISI", "sideline", "1x · paras pinggang", "Jalan selari sepanjang badan kereta", 6, 2.0, "Jalan perlahan gaya 'ninja' — lutut bengkok sikit."),
  ("06", "LAMPU BELAKANG", "taillight", "1x · rendah, bucu belakang", "Slide perlahan / pegang diam", 5, 1.5, "Lampu belakang mesti ON (tekan brek / lampu)."),
  ("07", "BELAKANG 3/4", "rear", "0.5x · rendah, sudut belakang", "Muncul dari belakang tiang / tayar kereta lain", 5, 2.0, "Mula tertutup → reveal kereta. Ini transition semula jadi."),
 ],
 "DALAM KERETA": [
  ("08", "BUKA PINTU → REVEAL", "interior", "0.5x · dari luar pintu", "Buka pintu, kamera masuk perlahan", 5, 2.0, "Kemaskan dalam kereta dulu — buang plastik & barang."),
  ("09", "STERENG + DASHBOARD", None, "0.5x · dari seat penumpang", "Slide kiri → kanan merentas dashboard", 5, 1.5, "Hidupkan enjin supaya meter & skrin menyala."),
  ("10", "DETAIL: SKRIN / GEAR / BUTANG", None, "1x / 2x · rapat", "Push-in perlahan atau pegang diam", 4, 1.5, "Pilih 2–3 feature paling 'jual' (skrin, start button, aircond)."),
  ("11", "SEAT & RUANG BELAKANG", None, "0.5x · dari pintu belakang", "Pegang diam / slide perlahan", 4, 1.5, "Tunjuk ruang kaki & seat bersih."),
 ],
 "POV & DELIVERY": [
  ("12", "POV TUNJUK KERETA (TULISAN 3D)", "pov3d", "1x · paras dada, tangan masuk frame", "Tangan tunjuk ke kereta, gerak sangat perlahan", 6, 3.0, "Tahan stabil 3–4 saat. Saya letak tulisan 3D (model / harga / warna) di sini."),
  ("13", "SERAH KUNCI (CLOSE-UP)", None, "1x / 2x · rapat pada tangan", "Pegang diam, kunci bertukar tangan", 5, 2.0, "Delivery sahaja. Kalau customer tak nak muka, tangan pun cukup."),
  ("14", "CUSTOMER + KERETA", None, "0.5x · lebar, nampak kereta penuh", "Pegang diam / orbit perlahan", 6, 3.0, "Salam, pose, lambai tangan. MINTA IZIN customer dulu."),
  ("15", "KERETA KELUAR / BERGERAK", "lowside", "0.5x · rendah, tepi jalan keluar", "Pegang diam, biar kereta lalu depan kamera", 8, 3.0, "Kereta lalu dekat kamera = rasa laju & gempak."),
  ("16", "PENUTUP (LATAR CTA)", None, "0.5x · lebar, showroom / kereta", "Pegang diam 6 saat", 6, 4.0, "Latar untuk logo Salam Automobile + ajak follow."),
 ],
}

def img(name, cls="shotimg"):
    if not name:
        return f'<div class="{cls} noimg"><span>Rakam ikut<br>arahan</span></div>'
    return f'<div class="{cls}" style="background-image:url(img/{name}.jpg)"></div>'

def shot_card(s):
    no, nama, im, ang, mv, rk, gn, tip = s
    return f'''<div class="shot">{img(im)}
  <div class="sbody"><div class="shead"><span class="no">{no}</span><span class="sname">{nama}</span></div>
   <div class="row"><b>ANGLE</b>{ang}</div><div class="row"><b>GERAK</b>{mv}</div>
   <div class="pills"><span class="pill rk">RAKAM {rk} s</span><span class="pill gn">GUNA ±{gn:g} s</span></div>
   <div class="tip">{tip}</div></div></div>'''

def page(inner, n, cls=""):
    return f'''<section class="page {cls}"><div class="glow"></div>
<img class="logo" src="img/full_ondark.png">{inner}<div class="pn">{n:02d}</div></section>'''

pages = []
# 1 cover
pages.append(f'''<section class="page cover"><div class="glow"></div>
<img class="clogo" src="img/full_ondark.png">
<div class="kicker">PANDUAN RAKAMAN</div>
<div class="t3d">B-ROLL<br>&amp; DELIVERY</div>
<div class="csub">Video kereta <b>≤ 40 saat</b> · tanpa suara · muzik gempak · tulisan 3D</div>
<div class="cgrid">{img("hero","ci")}{img("rimwipe","ci")}{img("pov3d","ci")}</div>
<div class="cfoot">Untuk rakaman esok · baca sekali, simpan dalam telefon</div></section>''')

# 2 formula
seg = [("0–3 s","HOOK","Hero depan + tulisan 3D",3,"#f3c64e"),
       ("3–14 s","LUAR","Lampu, logo, rim, sisi, belakang",11,"#d9a93a"),
       ("14–21 s","DALAM","Pintu, dashboard, skrin, seat",7,"#b98a2c"),
       ("21–27 s","POV 3D","Tunjuk kereta + info harga/spec",6,"#e8b847"),
       ("27–35 s","DELIVERY","Kunci, customer, kereta keluar",8,"#c99a33"),
       ("35–40 s","CTA","Logo + tagline + FOLLOW",5,"#ffffff")]
bars = "".join(f'<div class="seg" style="flex:{w};background:{c}"></div>' for *_, w, c in seg)
rows = "".join(f'<div class="frow"><span class="ft">{t}</span><span class="fn" style="color:{c}">{n}</span><span class="fd">{d}</span></div>' for t, n, d, w, c in seg)
pages.append(page(f'''<h1>FORMULA <span>40 SAAT</span></h1>
<p class="lead">Tiada suara. Muzik yang bawa video. Setiap potongan jatuh atas <b>beat</b> lagu — setiap shot hanya <b>1–2 saat</b> dalam video akhir.</p>
<div class="bar">{bars}</div>{rows}
<div class="note">Video B-roll stok (bukan delivery)? Ganti bahagian DELIVERY dengan lebih banyak shot POV 3D (spec, warna, harga bulanan) + kereta bergerak.</div>''', 2))

# 3 settings
chk = [("Rakam <b>MENEGAK 9:16</b>", "Jangan landscape."),
       ("<b>4K 60fps</b> (atau 1080p 60fps)", "60fps = saya boleh buat slow-mo yang smooth."),
       ("<b>HDR Video: OFF</b>", "iPhone: Settings › Camera › Record Video. Warna lebih konsisten bila edit."),
       ("<b>Grid: ON</b>", "Senang luruskan kereta & garisan."),
       ("<b>Lap lensa</b> dengan kain bersih", "Cap jari = gambar kabur & silau."),
       ("<b>Kunci fokus & cahaya</b> (AE/AF Lock)", "Tekan lama atas kereta di skrin sebelum rakam."),
       ("<b>Jangan zoom jari</b>", "Guna butang lensa 0.5x / 1x / 2x sahaja. Zoom jari = pecah."),
       ("<b>Mod Senyap / Flight Mode</b>", "Supaya call / notifikasi tak ganggu rakaman."),
       ("<b>Bateri &gt; 70%</b> · storan cukup", "4K 60fps ± 400 MB seminit.")]
pages.append(page('<h1>SETTING <span>TELEFON</span></h1><p class="lead">Buat sekali sebelum mula. 2 minit je.</p><div class="chk">' +
    "".join(f'<div class="ci2"><div class="box"></div><div><div class="ct">{a}</div><div class="cd">{b}</div></div></div>' for a, b in chk) + "</div>", 3))

# 4 kereta & lokasi
prep = [("🧽","CUCI KERETA","Badan, cermin, rim & tayar (tyre shine kalau ada). Debu sangat nampak dalam close-up."),
        ("🕖","MASA TERBAIK","Pagi 7–9 / petang 5–7, atau cuaca redup. Elak tengah hari — cahaya keras, pantulan kuat."),
        ("🪞","PANTULAN","Badan kereta macam cermin. Elak diri sendiri nampak — rakam dari sudut serong, pakai baju gelap."),
        ("🧹","DALAM KERETA","Buang plastik, kotak, kertas. Seat & lantai kemas."),
        ("🔢","PLAT NOMBOR","Tak perlu risau — saya akan blur dalam edit."),
        ("🏢","LATAR BELAKANG","Pilih latar kemas: showroom, signage Salam Automobile, deretan kereta. Elak tong sampah & orang lalu-lalang.")]
pages.append(page('<h1>KERETA <span>&amp; LOKASI</span></h1><div class="prep">' +
    "".join(f'<div class="pc"><div class="pi">{i}</div><div class="pt">{t}</div><div class="pd">{d}</div></div>' for i, t, d in prep) + "</div>", 4))

# 5 golden rules
pages.append(page('''<h1>PERATURAN <span>EMAS</span></h1>
<div class="big"><div class="bn">5s</div><div><div class="bt">RAKAM 5 SAAT, GUNA 1.5 SAAT</div><div class="bd">Setiap shot rakam lebih panjang. Saya potong bahagian terbaik ikut beat.</div></div></div>
<div class="rule3"><div class="r3"><div class="r3n">1 s</div><div>DIAM</div></div><div class="arr">→</div><div class="r3 hl"><div class="r3n">3 s</div><div>GERAK PERLAHAN</div></div><div class="arr">→</div><div class="r3"><div class="r3n">1 s</div><div>DIAM</div></div></div>
<p class="cap">Mula diam, gerak, berhenti diam — titik diam ni tempat saya sambung transition.</p>
<div class="rules">
<div><b>1 shot = 1 gerakan.</b> Jangan pusing-pusing dalam satu shot.</div>
<div><b>Gerak PERLAHAN.</b> Lambat nampak mahal. Laju nampak goyang.</div>
<div><b>Pegang 2 tangan</b>, siku rapat badan, lutut bengkok sikit. Jalan tumit → hujung kaki.</div>
<div><b>Rakam setiap shot 2 kali.</b> Satu pasti jadi.</div>
<div><b>Rendahkan kamera.</b> Sudut rendah = kereta nampak gagah.</div>
</div>''', 5))

# shot list pages
n = 6
for sec, lst in SHOTS.items():
    tot_r = sum(s[5] for s in lst); tot_g = sum(s[6] for s in lst)
    k = -(-len(lst)//4); per = -(-len(lst)//k); chunks = [lst[i:i+per] for i in range(0, len(lst), per)]
    for ci, ch in enumerate(chunks):
        title = sec + (f" ({ci+1}/{len(chunks)})" if len(chunks) > 1 else "")
        pages.append(page(f'<h1 class="sh">SHOT LIST · <span>{title}</span></h1><div class="slsub">{len(lst)} shot · rakam ±{tot_r} s · guna ±{tot_g:g} s dalam video</div><div class="shots">' +
                          "".join(shot_card(s) for s in ch) + "</div>", n)); n += 1

# transitions page
tr = [("rimwipe","WIPE TAYAR / TIANG","Akhiri shot dengan kamera lalu rapat pada tayar, tiang atau badan kereta sampai skrin gelap. Shot seterusnya mula dari gelap juga."),
      ("zoomblur","PUSH-IN LAJU","Akhiri shot dengan tolak telefon laju ke depan (ke logo / grille). Saya tambah zoom blur."),
      ("orbitblur","ORBIT / PUSING","Jalan separuh bulatan keliling tayar atau bucu kereta, kamera sentiasa pandang kereta."),
      ("front34","WHIP PAN","Akhiri shot dengan hayun telefon laju ke kanan. Shot seterusnya mula dengan hayunan laju dari kiri.")]
pages.append(page('<h1>SHOT UNTUK <span>TRANSITION</span></h1><p class="lead">Transition gempak macam video rujukan datang dari <b>cara rakam</b>, bukan edit sahaja.</p><div class="trs">' +
    "".join(f'<div class="tr">{img(i,"timg")}<div><div class="tt">{t}</div><div class="td">{d}</div></div></div>' for i, t, d in tr) + "</div>", n)); n += 1

# 3D text page
pages.append(page(f'''<h1>TULISAN <span>3D</span></h1>
<div class="t3wrap"><div class="t3imgs">{img("pov3d","t3i")}{img("price3d","t3i")}{img("spec3d","t3i")}</div>
<div class="t3txt">
<div class="t3h">Supaya tulisan 3D nampak 'melekat' pada video:</div>
<ol><li><b>Tinggalkan ruang kosong</b> di atas kereta (langit / dinding) — situ tulisan duduk.</li>
<li><b>Gerak sangat perlahan</b> atau pegang diam 3–4 saat.</li>
<li><b>Rakam 2–3 shot POV</b> (tangan tunjuk) dari sudut berbeza — satu shot untuk satu info.</li>
<li>Tangan masuk dari tepi frame, <b>jangan tutup kereta</b>.</li></ol>
<div class="t3h" style="margin-top:22px">Hantar info ni (taip dalam chat):</div>
<div class="tags"><span>Model &amp; varian</span><span>Tahun</span><span>Warna</span><span>Harga / bulanan</span><span>Spec utama (enjin, airbag…)</span><span>Status: ready stock?</span><span>Nama customer (delivery, jika setuju)</span></div>
</div></div>''', n)); n += 1

# send raw page
pages.append(page('''<h1>LEPAS <span>RAKAM</span></h1>
<div class="steps">
<div class="st"><div class="sn">1</div><div><div class="stt">Hantar fail ASAL</div><div class="std">Upload ke Google Drive / terus dalam chat ni. <b>Jangan hantar guna WhatsApp</b> — kualiti jatuh teruk.</div></div></div>
<div class="st"><div class="sn">2</div><div><div class="stt">Jangan edit / filter</div><div class="std">Raw terus dari kamera. Saya buat warna, potong & transition.</div></div></div>
<div class="st"><div class="sn">3</div><div><div class="stt">Hantar SEMUA take</div><div class="std">Termasuk yang rasa tak jadi. Kadang 1 saat dalam take "rosak" tu yang paling cantik.</div></div></div>
<div class="st"><div class="sn">4</div><div><div class="stt">Taip info kereta</div><div class="std">Model, harga/bulanan, warna, spec, jenis video (delivery / B-roll stok).</div></div></div>
<div class="st"><div class="sn">5</div><div><div class="stt">Muzik</div><div class="std">Saya pilih / hasilkan muzik gempak ikut vibe. Nak guna <b>trending sound TikTok</b>? Saya hantar versi tanpa muzik, kau letak sound dalam app TikTok (bagus untuk reach).</div></div></div>
</div>
<div class="endcard"><img src="img/full_ondark.png"><div>Video akhir: <b>≤ 40 s</b> · logo Salam Automobile · tagline · <b>CTA FOLLOW</b> di hujung</div></div>''', n)); n += 1

# checklist page
allshots = [s for l in SHOTS.values() for s in l]
pages.append(page('<h1>CHECKLIST <span>HARI RAKAM</span></h1><p class="lead">Tick satu-satu. Rakam setiap shot 2 kali.</p><div class="cl">' +
    "".join(f'<div class="cli"><div class="box"></div><span class="cno">{s[0]}</span><span class="cnm">{s[1].title() if False else s[1]}</span><span class="crk">{s[5]} s ×2</span></div>' for s in allshots) +
    f'</div><div class="tot">Jumlah rakaman ±{round(sum(s[5] for s in allshots)*2/60)} minit · masa shooting ±30–45 minit · video akhir ±35–40 s</div>', n)); n += 1

CSS = (D / "style.css").read_text()
html = f'<!doctype html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{"".join(pages)}</body></html>'
(D / "guide.html").write_text(html)

print("pages", len(pages))
