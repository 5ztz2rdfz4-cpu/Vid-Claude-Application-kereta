_L = [
 "Tol|separuh|harga,|geng!",
 "Kerajaan|bagi|diskaun|50%=lima puluh peratus|untuk|dua|musim|perayaan.",
 "Tapi|ada|dua|plaza|tol|yang|tak|dapat,|tunggu|sampai|habis.",
 "Pertama,|Krismas.|23=dua puluh tiga|dan|24=dua puluh empat|Disember|ni,|sepanjang|hari.",
 "Follow|dulu,|tiap|hari|aku|share|info|kereta|macam|ni.",
 "Kedua,|Tahun|Baharu|Cina,|4=empat|dan|5=lima|Februari.",
 "Untuk|kereta|persendirian|Kelas|1,=satu|kat|semua|plaza|tol.",
 "Kecuali,|plaza|tol|BSI=bi es ai|dan|Tanjung|Kupang.",
 "Kereta|lama|tak|larat|bawa|jauh?",
 "Klik|link|kat|bio,|kira|bulanan|kereta|baru,|percuma.",
]
import re
WORDS=[];LINE=[]
for li,l in enumerate(_L):
    for w in l.split("|"):
        if "=" in w: d,sp=w.split("=")
        else: d,sp=w,w
        sp=re.sub(r"[^a-z ]","",sp.lower())
        WORDS.append((d,sp)); LINE.append(li)
