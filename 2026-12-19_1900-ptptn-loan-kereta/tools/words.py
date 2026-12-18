_L = [
 "Ada|PTPTN,=pi ti pi ti en|boleh|loan|kereta|tak?|Boleh!",
 "Tapi|ada|3=tiga|benda|bank|tengok,|nombor|3=tiga|ramai|tak|tahu.",
 "Satu,|rekod|bayaran.|PTPTN=pi ti pi ti en|boleh|keluar|dalam|laporan|kredit|kau.",
 "Bayar|konsisten,|bank|nampak|kau|bertanggungjawab.",
 "Dua,|ansuran|PTPTN=pi ti pi ti en|dikira|sebagai|komitmen|bulanan,|sama|macam|hutang|lain.",
 "Tiga,|kalau|ada|tunggakan,|selesaikan|atau|buat|pelan|bayaran|dengan|PTPTN=pi ti pi ti en|dulu,|baru|apply.",
 "Nak|tahu|gaji|kau|layak|kereta|apa?",
 "Klik|link|kat|bio,|isi|gaji|1=satu|minit,|aku|WhatsApp|anggaran|bulanan,|percuma.",
]
import re
WORDS=[];LINE=[]
for li,l in enumerate(_L):
    for w in l.split("|"):
        d,sp=(w.split("=") if "=" in w else (w,w))
        sp=re.sub(r"[^a-z ]","",sp.lower()); WORDS.append((d,sp)); LINE.append(li)
