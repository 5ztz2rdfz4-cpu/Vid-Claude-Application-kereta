W="""Gear=gear;4AT.=for ei ti;Gear=gear;CVT.=si vi ti;Apa;beza;kedua;gear;ni?
Kalau;4AT,=for ei ti;dia;ada;gear;tetap.
Tapi;kalau;CVT=si vi ti;ni;pula,;dia;guna;tali;dan;puli.;Tak;ada;gear;tetap.
Nak;pecut;rasa;lebih;licin;dan;biasanya;lebih;jimat;minyak.
Axia=aksia;dengan;Myvi,=maivi;dia;guna;D-CVT.=di si vi ti
Bezza=beza;pula,;pakai;4AT.=for ei ti
Kalau;Saga=saga;MC3,=em si tri;kalau;korang;ambil;spek;standard=standad;dan;eksekutif,;dia;pakai;4AT.=for ei ti
Tapi;kalau;korang;ambil;spek;premium,;dia;pakai;gear;CVT.=si vi ti
Nak;semak;varian;mana;yang;ngam;dengan;bajet;korang?
Komen=komen;semak;kat;bawah;sekarang.;Kita;akan;guide=gaid;korang;daripada;A=ei;sampai;Z.=zed"""
WORDS=[]; LINE=[]
for li,l in enumerate(W.split("\n")):
    for t in l.split(";"):
        d,_,sp=t.partition("=")
        sp=sp or d.lower().strip(".,?!")
        WORDS.append((d,sp)); LINE.append(li)
