# display word | spoken form for aligner
W = """Kalau|kalau cakap|cakap pasal|pasal Raya|raya ni|ni kan,|kan biasa|biasa ada|ada satu|satu perkataan.|perkataan
Sedondon.|sedondon Biasanya,|biasanya orang|orang sedondon|sedondon dengan|dengan family.|femili
Tapi|tapi apa|apa kata|kata Raya|raya kali|kali ni,|ni kita|kita bukan|bukan setakat|setakat sedondon|sedondon dengan|dengan family.|femili
Kita|kita juga|juga sedondon|sedondon dengan|dengan kereta.|kereta
Contohnya|contohnya macam|macam gambar|gambar dengan|dengan Saga|saga MC3|emsitri ni.|ni
Korang|korang boleh|boleh tengok.|tengok
Sampin|sampin songket,|songket grill|gril pun|pun motif|motif songket.|songket
Memang|memang ngam|ngam gila|gila lah|lah Saga|saga MC3|emsitri ni.|ni
Rekaan|rekaan dari|dari anak|anak Malaysia,|malaysia untuk|untuk anak|anak Malaysia.|malaysia
Jadi|jadi siapa|siapa kata|kata Saga|saga ni|ni tak|tak sesuai|sesuai nak|nak buat|buat kereta|kereta Raya?|raya
Datang|datang dengan|dengan enjin|enjin baru|baru 1.5,|wanpoinfaif
siap|siap datang|datang dengan|dengan Apple|epel CarPlay,|karplei Android|android Auto,|oto
siap|siap ada|ada ADAS|adas Level|level 1|wan lagi|lagi tu|tu geng.|geng
Jadi,|jadi nak|nak balik|balik kampung|kampung pun,|pun lagi|lagi selesa,|selesa lagi|lagi selamat.|selamat
Tapi|tapi kan,|kan cuba|cuba korang|korang pilih.|pilih
Korang|korang ni|ni team|tim warna|warna merah|merah ke|ke team|tim warna|warna biru?|biru
Jadi,|jadi
kalau|kalau korang|korang kat|kat luar|luar sana|sana nak|nak cari|cari Saga|saga MC3|emsitri untuk|untuk Raya|raya kali|kali ni,|ni
isi|isi form|form yang|yang ada|ada kat|kat bawah|bawah sekarang,|sekarang
kita|kita akan|akan guide|gaid korang|korang daripada|daripada A|ei sampai|sampai Z.|zed"""
WORDS=[tuple(t.split("|")) for line in W.split("\n") for t in line.split(" ")]
