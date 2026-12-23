# Tulis caption + ad copy untuk 15 iklan hard sell -> renders/<slug>-caption.txt dan ads-hardsell/AD-COPY.md
import glob, os
R = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))) + "/ads-hardsell/"
T = "#salamautomobile #fyp #keretamalaysia #keretabaru"
EST = "Bulanan ialah anggaran (deposit 10%, 9 tahun). Tertakluk kepada bank & profil."
# kod: (caption hook, soalan, hashtag, ad primary text, headline, description, nota kecil)
C = {
"01": ("Kereta baru, gear auto, RM33,900 je. Harga Axia dah turun RM4,700 🔥", "Kalau RM378 sebulan, kau ambil tak?", "#axia #perodua",
  "Ramai tunggu gaji besar dulu baru nak beli kereta. Padahal Axia baru gear auto sekarang RM33,900 je.\n\n✅ Harga dah turun RM4,700\n✅ Anggaran RM378 sebulan\n✅ Jimat minyak, senang parking\n\nNak tahu kau layak ke tak? Klik bawah, semak percuma.", "Axia Baru RM33,900, Gear Auto", "Anggaran RM378 sebulan", "Harga OTR Axia G tanpa insurans. " + EST),
"02": ("Bawah RM40,000 dapat enjin 1.5. Saga baru RM38,990 je 😳", "Varian mana kau pilih?", "#saga #proton",
  "Bawah RM40,000, kau dapat kereta BARU dengan enjin 1.5 liter.\n\n✅ 120 kuasa kuda\n✅ Lampu LED & meter digital\n✅ Bulanan bermula RM436\n\nKlik bawah untuk semak kelayakan kau. Percuma.", "Saga 1.5 Baru RM38,990", "Bulanan bermula RM436", "Harga OTR Saga 1.5 Standard tanpa insurans. CarPlay, kunci pintar dan 6 beg udara ikut varian. " + EST),
"03": ("RM14 sehari. Kopi satu, nasi lemak satu, habis ☕ Atau bawa balik Bezza.", "RM14 kau hari ni pergi mana?", "#bezza #perodua",
  "RM14 sehari kau belanja apa? Kopi satu, nasi lemak satu. Habis.\n\nRM14 sehari jugak, kau boleh bawa balik Bezza baru.\n\n✅ Gear auto\n✅ Boot besar 508 liter\n✅ Anggaran RM430 sebulan\n\nKlik bawah, semak kelayakan percuma.", "Bezza Baru, RM14 Sehari", "Gear auto, boot 508 liter", "Bezza 1.0 G (auto): RM430 / 30 hari. " + EST),
"04": ("Jiran dah ada. Kawan dah ada. Kau bila lagi? 😏", "Hari ni kau nampak berapa biji Myvi? Komen nombor.", "#myvi #perodua",
  "Cuba keluar jalan, kira berapa Myvi kau nampak. Banyak, kan? Ada sebab dia.\n\n✅ Ruang luas, enjin padu\n✅ 4 beg udara dari varian paling bawah\n✅ Bermula RM48,700, anggaran RM541 sebulan\n\nKlik bawah, semak kelayakan percuma.", "Myvi Baru Bermula RM48,700", "Anggaran RM541 sebulan", "Harga OTR Myvi 1.3 G tanpa insurans. " + EST),
"05": ("3 SUV baru, tiga-tiga bawah RM1,000 sebulan 🚙", "Ativa, Traz atau X50? Komen satu.", "#ativa #traz #x50 #suv",
  "Siapa kata SUV mesti RM1,000 sebulan?\n\n1️⃣ Perodua Ativa: RM687\n2️⃣ Perodua Traz: RM808\n3️⃣ Proton X50: RM945\n\nHantar gaji & komitmen kau, kami kirakan yang mana paling ngam. Percuma.", "3 SUV Baru Bawah RM1,000", "Kira ikut gaji kau, percuma", "Ativa X, Traz X, X50 Executive. " + EST),
"06": ("Anak dah tiga, masih himpit? Raya nanti takkan nak konvoi dua kereta 😅", "Family kau berapa orang?", "#alza #perodua #7seater",
  "Anak dah tiga tapi masih himpit dalam kereta kecil?\n\nSatu family, satu kereta. Perodua Alza:\n✅ 7 tempat duduk\n✅ 6 beg udara & brek automatik, semua varian ada\n✅ Bermula RM65,200, anggaran RM692 sebulan\n\nKlik bawah, semak kelayakan percuma.", "Alza 7 Seater Bermula RM65,200", "Anggaran RM692 sebulan", "Harga OTR Alza X tanpa insurans. " + EST),
"07": ("Teka harga kereta ni. RM100,000? Salah! 😱", "Jujur, kau teka berapa?", "#s70 #proton #sedan",
  "RM100,000? Salah. RM80,000? Salah lagi.\n\nProton S70 bermula RM59,800 je.\n✅ 6 beg udara\n✅ Skrin CarPlay\n✅ Amaran blind spot\n\nNampak mahal. Padahal kau yang pandai pilih. Klik bawah, semak kelayakan percuma.", "Proton S70 Bermula RM59,800", "Bulanan bermula RM652", "Harga OTR S70 Lite tanpa insurans. " + EST),
"08": ("Raya nanti kau balik kampung naik apa? 🌙 Jangan tunggu minggu akhir baru cari kereta.", "Raya ni kau balik kampung mana?", "#raya #hariraya #balikkampung #axia #bezza #saga",
  "Raya nanti, kau balik kampung naik apa?\n\nRamai orang mula cari kereta seminggu sebelum raya. Dah lambat! Loan kena proses, kereta kena daftar, semua makan masa.\n\nMula sekarang:\n🌙 Axia: anggaran RM378 sebulan\n🌙 Bezza: RM430\n🌙 Saga: RM436\n\nKlik bawah, semak kelayakan percuma.", "Raya Nanti, Naik Kereta Baru", "Mula sekarang, jangan tunggu", "Axia G, Bezza 1.0 G auto, Saga 1.5 Standard. Tempoh siap ikut bank, stok & pendaftaran. " + EST),
"15": ("Mak tanya: raya ni balik tak? 🥹 Kali ni jawab: Mak, kami balik. Naik kereta baru!", "Tag adik-beradik yang kena baca ni 👇", "#raya #hariraya #balikkampung #axia #bezza #alza",
  "Mak tanya, raya ni balik tak? Kau jawab tengok dulu, sebab kereta dah uzur.\n\nKali ni jawab lain:\n🌙 Bujang? Axia, RM378 sebulan\n🌙 Baru kahwin? Bezza, RM430\n🌙 Anak dah ramai? Alza 7 tempat duduk, RM692\n\nMasih sempat sebelum raya, tapi jangan tunggu minggu akhir. Klik bawah, semak kelayakan percuma.", "Mak, Kami Balik Raya Ni!", "Balik raya naik kereta baru", "Axia G, Bezza 1.0 G auto, Alza X. Tempoh siap ikut bank, stok & pendaftaran. " + EST),
"09": ("RM4,500 lesap kat bengkel. Padahal duit tu dah boleh jadi deposit 😩", "Tahun ni dah berapa habis kat bengkel?", "#tradein #saga #proton",
  "Aircond RM800. Absorber RM1,200. Gearbox RM2,500. Jumlah RM4,500.\n\nDuit sebanyak tu dah boleh jadi deposit kereta baru. Kereta lama kau pun masih ada nilai: trade-in, terus jadi deposit.\n\nKlik bawah, semak nilai trade-in percuma.", "Stop Bayar Bengkel", "Semak nilai trade-in, percuma", "Kos bengkel ialah contoh. Nilai trade-in ikut keadaan kereta. Tertakluk kepada bank & profil."),
"10": ("Tambang RM20 sehari = RM520 sebulan. Dan kereta tu bukan kau punya pun 🤯", "Sebulan kau habis berapa untuk tambang?", "#saga #proton #ehailing",
  "RM20 sehari pergi balik kerja. Sebulan? RM520.\n\nDan kereta tu bukan kau punya pun.\n\nSaga baru anggaran RM436 sebulan. Yang ni kau punya. Hujan tak payah tunggu, balik kampung bila-bila masa.\n\nKlik bawah, semak kelayakan percuma.", "Tambang RM520 vs Saga RM436", "Bayar kereta sendiri", "Contoh tambang RM20 x 26 hari. Belum campur minyak, tol & parking. Saga 1.5 Standard. " + EST),
"11": ("Ada RM4,000? Telefon baru, atau deposit kereta baru? 🤔", "Kau pilih mana: telefon ke kereta?", "#axia #bezza #saga",
  "Ada RM4,000 dalam bank? Dua pilihan: telefon baru, atau deposit kereta baru.\n\n🔸 Axia: deposit RM3,502\n🔸 Bezza auto: RM3,978\n🔸 Saga: RM4,037\n\nTelefon, dua tahun dah nak tukar. Klik bawah, semak kelayakan percuma.", "RM4,000 Dah Cukup Deposit", "Axia, Bezza & Saga baru", "Deposit 10% termasuk insurans: Axia G, Bezza 1.0 G auto, Saga 1.5 Standard. Tertakluk kepada bank & profil."),
"12": ("Jangan apply loan kereta dulu kalau belum buat benda ni 🚫", "Pernah kena tolak bank? Komen.", "#loankereta #ccris #tipskereta",
  "Ramai orang hantar permohonan sana sini. Kena tolak, baru pening. Setiap permohonan tu bank boleh nampak dalam CCRIS.\n\nSemak dulu, baru hantar:\n✅ Tengok gaji\n✅ Tengok komitmen\n✅ Pilih model yang ngam\n✅ Baru mohon bank yang sesuai\n\nKlik bawah, semakan percuma.", "Jangan Apply Loan Dulu", "Semak kelayakan, percuma", "Semakan awal sahaja, bukan kelulusan. Keputusan muktamad tertakluk kepada bank."),
"13": ("Kunci dah kat tangan, senyum sampai telinga 🔑 Lepas ni giliran kau pulak.", "Kereta idaman kau apa?", "#proton #perodua #keretabaru2026",
  "Ini antara customer Salam Automobile yang dah terima kunci.\n\nDari semak kelayakan, urus bank, sampai serah kunci, semua melalui satu nombor WhatsApp. Tak payah pusing showroom, tak payah pening dokumen.\n\nLepas ni giliran kau pulak. Klik bawah, semak percuma.", "Lepas Ni Giliran Kau", "Satu WhatsApp, sampai serah kunci", "Tertakluk kepada bank & profil."),
"14": ("Submit loan kat 5 SA serentak? Jangan buat 🚫 Satu SA dah cukup.", "Pernah tak bagi dokumen kat ramai SA? Komen.", "#loankereta #ccris #tipskereta #salesadvisor",
  "Kau bagi dokumen kat lima SA. Lima-lima hantar nama kau. Bank yang sama dapat nama yang sama. Bertindih!\n\nLoan bukan makin laju, makin serabut.\n\nSatu SA dah cukup:\n✅ Dia susun bank ikut profil kau\n✅ Dia follow up\n✅ Kau tunggu keputusan je\n\nKlik bawah, semak kelayakan percuma.", "Satu SA Dah Cukup", "Jangan submit serentak", "Semakan awal sahaja, bukan kelulusan. Keputusan muktamad tertakluk kepada bank."),
}
md = ["# Ad copy: 15 iklan hard sell Salam Automobile (fokus Raya)", "", "Caption = untuk post biasa. Primary text / Headline / Description = untuk Ads Manager. Butang cadangan: **Learn More** atau **WhatsApp**.", ""]
for d in sorted(glob.glob(R + "ads*/")):
    s = os.path.basename(d[:-1]); k = s[3:5]; hook, q, tag, pt, hl, ds, note = C[k]; os.makedirs(d + "renders", exist_ok=True)
    raya = "" if k in ("08", "15") else "Nak raya dengan kereta baru? Urus dari sekarang, jangan tunggu minggu akhir 🌙\n\n"
    cap = f"{hook}\n\n{raya}Semakan percuma: link kat bio 👆\n\n{q}\n\n{note}\n\n{T} {tag}\n"
    open(d + f"renders/{s}-caption.txt", "w").write(f"=== CAPTION (post biasa) ===\n{cap}\n=== ADS MANAGER ===\nPrimary text:\n{pt}\n\n{note}\n\nHeadline: {hl}\nDescription: {ds}\n")
    md += [f"## {s}", "", "**Caption**", "", cap.rstrip().replace("\n", "  \n"), "", "**Primary text**", "", (pt + "\n\n" + note).replace("\n", "  \n"), "", f"**Headline:** {hl}  ", f"**Description:** {ds}", ""]
    assert len(hl) <= 40 and len(ds) <= 40, (s, len(hl), len(ds))
open(R + "AD-COPY.md", "w").write("\n".join(md)); print(len(C), "caption OK")
