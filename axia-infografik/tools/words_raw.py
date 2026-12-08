W="""Ramai;yang;ingat;Axia=aksia;ni;kereta;murah;yang;biasa;je.
Tapi;kau;tunggu;sampai;poin;nombor;5.=lima
Satu,=satu;Axia=aksia;ada;guna;gear=gia;auto;D-CVT,=di si vi ti;bukan;4AT.=for ei ti
Kedua,=kedua;enjin;dia;pakai;3=tiga;silinder,;1.0=satu perpuluhan kosong;liter,=liter;menjanakan;67=enam puluh tujuh;HP.=hos pawa
Ketiga,=ketiga;untuk;varian;SE=es i;dan;AV=e vi;dah;ada;eco=iko;idle.=idal
Bila;berhenti;dekat;traffic=trefik;light,=lait;enjin;akan;mati;sendiri.
Yang;keempat,=keempat;mengikut;angka;rasmi;Perodua,=perodua
untuk;fuel=fiu;consumption=konsamsyen;boleh;sampai;27.4=dua puluh tujuh perpuluhan empat;km=kilometer;seliter.=seliter
Dan;yang;nombor;5,=lima;sehingga;Oktober,=oktober
Axia=aksia;adalah;kereta;ketiga;paling;laris;di;Malaysia=malesia;untuk;tahun;ni.
Korang;cuba;teka,;siapa;kereta;jatuh;nombor;1?=satu
Comment=komen;kat;bawah,;esok;aku;jawab."""
WORDS=[]; LINE=[]
for li,l in enumerate(W.split("\n")):
    for t in l.split(";"):
        d,_,sp=t.partition("=")
        sp=sp or d.lower().strip(".,?!")
        WORDS.append((d,sp)); LINE.append(li)
