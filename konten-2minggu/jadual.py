# Jadual 25 Dis 2026 - 7 Jan 2027: caption sedia tampal (maks 5 hashtag) + pautan Drive. python3 jadual.py -> captions/ + jadual.json
import json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); V = lambda i: f"https://drive.google.com/file/d/{i}/view"
BIO = "Semakan percuma: link kat bio 👆"; RAYA = "Nak raya dengan kereta baru? Urus dari sekarang, jangan tunggu minggu akhir 🌙"
EST = "Bulanan ialah anggaran (deposit 10%, 9 tahun). Tertakluk kepada bank & profil."; SEMAK = "Semakan awal sahaja, bukan kelulusan. Keputusan muktamad tertakluk kepada bank."
H = "#salamautomobile #keretamalaysia #keretabaru "
# slug: (tajuk, jenis, hook, badan, soalan, nota, 2 hashtag khusus)
C = {
"web01-website-baru": ("Website Baru Siap", "PROMO WEBSITE", "Website Salam Automobile dah berubah habis 🔥 Showroom 3D, tukar warna, banding varian, kira bulanan ikut gaji.", "Proton ada. Perodua pun ada. Semua dalam satu website.\n\nCuba sendiri, percuma: link kat bio 👆", "Kau cuba warna apa dulu? Komen.", "Angka dalam website ialah anggaran. Tertakluk kepada bank & profil.", "#proton #perodua"),
"ads12-jangan-apply-loan-dulu": ("Jangan Apply Loan Dulu", "HARD SELL", "Jangan apply loan kereta dulu kalau belum buat benda ni 🚫", BIO, "Pernah kena tolak bank? Komen.", SEMAK, "#loankereta #tipskereta"),
"soft01-proton-dan-perodua": ("Kenapa Jual Proton & Perodua", "SOFT SELL", "Kenapa aku jual Proton dan Perodua sekali? Sebab senang nak cakap jujur 🤝", "Boot besar? Bezza. Enjin padu? Saga. Anak dah ramai? Alza.\n\nKau cerita keperluan kau, aku carikan yang ngam. Link kat bio 👆", "Kau team Proton ke team Perodua?", "Spesifikasi ikut varian. " + SEMAK, "#proton #perodua"),
"ads10-tambang-vs-kereta": ("Tambang RM20 Sehari", "HARD SELL", "Tambang RM20 sehari = RM520 sebulan. Dan kereta tu bukan kau punya pun 🤯", BIO, "Sebulan kau habis berapa untuk tambang?", "Contoh tambang RM20 x 26 hari. Belum campur minyak, tol & parking. Saga 1.5 Standard. " + EST, "#saga #proton"),
"ads07-s70-teka-harga": ("Teka Harga S70", "HARD SELL", "Teka harga kereta ni. RM100,000? Salah! 😱", BIO, "Jujur, kau teka berapa?", "Harga OTR S70 Lite tanpa insurans. " + EST, "#s70 #proton"),
"ads06-alza-satu-family": ("Alza Satu Family", "HARD SELL", "Anak dah tiga, masih himpit? Raya nanti takkan nak konvoi dua kereta 😅", BIO, "Family kau berapa orang?", "Harga OTR Alza X tanpa insurans. " + EST, "#alza #perodua"),
"ads08-raya-balik-naik-apa": ("Raya Balik Naik Apa", "HARD SELL RAYA", "Raya nanti kau balik kampung naik apa? 🌙 Jangan tunggu minggu akhir baru cari kereta.", BIO, "Raya ni kau balik kampung mana?", "Axia G, Bezza 1.0 G auto, Saga 1.5 Standard. Tempoh siap ikut bank, stok & pendaftaran. " + EST, "#raya #balikkampung"),
"soft02-5-langkah": ("Beli Kereta 5 Langkah", "SOFT SELL", "Beli kereta baru, 5 langkah je 👇", "1️⃣ Semak kelayakan\n2️⃣ Pilih model ikut bajet\n3️⃣ Hantar dokumen\n4️⃣ Bank lulus, baru sign\n5️⃣ Ambil kunci\n\nLangkah pertama percuma: link kat bio 👆", "Kau sekarang kat langkah nombor berapa?", SEMAK + " Tempoh ikut bank & stok.", "#tipskereta #loankereta"),
"hard16-bajet-rm500": ("Bajet RM500 Sebulan", "HARD SELL", "Bajet RM500 sebulan, dapat kereta baru apa? 3 pilihan 🚗", "1️⃣ Axia: RM378\n2️⃣ Bezza: RM430\n3️⃣ Saga: RM436\n\n" + BIO, "Kau pilih nombor berapa?", "Axia G, Bezza 1.0 G auto, Saga 1.5 Standard. " + EST, "#axia #saga"),
"ads09-stop-bayar-bengkel": ("Stop Bayar Bengkel", "HARD SELL", "RM4,500 lesap kat bengkel. Padahal duit tu dah boleh jadi deposit 😩", BIO, "Tahun ni dah berapa habis kat bengkel?", "Kos bengkel ialah contoh. Nilai trade-in ikut keadaan kereta. Tertakluk kepada bank & profil.", "#tradein #saga"),
"soft03-azam-2027": ("Azam 2027: Kereta Sendiri", "SOFT SELL TAHUN BARU", "Selamat tahun baru! 🎆 Azam 2027, nak pakai kereta sendiri? Jangan cakap je, buat 3 benda ni.", "1️⃣ Tahu bajet kau\n2️⃣ Kemaskan komitmen\n3️⃣ Semak kelayakan awal\n\n" + BIO, "Azam 2027 kau apa?", SEMAK, "#azam2027 #tipskereta"),
"ads04-myvi-bila-lagi": ("Myvi, Kau Bila Lagi", "HARD SELL", "Jiran dah ada. Kawan dah ada. Kau bila lagi? 😏", BIO, "Hari ni kau nampak berapa biji Myvi? Komen nombor.", "Harga OTR Myvi 1.3 G tanpa insurans. " + EST, "#myvi #perodua"),
"ads14-satu-sa-cukup": ("Satu SA Dah Cukup", "HARD SELL", "Submit loan kat 5 SA serentak? Jangan buat 🚫 Satu SA dah cukup.", BIO, "Pernah tak bagi dokumen kat ramai SA? Komen.", SEMAK, "#loankereta #ccris"),
"ads15-raya-mak-tanya": ("Mak Tanya: Raya Balik Tak", "HARD SELL RAYA", "Mak tanya: raya ni balik tak? 🥹 Kali ni jawab: Mak, kami balik. Naik kereta baru!", BIO, "Tag adik-beradik yang kena baca ni 👇", "Axia G, Bezza 1.0 G auto, Alza X. Tempoh siap ikut bank, stok & pendaftaran. " + EST, "#raya #balikkampung"),
"soft04-3-silap-kereta-pertama": ("3 Silap Kereta Pertama", "SOFT SELL", "Nak beli kereta pertama? Elak 3 silap ni 🛑 Nombor 3 paling ramai buat.", "1️⃣ Pilih ikut nafsu\n2️⃣ Kira bulanan je\n3️⃣ Booking dulu, baru semak\n\nBuat terbalik: semak dulu. Percuma, link kat bio 👆", "Kau pernah buat silap nombor berapa?", SEMAK, "#keretapertama #tipskereta"),
"ads03-bezza-rm14-sehari": ("Bezza RM14 Sehari", "HARD SELL", "RM14 sehari. Kopi satu, nasi lemak satu, habis ☕ Atau bawa balik Bezza.", BIO, "RM14 kau hari ni pergi mana?", "Bezza 1.0 G (auto): RM430 / 30 hari. " + EST, "#bezza #perodua"),
"ads05-3-suv-bawah-rm1000": ("3 SUV Bawah RM1,000", "HARD SELL", "3 SUV baru, tiga-tiga bawah RM1,000 sebulan 🚙", BIO, "Ativa, Traz atau X50? Komen satu.", "Ativa X, Traz X, X50 Executive. " + EST, "#suv #ativa"),
"soft05-luar-kl-pun-boleh": ("Duduk Luar KL Pun Boleh", "SOFT SELL", "Duduk Johor, Kedah, Kelantan. Boleh ke beli kereta dengan aku? Boleh! 🗺️", "Isi borang dalam telefon, hantar dokumen ikut WhatsApp, bank kami uruskan. Proton atau Perodua, seluruh Semenanjung.\n\n" + BIO, "Kau duduk negeri mana? Komen.", SEMAK + " Tempoh ikut dokumen & stok.", "#proton #perodua"),
"ads13-giliran-kau-pulak": ("Giliran Kau Pulak", "HARD SELL DELIVERY", "Kunci dah kat tangan, senyum sampai telinga 🔑 Lepas ni giliran kau pulak.", BIO, "Kereta idaman kau apa?", "Tertakluk kepada bank & profil.", "#proton #perodua"),
"ads01-axia-rm33900": ("Axia RM33,900", "HARD SELL", "Kereta baru, gear auto, RM33,900 je. Harga Axia dah turun RM4,700 🔥", BIO, "Kalau RM378 sebulan, kau ambil tak?", "Harga OTR Axia G tanpa insurans. " + EST, "#axia #perodua"),
"hard17-raya-9-minggu": ("Raya 9 Minggu Lagi", "HARD SELL RAYA", "Raya tinggal lebih kurang 9 minggu je lagi 😳 Nak balik kampung naik kereta baru, mula minggu ni.", BIO, "Raya ni kau balik kampung mana?", "Anggaran: Raya dijangka sekitar 10 Mac 2027, ikut pengumuman rasmi. Kelulusan & tarikh serahan tertakluk kepada bank dan stok.", "#raya2027 #balikkampung"),
"ads11-ada-rm4000": ("Ada RM4,000", "HARD SELL", "Ada RM4,000? Telefon baru, atau deposit kereta baru? 🤔", BIO, "Kau pilih mana: telefon ke kereta?", "Deposit 10% termasuk insurans: Axia G, Bezza 1.0 G auto, Saga 1.5 Standard. Tertakluk kepada bank & profil.", "#axia #bezza"),
"ads02-saga-rm38990": ("Saga RM38,990", "HARD SELL", "Bawah RM40,000 dapat enjin 1.5. Saga baru RM38,990 je 😳", BIO, "Varian mana kau pilih?", "Harga OTR Saga 1.5 Standard tanpa insurans. CarPlay, kunci pintar dan 6 beg udara ikut varian. " + EST, "#saga #proton"),
}
BANK = {"2026-12-26 19:00": "GK2 Saga Executive vs Axia SE", "2026-12-27 19:00": "REVIEW Cikgu Myvi", "2026-12-30 19:00": "GK3", "2027-01-03 19:00": "GK4"}
S = [("2026-12-25 19:00", "web01-website-baru"), ("2026-12-26 12:00", "ads12-jangan-apply-loan-dulu"), ("2026-12-26 19:00", None), ("2026-12-27 12:00", "soft01-proton-dan-perodua"), ("2026-12-27 19:00", None),
 ("2026-12-28 12:00", "ads10-tambang-vs-kereta"), ("2026-12-28 19:00", "ads07-s70-teka-harga"), ("2026-12-29 12:00", "ads06-alza-satu-family"), ("2026-12-29 19:00", "ads08-raya-balik-naik-apa"), ("2026-12-30 12:00", "soft02-5-langkah"), ("2026-12-30 19:00", None),
 ("2026-12-31 12:00", "hard16-bajet-rm500"), ("2026-12-31 19:00", "ads09-stop-bayar-bengkel"), ("2027-01-01 12:00", "soft03-azam-2027"), ("2027-01-01 19:00", "ads04-myvi-bila-lagi"), ("2027-01-02 12:00", "ads14-satu-sa-cukup"), ("2027-01-02 19:00", "ads15-raya-mak-tanya"),
 ("2027-01-03 12:00", "soft04-3-silap-kereta-pertama"), ("2027-01-03 19:00", None), ("2027-01-04 12:00", "ads03-bezza-rm14-sehari"), ("2027-01-04 19:00", "ads05-3-suv-bawah-rm1000"), ("2027-01-05 12:00", "soft05-luar-kl-pun-boleh"), ("2027-01-05 19:00", "ads13-giliran-kau-pulak"),
 ("2027-01-06 12:00", "ads01-axia-rm33900"), ("2027-01-06 19:00", "hard17-raya-9-minggu"), ("2027-01-07 12:00", "ads11-ada-rm4000"), ("2027-01-07 19:00", "ads02-saga-rm38990")]
NO_RAYA = {"web01-website-baru", "ads08-raya-balik-naik-apa", "ads15-raya-mak-tanya", "hard17-raya-9-minggu", "soft01-proton-dan-perodua", "soft02-5-langkah", "soft03-azam-2027", "soft04-3-silap-kereta-pertama", "soft05-luar-kl-pun-boleh", "hard16-bajet-rm500"}
def caption(k):
    t, j, hook, body, ask, note, tag = C[k]; p = [hook] + ([] if k in NO_RAYA else [RAYA]) + [body, ask, note, H + tag]; c = "\n\n".join(p); assert len(re.findall(r"#\w+", c)) == 5, k; return c
if __name__ == "__main__":
    os.makedirs(HERE + "/captions", exist_ok=True); assert len(S) == 27 and len({k for _, k in S if k}) == 23 == len(C)
    L = json.load(open(HERE + "/drive.json")) if os.path.exists(HERE + "/drive.json") else {}
    out = []
    for w, k in S:
        d = w.replace(" ", "_").replace(":", "")
        if k: open(f"{HERE}/captions/{d}-{k}-caption.txt", "w").write(caption(k) + "\n")
        out.append(dict(masa=w, slug=k, tajuk=C[k][0] if k else BANK[w], jenis=C[k][1] if k else "BANK", caption=caption(k) if k else "", **L.get(k or "", {})))
    json.dump(out, open(HERE + "/jadual.json", "w"), ensure_ascii=False, indent=1); print(len(out), "slot;", sum(1 for o in out if o.get("video")), "ada pautan video")
