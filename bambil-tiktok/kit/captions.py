# Captions + posting plan. Usage: python3 bambil/kit/captions.py -> writes caption.txt per video and bambil/jadual-caption.html (uploaded to Drive as a Google Doc)
import os, html
V = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "videos")
BASE = "#bambiljualproton #proton"
P = "Harga atas jalan tanpa insurans. Tertakluk kepada harga semasa dan kelulusan bank."
C = [ # date slug, day, title, type, caption, hashtags
("2026-12-24", "Khamis 24 Dis", "76 hari lagi raya", "Hard sell",
 "76 hari lagi raya. Kereta kau dah confirm ke? 🌙\n\nDokumen, bank, stok, pendaftaran. Semua makan masa. Lagi dekat raya, lagi ramai berebut.\n\nNak tahu kau layak ke tak untuk Saga baru?\n👉 Klik link kat bio. Aku semakkan, percuma.\n\n" + P, "#protonsaga #keretaraya #keretabaru"),
("2026-12-25", "Jumaat 25 Dis", "Setiap 6 minit 1 Saga terjual", "Berita",
 "Setiap 6 minit, satu Proton Saga terjual 😳\n\n81,532 unit dari Januari sampai November 2026. Hari biasa pun laju macam ni, dekat raya macam mana?\n\nKau nak warna apa? Komen.\n👉 Klik link kat bio, aku tolong dari A sampai Z.\n\n" + P, "#protonsaga #beritaproton #keretaraya"),
("2026-12-26", "Sabtu 26 Dis", "Saga RM38,990: apa kau tak dapat", "Soft sell",
 "Saga RM38,990. Ni yang orang jarang bagitahu kau 👀\n\n❌ Skrin sentuh\n❌ Kamera belakang\n✅ Enjin 1.5L, 120 kuasa kuda\n✅ Gear auto\n\nBagi kau, cukup ke tak? Komen.\n👉 Klik link kat bio, aku kira ikut gaji kau.\n\n" + P, "#protonsaga #sagastandard #tipsbelikereta"),
("2026-12-27", "Ahad 27 Dis", "Persona dah tak ada", "Berita",
 "Cari Persona baru? Dah tak ada 💔\n\n19 tahun, 473,346 unit. Persona terakhir diserahkan bulan 11.\n\nSekarang ada S70 Lite, harga bermula RM59,800. 6 beg udara, CarPlay tanpa wayar, boot 500 liter.\n\nSiapa pernah pakai Persona? Komen 🙋\n👉 Klik link kat bio, aku kirakan ansuran. Percuma.\n\n" + P, "#protons70 #protonpersona #beritaproton"),
("2026-12-28", "Isnin 28 Dis", "Baru grad, boleh beli kereta?", "Soft sell",
 "Baru grad, baru kerja. Boleh ke ambil kereta baru? 🎓\n\nBank tengok 3 benda:\n1. Sijil diploma atau ijazah\n2. Slip gaji\n3. Komitmen bulanan\n\nTag kawan yang baru dapat kerja 👇\n👉 Klik link kat bio. Semak percuma, seminit je.\n\nSkim graduan ikut bank. Pembiayaan tertakluk kepada syarat dan kelulusan bank.", "#freshgraduate #loankereta #protonsaga"),
("2026-12-29", "Selasa 29 Dis", "Jangan beli SUV dulu", "Berita",
 "Jangan beli SUV dulu. Tengok ni ⚠️\n\nProton dah sahkan SUV baru lancar Januari 2027. Petrol dan hybrid.\n\nTak kejar masa? Tunggu. Nak kereta sebelum raya? Jangan bergantung pada model yang belum lancar.\n\nKau team tunggu ke team beli sekarang? Komen.\n👉 Klik link kat bio. Keluar je harga, aku update kau.\n\nNama dan harga rasmi belum diumumkan setakat 23 Dis 2026.", "#suvproton #protonbaru #beritaproton"),
("2026-12-30", "Rabu 30 Dis", "Submit 5 SA sekali", "Soft sell",
 "Submit 5 SA sekali, lagi cepat lulus? Silap ❌\n\nSetiap permohonan, bank boleh nampak. Pilih satu SA, bagi dokumen lengkap, biar dia susun.\n\nPernah kena reject? Cerita kat komen.\n👉 Klik link kat bio. Aku semak dulu sebelum submit.\n\nTertakluk kepada syarat dan kelulusan bank.", "#loankereta #tipsloan #loanreject"),
("2026-12-31", "Khamis 31 Dis", "Tambah RM6,000 dapat apa", "Hard sell",
 "Tambah RM6,000 je. Dapat apa? 🎁\n\nSaga Standard RM38,990 vs Executive RM44,990:\n✅ Skrin 9 inci\n✅ CarPlay tanpa wayar\n✅ Kamera belakang\n✅ Sensor depan\n\nBeza anggaran RM60 sebulan. Berbaloi tak? Komen YA atau TAK.\n👉 Klik link kat bio, aku kirakan percuma.\n\nAnggaran deposit 10%, tempoh 9 tahun. " + P, "#protonsaga #sagaexecutive #keretabaru"),
("2027-01-01", "Jumaat 1 Jan", "Tahun ni beli kereta", "Hard sell",
 "Azam 2026: beli kereta sendiri. Azam 2027: sama juga? 😅\n\nBuat 3 langkah je:\n1. Semak kelayakan\n2. Siapkan dokumen\n3. Pilih kereta ikut bajet, bukan ikut kawan\n\nSelamat tahun baru! Siapa azam sama? Komen 🙋\n👉 Klik link kat bio. Percuma, seminit je.\n\nTertakluk kepada kelulusan bank.", "#azam2027 #keretapertama #protonsaga"),
("2027-01-02", "Sabtu 2 Jan", "Baby baru, X50 atau S70", "Soft sell",
 "Stroller, lampin, beg susu. Kereta kau muat tak? 👶\n\nX50: duduk tinggi, enjin turbo 181 kuasa kuda.\nS70: boot 500 liter.\n\nKau team X50 ke team S70? Komen 👇\n👉 Klik link kat bio, aku semak mana yang kau layak.\n\nSpesifikasi ikut varian.", "#protonx50 #protons70 #keretakeluarga"),
("2027-01-03", "Ahad 3 Jan", "Siapa hantar anak sekolah", "Hard sell",
 "Esok sekolah buka. Siapa hantar anak kau? 🎒\n\nE-hailing RM20 sehari x 20 hari = RM400 sebulan.\nAnsuran Saga, anggaran bermula RM436 sebulan. Beza sikit je, tapi kereta sendiri.\n\nTag mak ayah yang tiap pagi rushing 😅\n👉 Klik link kat bio. Semak percuma.\n\nAnggaran Saga Standard, deposit 10%, tempoh 9 tahun. Tertakluk kepada kadar dan kelulusan bank.", "#bukasekolah2027 #protonsaga #ibubapa"),
("2027-01-04", "Isnin 4 Jan", "KL ke Kelantan, Saga larat ke", "Soft sell",
 "4 dewasa, boot penuh, KL ke Kota Bharu. Saga larat ke? 🚗💨\n\nEnjin 1.5L, 120 kuasa kuda, boot 420 liter. Minyak sehala, anggaran RM45 je dengan BUDI95.\n\nRaya ni kau balik mana? Komen kampung kau 👇\n👉 Klik link kat bio, aku uruskan.\n\nAnggaran 450 km, Saga Premium 4.9 L/100 km (angka Proton), BUDI95 RM1.99 seliter. Guna sebenar ikut pemanduan dan muatan.", "#balikkampung #kelantan #protonsaga"),
("2027-01-05", "Selasa 5 Jan", "5 benda check sebelum ambil kereta", "Soft sell",
 "Jangan ambil kunci dulu. Check 5 benda ni 🔑\n\n1. Cat keliling\n2. Tayar dan rim\n3. Lampu, tingkap, aircond\n4. Skrin, kamera, Bluetooth\n5. Nombor casis sama dengan geran\n\nSimpan video ni, share kat kawan yang nak ambil kereta 📌\n👉 Klik link kat bio kalau nak beli dengan orang yang check sekali dengan kau.", "#tipskereta #keretabaru #protonsaga"),
("2027-01-06", "Rabu 6 Jan", "Kereta raya ikut orang", "Hard sell",
 "9 minggu lagi raya. Kau yang mana? 👇\n\nBujang: Saga\nBaru kahwin: S70\nAnak kecil: X50\nMalas isi minyak: e.MAS 5\n\nKomen satu, aku bagitahu ansuran dia.\n👉 Klik link kat bio. Seluruh Semenanjung aku boleh uruskan.\n\nTertakluk kepada harga semasa dan kelulusan bank.", "#keretaraya #protons70 #protonx50"),
]
def main():
    D = {d[:10]: d for d in os.listdir(V)}; o = ["<h1>Jadual &amp; caption Bam Bil Jual Proton (24 Dis – 6 Jan)</h1><p>Sehari satu video, pukul 8.30 malam. Nombor di depan nama fail ikut turutan post. Pilih cover masa upload, lepas tu copy caption di bawah.</p><p><b>Sebelum post:</b> pastikan link dalam bio terus ke website atau borang kau. Semua video suruh orang klik link tu.</p><p><b>Semak semula 1 Jan:</b> ansuran Saga dalam video 11 dan harga BUDI95 dalam video 12. Kalau berubah, bagitahu aku.</p>"]
    for i, (k, day, t, ty, cap, tag) in enumerate(C, 1):
        full = f"{cap}\n\n{tag} {BASE}"; assert "beg biru" not in full.lower() and "link kat bio" in full and len(full) < 2200
        open(f"{V}/{D[k]}/caption.txt", "w").write(full + "\n")
        o.append(f"<h2>{i:02d}. {day}: {html.escape(t)}</h2><p><i>{ty} · 8.30 malam</i></p><p>" + html.escape(full).replace("\n\n", "</p><p>").replace("\n", "<br>") + "</p>")
    open(os.path.join(os.path.dirname(V), "jadual-caption.html"), "w").write("<html><head><meta charset='utf-8'></head><body>" + "".join(o).encode("ascii", "xmlcharrefreplace").decode() + "</body></html>"); print("ok", len(C))
main()
