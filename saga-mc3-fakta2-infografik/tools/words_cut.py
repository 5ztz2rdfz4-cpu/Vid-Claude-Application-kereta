W="""Hari;tu,;ramai;orang;tengok;video;pasal;5=lima;fakta;Saga;MC3.=em si tri
Kali;ni,;ada;lagi;5=lima;fakta;dan;nombor;5=lima;tu;paling;ramai;yang;tak;tahu.
Satu,=satu;Saga;MC3=em si tri;guna;enjin;baru,;1.5=satu perpuluhan lima;i-GT,=ai gi ti;menjanakan;118=seratus lapan belas;hp.=hos pawa
Kedua,=kedua;dia;dibina;atas;platform=pletfom;AMA,=ei em ei;platform=pletfom;Proton;sendiri.
Tiga,=tiga;Saga;ni;ada;3=tiga;varian,;Standard,=standad;Executive,=eksekutif;guna;gear=gia;4AT,=for ei ti;Premium,=primium;guna;CVT.=si vi ti
Keempat,=keempat;waranti;dia;5=lima;tahun;ataupun;150,000=seratus lima puluh ribu;km.=kilometer
Dan;yang;kelima,=kelima;dia;punya;first=fes;service=servis;bukan;1,000=seribu;tapi;10,000=sepuluh ribu;km=kilometer;yang;pertama.
Korang;baru;tahu;yang;nombor;berapa?;Cuba;komen;kat;bawah."""
WORDS=[]; LINE=[]
for li,l in enumerate(W.split("\n")):
    for t in l.split(";"):
        d,_,sp=t.partition("=")
        sp=sp or d.lower().strip(".,?!")
        WORDS.append((d,sp)); LINE.append(li)
