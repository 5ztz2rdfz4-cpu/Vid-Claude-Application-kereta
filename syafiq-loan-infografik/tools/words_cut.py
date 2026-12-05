W="""Bayangkan,=bayangkan;ini;Syafiq.=syafik
Gaji;dia;pun;besar.;RM5,000=ringgit lima ribu;sebulan.
Tapi,;kenapa;bila;dia;apply=aplai;kereta,;loan=lon;dia;kena;reject?=rijek
Kawan;dia;lagi;seorang;ni,;gaji;kecil;daripada;dia.;RM2,800.=ringgit dua ribu lapan ratus
Tapi,;lepas;loan=lon;kereta.
Syafiq=syafik;ni;dia;punya;komitmen;dah;tinggi.
Ada;personal;loan,=lon;ada;credit=kredit;card,=kad
dia;pernah;ada;record=rekod;late=leit;payment=peimen;dengan;pihak;bank.
Dia;baru;tukar;kerja;dan;belum;dapat;confirmation=konfermesyen;lagi.
Gaji;besar;ni;sebenarnya;tak;menentukan;kelulusan;korang;semata-mata.=semata mata
Semak;dulu;sebelum;apply.=aplai
Komen;semak;kat;bawah;sekarang.;Kita;akan;guide=gaid;korang;daripada;A=ei;sampai;Z.=zed"""
WORDS=[]; LINE=[]
for li,l in enumerate(W.split("\n")):
    for t in l.split(";"):
        d,_,sp=t.partition("=")
        sp=sp or d.lower().strip(".,?!")
        WORDS.append((d,sp)); LINE.append(li)
