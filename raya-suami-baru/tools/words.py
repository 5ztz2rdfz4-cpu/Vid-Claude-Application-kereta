# display word | spoken form for aligner
W = """Kalau|kalau kau|kau seorang|seorang yang|yang baru|baru jadi|jadi suami,|suami video|video ni|ni khas|khas untuk|untuk kau.|kau
Raya|raya kali|kali ni,|ni raya|raya pertama|pertama kau|kau dengan|dengan pasangan|pasangan kau.|kau
Tapi,|tapi sebelum|sebelum nak|nak gaduh|gaduh pasal|pasal nak|nak balik|balik kampung|kampung siapa|siapa dulu,|dulu
ada|ada satu|satu persoalan|persoalan yang|yang main|main kat|kat kepala|kepala kau.|kau
Aku|aku ni|ni nak|nak balik|balik raya|raya macam|macam mana?|mana Nak|nak naik|naik apa?|apa
Kali|kali pertama|pertama kau|kau bawa|bawa isteri|isteri jumpa|jumpa keluarga|keluarga besar,|besar
kau|kau nak|nak dia|dia sampai|sampai dengan|dengan selesa.|selesa
Kalau|kalau kau|kau tengah|tengah fikir|fikir masak-masak|masakmasak nak|nak cari|cari kereta|kereta yang|yang sesuai,|sesuai
yang|yang tak|tak makan|makan diri,|diri jangan|jangan risau.|risau
Salam|salam Automobile|otomobil akan|akan guide|gaid kau|kau satu|satu per|per satu.|satu
Ambil|ambil kereta|kereta ikut|ikut keperluan,|keperluan bukan|bukan ikut|ikut nafsu.|nafsu
Isi|isi form|form yang|yang ada|ada kat|kat bawah|bawah sekarang|sekarang atau|atau klik|klik link|link kat|kat bio.|bio
Kita|kita akan|akan guide|gaid korang|korang daripada|daripada A|ei sampai|sampai Z.|zed"""
WORDS = [tuple(t.split("|")) for line in W.split("\n") for t in line.split(" ")]
