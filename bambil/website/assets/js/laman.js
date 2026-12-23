/* Bam Bil Jual Proton: satu pilihan kereta dikongsi oleh showroom, perbezaan varian, kalkulator, borang dan WhatsApp. */
{
const $=i=>document.getElementById(i), SP=window.SPEK, WR=window.WARNA, KD=window.KEDAI;
const rm=n=>'RM'+Math.round(n).toLocaleString('en-MY'), esc=s=>String(s).replace(/[&<>"']/g,c=>'&#'+c.charCodeAt(0)+';');
const TAB={luar:'Luar',kabin:'Interior',dash:'Dashboard',meter:'Meter',rim:'Rim',kamera:'Kamera',aircond:'Aircond',skrin:'Skrin'};
let KERETA=[]; const S={id:'saga',w:0,a:0,b:2,tab:'',mod:'beza',dm:'pct',d:10,drm:5000,y:9,n:0,kv:0,gaji:2500,jarum:0}; let show3d=null;

function bina(){KERETA=window.MODEL.map(m=>{const s=SP[m.id];return{id:m.id,b:'Proton',n:m.n,r:m.kadar,ev:!!s.ev,s,v:s.v.map((n,i)=>({n,p:m.harga[i][0],i:m.harga[i][1]})),w:WR[m.id]}})}
const K=(id=S.id)=>KERETA.find(k=>k.id===id)||KERETA[0], penuh=k=>k.b+' '+k.n, gbr=(k,w=0)=>`assets/car/${k.w[w][2]}.webp`,kecil=(k,w=0)=>`assets/car/k-${k.w[w][2]}.webp`;
function kira(k,vi,d=10,y=9,ncd=0,rmDp=null){const v=k.v[vi],ins=v.i*(1-ncd/100),otr=v.p+ins,dp=rmDp==null?otr*d/100:Math.min(rmDp,otr),loan=otr-dp;return{ins,otr,dp,loan,mo:loan*(1+k.r/100*y)/(12*y)}}

/* ---------- WhatsApp: setiap butang bawa maklumat bahagian masing-masing ---------- */
const kiraS=(k=K())=>kira(k,S.kv,S.d,S.y,NCD[S.n],S.dm==='rm'?S.drm:null),pctS=c=>(c.dp/c.otr*100).toFixed(c.dp/c.otr*100%1<.05?0:1);
let L='ms';
const wa=t=>'https://wa.me/'+KD.whatsapp+'?text='+encodeURIComponent('Assalamualaikum Bam Bil, '+t);
function pautan(){const k=K(),A=k.v[S.a],B=k.v[S.b],c=kiraS(k);
  const T=L==='en'?{umum:'I found your website and would like to ask about a new Proton.',
  model:`I am interested in the ${penuh(k)}. Could you share the price and information about this car?`,
  beza:`I am choosing between the ${penuh(k)} ${A.n} and ${B.n}. Which variant suits me better?`,
  kira:`I am interested in this calculation:\n\n${penuh(k)} ${k.v[S.kv].n}\nOTR price with insurance: ${rm(c.otr)}\nDeposit: ${rm(c.dp)} (${pctS(c)}%)\nTenure: ${S.y} years, rate ${k.r}%\nEstimated instalment: ${rm(c.mo)} a month\n\nCould you check my eligibility?`,
  trade:'I would like to check the trade-in value of my old car. I will send the details and a photo of the grant.'}:{umum:'saya jumpa website anda dan ingin bertanya tentang Proton baharu.',
  model:`saya berminat dengan model ${penuh(k)}. Boleh kongsikan harga dan info tentang kereta ini?`,
  beza:`saya tengah pilih antara ${penuh(k)} ${A.n} dengan ${B.n}. Varian mana lebih sesuai untuk saya?`,
  kira:`saya berminat dengan kiraan ini:\n\n${penuh(k)} ${k.v[S.kv].n}\nHarga OTR termasuk insurans: ${rm(c.otr)}\nDeposit: ${rm(c.dp)} (${pctS(c)}%)\nTempoh: ${S.y} tahun, kadar ${k.r}%\nAnggaran ansuran: ${rm(c.mo)} sebulan\n\nBoleh bantu semak kelayakan saya?`,
  trade:'saya ingin semak nilai trade-in kereta lama. Butiran dan gambar geran akan saya hantar.'};
  document.querySelectorAll('[data-wa]').forEach(a=>a.href=wa(T[a.dataset.wa]))}

/* ---------- Showroom ---------- */
const NCD=KD.ncd;
function paparHero(){const k=K(),c=kira(k,0);
  $('nama').textContent=penuh(k);$('dari').textContent='Harga Dari '+rm(k.v[0].p);$('bulan').textContent=`Serendah ${rm(c.mo)} Sebulan`;
  $('warna').innerHTML=k.w.map((w,i)=>`<button data-w="${i}" aria-label="${w[0]}" aria-pressed="${i===S.w}"><i style="--c:${w[1]}"></i></button>`).join('');$('warnaNama').textContent=k.w[S.w][0];
  $('statik').src=kecil(k,S.w);$('statik').alt=penuh(k)+' '+k.w[S.w][0];rangka($('pentas'),$('statik'));
  document.querySelectorAll('[data-jalur]').forEach(j=>{j.style.setProperty('--n',sebaris().length);j.innerHTML=KERETA.map(x=>`<button data-k="${x.id}" aria-pressed="${x.id===k.id}"><img src="${kecil(x,x.id===k.id?S.w:0)}" alt="" loading="lazy" width="480" height="240"><span>${x.n}</span></button>`).join('');
    const on=j.querySelector('[aria-pressed=true]');if(j.clientWidth)j.scrollLeft=on.offsetLeft-j.offsetLeft-(j.clientWidth-on.offsetWidth)/2});
  $('bi').src=gbr(k,S.w)}

/* ---------- Rangka: kotak berkilau hanya selagi gambar benar-benar belum sampai ---------- */
const belum=i=>!i.complete;
const rangka=(kotak,...im)=>{const semak=()=>kotak.classList.toggle('tunggu',im.some(belum));if(!kotak.dataset.rangka){kotak.dataset.rangka=1;im.forEach(i=>['load','error'].forEach(t=>i.addEventListener(t,semak)))}semak()};
const rangkaSemua=el=>el.querySelectorAll('img').forEach(i=>rangka(i,i));

/* ---------- Beza varian ---------- */
const sel=v=>v===1?'<span class="ada">Ada</span>':v===0?'<span class="tak">Tiada</span>':esc(v);
function paparBeza(){const k=K(),s=k.s,A=k.v[S.a],B=k.v[S.b],ca=kira(k,S.a),cb=kira(k,S.b);
  $('bezaTajuk').textContent=S.a===S.b?`Perbezaan Varian ${k.n}`:`Perbezaan ${k.n} ${A.n} Dan ${B.n}`;
  for(const[x,o]of[['va',S.a],['vb',S.b]]){$(x).innerHTML=k.v.map((v,i)=>`<option value="${i}">${esc(v.n)}</option>`).join('');$(x).value=o}
  $('haA').textContent=rm(A.p);$('haB').textContent=rm(B.p);$('buA').textContent='Serendah '+rm(ca.mo)+' Sebulan';$('buB').textContent='Serendah '+rm(cb.mo)+' Sebulan';
  const F=Object.keys(s.foto);$('geserwrap').hidden=!F.length;
  if(F.length){if(!F.includes(S.tab))S.tab=F[0];$('tab').hidden=F.length<2;$('tab').innerHTML=F.map(f=>`<button data-t="${f}" aria-pressed="${f===S.tab}">${TAB[f]}</button>`).join('');
    /* f.sama: bahagian yang serupa pada semua varian, jadi satu gambar sahaja. f.g: varian mana guna gambar mana. */
    const f=s.foto[S.tab],c=Array.isArray(f)?f:f.v||k.v.map(()=>f.sama),no=i=>f.sama?0:f.g?f.g[i]:i,u=i=>`assets/spek/${k.id}-${S.tab}-${no(i)}.webp?v=2`,satu=no(S.a)===no(S.b);
    $('geser').classList.toggle('satu',satu);$('lencana').hidden=!satu;$('lencanaT').textContent=f.sama&&k.v.length>2?'Sama untuk semua varian':S.a===S.b&&!f.sama?'Varian '+A.n:'Sama untuk kedua-dua varian';$('gs').disabled=satu;$('nota1').hidden=!f.nota;$('nota1').innerHTML=[].concat(f.nota||[]).map(t=>Array.isArray(t)?`<ul>${t.map(w=>`<li>${esc(w)}</li>`).join('')}</ul>`:`<p>${esc(t)}</p>`).join('');$('ga').src=u(S.a);$('gb').src=u(S.b);$('ga').alt=A.n+': '+c[S.a];$('gb').alt=B.n+': '+c[S.b];rangka($('geser'),$('ga'),$('gb'));
    $('geser').classList.toggle('luar',S.tab==='luar');$('la').textContent=A.n;$('lb').textContent=B.n;$('kap').innerHTML=satu?`<span>${esc(c[S.a])}</span>`:c[S.a]===c[S.b]?`<span>Bahagian ini sama: ${esc(c[S.a])}</span>`:`<span>${esc(c[S.a])}</span><span>${esc(c[S.b])}</span>`}
  const baris=Object.values(s.s).flat(),lain=baris.filter(r=>r[S.a+1]!==r[S.b+1]).length,dp=B.p-A.p,dm=Math.round(cb.mo)-Math.round(ca.mo),L=dp<0?A:B;
  $('jum').innerHTML=S.a===S.b?'<p>Pilih dua varian yang berlainan untuk banding.</p>':`<p><strong>${rm(Math.abs(dp))}</strong><span>Beza Harga</span></p><p><strong>${rm(Math.abs(dm))}</strong><span>Beza Sebulan (Deposit 10%, 9 Tahun)</span></p><p><strong>${lain}</strong><span>Spek Berbeza</span></p>`;
  const lo=Math.min(S.a,S.b),hi=Math.max(S.a,S.b),P=s.plus.filter(p=>p[2]>lo&&p[2]<=hi);$('tambah').hidden=!P.length;$('tambahTajuk').textContent=`Lebih Dalam ${k.n} ${k.v[hi].n}`;
  $('ciri').innerHTML=P.map(p=>`<figure><img src="assets/spek/f-${p[0]}.webp?v=2" alt="" loading="lazy" width="560" height="480"><figcaption>${esc(p[1])}<small>${p[2]===k.v.length-1?'Hanya '+esc(k.v[p[2]].n):'Bermula dari '+esc(k.v[p[2]].n)}</small></figcaption></figure>`).join('');$('ciri').scrollLeft=0;rangkaSemua($('ciri'));
  const all=S.mod==='semua',ix=all?k.v.map((_,i)=>i):[S.a,S.b];
  $('jad').className='jad'+(all?' semua':'');$('jad').style.setProperty('--mw',(130+ix.length*96)+'px');
  const badan=Object.entries(s.s).map(([g,R])=>{const r=all?R:R.filter(r=>r[S.a+1]!==r[S.b+1]);return r.length?`<tr class="kum"><th colspan="${ix.length+1}" scope="colgroup">${g}</th></tr>`+r.map(r=>`<tr><th scope="row">${esc(r[0])}</th>${ix.map(i=>`<td>${sel(r[i+1])}</td>`).join('')}</tr>`).join(''):''}).join('');
  $('jad').innerHTML=badan?`<table><thead><tr><th scope="col">Spek</th>${ix.map(i=>`<th scope="col">${esc(k.v[i].n)}</th>`).join('')}</tr></thead><tbody>${badan}</tbody></table>`:'<p>Tiada perbezaan antara dua pilihan ini.</p>';
  $('mod').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.m===S.mod));$('sama').textContent=`Sama untuk semua varian: ${s.sama}.`}

/* ---------- Kalkulator ---------- */
const btn=(L,on,f)=>L.map((x,i)=>`<button type="button" data-i="${i}" aria-pressed="${on(x,i)}">${f(x)}</button>`).join('');
function paparKira(){const k=K(),v=k.v[S.kv],c=kiraS(k),rmM=S.dm==='rm';
  $('km').innerHTML=KERETA.map(x=>`<option value="${x.id}">${penuh(x)}</option>`).join('');$('km').value=k.id;
  $('kv').innerHTML=k.v.map((x,i)=>`<option value="${i}">${esc(x.n)}</option>`).join('');$('kv').value=S.kv;
  const mak=rmM?Math.floor(c.otr*.6/500)*500:50;$('kd').max=mak;$('kd').step=rmM?500:1;$('kd').value=rmM?S.drm:S.d;$('kd').style.setProperty('--isi',Math.min(100,(rmM?S.drm:S.d)/mak*100)+'%');
  $('dU1').textContent=rmM?'RM':'';$('dU2').textContent=rmM?'':'%';if(document.activeElement!==$('di'))$('di').value=rmM?S.drm:S.d;$('kdT').textContent=rmM?`Bersamaan ${pctS(c)}%`:`Bersamaan ${rm(c.dp)}`;
  $('dm').querySelectorAll('button').forEach(b=>b.setAttribute('aria-pressed',b.dataset.d===S.dm));
  $('dc').innerHTML=(rmM?[0,3000,5000,10000,20000]:[0,5,10,15,20]).map(x=>`<button type="button" data-x="${x}" aria-pressed="${x===(rmM?S.drm:S.d)}">${x===0?'Tanpa Deposit':rmM?rm(x):x+'%'}</button>`).join('');
  $('ky').innerHTML=btn(KD.tahun,x=>x===S.y,x=>x+' thn');$('kn').innerHTML=btn(NCD,(x,i)=>i===S.n,x=>x+'%');
  $('ki').src=gbr(k,S.w);$('kn1').textContent=`${penuh(k)} ${v.n}, kadar ${k.r}% setahun`;papanPit(c.mo);
  $('kr').innerHTML=[['Harga OTR tanpa insurans',v.p],['Insurans',c.ins],['Deposit',c.dp],['Jumlah pinjaman',c.loan]].map(r=>`<div><dt>${r[0]}</dt><dd>${rm(r[1])}</dd></div>`).join('')}

/* Papan pit: setiap angka ada petak sendiri, petak yang berubah sahaja terbalik */
let pitLama='';function papanPit(n){const t=String(Math.round(n));$('kb').innerHTML=`<span class="sr">${rm(n)}</span><span class="pit" aria-hidden="true"><em>RM</em>${[...t].map((x,i)=>`<i${pitLama.padStart(t.length)[i]!==x?' class="ganti"':''}>${x}</i>`).join('')}</span><small>Sebulan</small>`;pitLama=t}

/* Meter pacuan: jarum menunjuk bajet ansuran, setiap tanda ialah satu model Proton */
const MAK=1500,sudut=n=>-120+240*Math.min(1,n/MAK),titik=(d,r)=>{const a=(d-90)*Math.PI/180;return[(200+r*Math.cos(a)).toFixed(1),(200+r*Math.sin(a)).toFixed(1)]},lengkung=(a,b,r)=>`M${titik(a,r)}A${r} ${r} 0 ${b-a>180?1:0} 1 ${titik(b,r)}`;
function meter(had,L){const boleh=new Set(L.map(x=>x.k.id)),a=sudut(had);
  if(!$('meter').firstElementChild){let g=`<path class="rel" d="${lengkung(-120,120,170)}"/><path class="isi" id="mIsi" pathLength="100"/>`;for(let v=0;v<=MAK;v+=50){const d=sudut(v),b=v%250===0,[x1,y1]=titik(d,b?146:150),[x2,y2]=titik(d,b?128:142);g+=`<path class="${b?'takuk b':'takuk'}" d="M${x1} ${y1}L${x2} ${y2}"/>`;if(b){const[x,y]=titik(d,107);g+=`<text x="${x}" y="${+y+5}">${v}</text>`}}
    g+=KERETA.map(k=>{const d=sudut(kira(k,0).mo),[x1,y1]=titik(d,158),[x2,y2]=titik(d,186);return`<path class="model" data-id="${k.id}" d="M${x1} ${y1}L${x2} ${y2}"><title>${penuh(k)}</title></path>`}).join('');
    g+='<g class="jarum" id="jarum"><path d="M194 214 198.500 62h3L206 214z"/><circle cx="200" cy="200" r="17"/></g>';$('meter').innerHTML=g}
  $('mIsi').setAttribute('d',lengkung(-120,120,170));$('mIsi').style.strokeDashoffset=100-(a+120)/2.4;$('jarum').style.transform=`rotate(${a}deg)`;$('meter').querySelectorAll('.model').forEach(m=>m.classList.toggle('boleh',boleh.has(m.dataset.id)))}

/* ---------- Ikut gaji ---------- */
function paparGaji(){const had=S.gaji*.3,L=KERETA.map(k=>{let t=-1;if(!k.ev||S.gaji>=3000)k.v.forEach((v,i)=>{if(kira(k,i).mo<=had)t=i});return{k,t}}).filter(x=>x.t>=0).sort((a,b)=>kira(a.k,0).mo-kira(b.k,0).mo);
  meter(had,L);$('gres').innerHTML=S.gaji?`<p><span>Bajet Ansuran Sehingga</span><strong>${rm(had)}</strong><span>Sebulan</span></p><p><span>Pilihan Proton</span><strong>${L.length}</strong><span>Model</span></p>${L.length?'':'<p class="penuh"><span>Deposit Lebih Atau Trade-In Boleh Bantu. Tanya Kami Dulu.</span></p>'}`:'<p><span>Taip Gaji Untuk Lihat Kereta Yang Sesuai</span></p>';
  $('gc').innerHTML=[1800,2500,3000,4000,5000].map(x=>`<button type="button" data-x="${x}" aria-pressed="${x===S.gaji}">${rm(x)}</button>`).join('');
  $('glist').innerHTML=L.map(({k,t})=>`<button data-k="${k.id}" data-v="0"><img src="${kecil(k)}" alt="" loading="lazy" width="480" height="240"><b>${penuh(k)}</b><span>Serendah</span><strong>${rm(kira(k,0).mo)} <small>Sebulan</small></strong><em>${t?'Sesuai Hingga Varian '+esc(k.v[t].n):'Varian '+esc(k.v[0].n)}</em></button>`).join('')}

function pilih(id,opt={}){const k=K(id),baru=k.id!==S.id;S.id=k.id;if(baru||opt.reset){S.w=0;S.a=0;S.b=k.v.length-1;S.kv=0}if(opt.v!=null)S.kv=opt.v;
  paparHero();paparBeza();paparKira();pautan();if(!$('fModel').dataset.usik)$('fModel').value=penuh(k);if(!opt.dari3d&&show3d)show3d.pergi(k.id)}
const sebaris=()=>KERETA;
const langkah=n=>{const L=sebaris();pilih(L[(L.findIndex(k=>k.id===S.id)+n+L.length)%L.length].id)};

/* ---------- Kawalan ---------- */
const klik=(id,q,f)=>$(id).addEventListener('click',e=>{const b=e.target.closest(q);if(b)f(b.dataset,b)});
klik('warna','[data-w]',d=>{S.w=+d.w;paparHero();paparKira();pautan();show3d&&show3d.warna(S.id,gbr(K(),S.w))});
$('sebelum').onclick=()=>langkah(-1);$('seterus').onclick=()=>langkah(1);
document.querySelectorAll('[data-jalur]').forEach(j=>j.addEventListener('click',e=>{const b=e.target.closest('[data-k]');if(b)pilih(b.dataset.k)}));
$('va').onchange=e=>{S.a=+e.target.value;paparBeza();pautan()};$('vb').onchange=e=>{S.b=+e.target.value;S.kv=S.b;paparBeza();paparKira();pautan()};
klik('tab','[data-t]',d=>{S.tab=d.t;paparBeza()});
/* Garis condong: tarik dari mana-mana tempat pada gambar, jari atau tetikus. Skrol menegak kekal biasa. */
const setGaris=p=>{p=Math.max(0,Math.min(100,p));$('gs').value=p;$('geser').style.setProperty('--p',p+'%')};
$('gs').oninput=e=>setGaris(+e.target.value);
{const g=$('geser');let tarik=false;const ikut=e=>{const r=g.getBoundingClientRect();setGaris((e.clientX-r.left)/r.width*100)};
g.addEventListener('pointerdown',e=>{if(e.button||g.classList.contains('satu'))return;tarik=true;g.classList.remove('ajak');g.classList.add('ditarik');g.setPointerCapture(e.pointerId);ikut(e)});
g.addEventListener('pointermove',e=>{if(tarik)ikut(e)});for(const t of['pointerup','pointercancel'])g.addEventListener(t,()=>{tarik=false;g.classList.remove('ditarik')});
g.addEventListener('dragstart',e=>e.preventDefault());
new IntersectionObserver(([e],o)=>{if(!e.isIntersecting)return;o.disconnect();(function ajak(){if(g.classList.contains('tunggu')||g.classList.contains('satu'))return setTimeout(ajak,250);g.classList.add('ajak');setTimeout(()=>g.classList.remove('ajak'),2400)})()},{threshold:.6}).observe(g)}

klik('mod','[data-m]',d=>{S.mod=d.m;paparBeza()});
$('km').onchange=e=>pilih(e.target.value);$('kv').onchange=e=>{S.kv=+e.target.value;paparKira();pautan()};
const setD=n=>{const c=kiraS();if(S.dm==='rm')S.drm=Math.round(Math.max(0,Math.min(n||0,c.otr)));else S.d=Math.max(0,Math.min(n||0,100));paparKira();pautan()};
$('kd').oninput=e=>setD(+e.target.value);$('di').oninput=e=>setD(+e.target.value);$('di').onblur=()=>paparKira();klik('dc','[data-x]',d=>setD(+d.x));
klik('dm','[data-d]',d=>{if(d.d===S.dm)return;const c=kiraS();if(d.d==='rm')S.drm=Math.round(c.dp/100)*100;else S.d=Math.round(c.dp/c.otr*100);S.dm=d.d;paparKira();pautan()});
klik('ky','[data-i]',d=>{S.y=KD.tahun[d.i];paparKira();pautan()});klik('kn','[data-i]',d=>{S.n=+d.i;paparKira();pautan()});
const angka=n=>n?n.toLocaleString('en-MY'):'';
$('gj').oninput=e=>{const t=e.target,kanan=t.value.slice(t.selectionStart).replace(/\D/g,'').length;S.gaji=Math.min(99999,+t.value.replace(/\D/g,'')||0);t.value=angka(S.gaji);let p=t.value.length,c=kanan;while(c>0&&p>0){p--;if(/\d/.test(t.value[p]))c--}t.setSelectionRange(p,p);paparGaji()};
let pilihG=false;$('gj').addEventListener('focus',()=>{pilihG=true});$('gj').addEventListener('click',e=>{if(pilihG){pilihG=false;e.target.setSelectionRange(0,e.target.value.length)}});$('gj').addEventListener('keydown',()=>{pilihG=false});$('gj').onkeydown=e=>{if(e.key==='Enter')e.target.blur()};
klik('gc','[data-x]',d=>{S.gaji=+d.x;$('gj').value=angka(S.gaji);paparGaji()});
klik('glist','[data-k]',d=>{pilih(d.k,{v:+d.v});S.dm='pct';S.d=10;S.y=9;S.n=0;paparKira();pautan();location.hash='kira'});
$('gal').innerHTML=[9,16,5,20,11,15,12,18,10,6,17].map(n=>{const p=`assets/delivery/${String(n).padStart(2,'0')}.webp`;return`<button data-s="${p}" aria-label="Besarkan gambar serahan"><img src="${p}" alt="Serahan kereta baharu kepada pelanggan" loading="lazy" width="600" height="800"></button>`}).join('');
rangkaSemua($('gal'));klik('gal','[data-s]',d=>{$('lbi').src=d.s;$('besar').showModal()});$('lbx').onclick=()=>$('besar').close();$('besar').onclick=e=>{if(e.target===$('besar'))$('besar').close()};
/* Galeri bergerak sendiri dan berpusing tanpa henti: lapan gambar pertama disalin di hujung, kemudian kedudukan dipulangkan ke awal tanpa disedari.
   Berhenti sementara apabila disentuh, tetikus di atasnya, gambar dibesarkan, atau galeri tidak kelihatan. */
{const diam=matchMedia('(prefers-reduced-motion: reduce)');
const G=$('gal'),asal=[...G.children];asal.slice(0,8).forEach(b=>{const c=b.cloneNode(true);c.tabIndex=-1;c.setAttribute('aria-hidden','true');G.append(c)});rangkaSemua(G);
const pusing=()=>G.children[asal.length].offsetLeft-asal[0].offsetLeft,balik=()=>{const p=pusing();if(p>0&&G.scrollLeft>=p-2)G.scrollLeft-=p};
const gerak=n=>{balik();if(n<0&&G.scrollLeft<4)G.scrollLeft+=pusing();G.scrollBy({left:n*(asal[0].offsetWidth+8),behavior:diam.matches?'instant':'smooth'})};
let slaid=!diam.matches,rehat=0,atas=false,nampak=false;const tangguh=ms=>{rehat=Math.max(rehat,Date.now()+ms)};
const butangSlaid=()=>{$('dj').classList.toggle('henti',!slaid);$('dj').setAttribute('aria-label',slaid?'Jeda slaid':'Mainkan slaid')};butangSlaid();
$('dj').onclick=()=>{slaid=!slaid;rehat=0;butangSlaid();if(slaid)gerak(1)};$('dl').onclick=()=>{tangguh(6000);gerak(-1)};$('dr').onclick=()=>{tangguh(6000);gerak(1)};
for(const t of['pointerdown','touchstart','touchmove','touchend','wheel','keydown'])G.addEventListener(t,()=>tangguh(5000),{passive:true});
G.addEventListener('pointerenter',e=>{if(e.pointerType==='mouse')atas=true});G.addEventListener('pointerleave',()=>{atas=false});
new IntersectionObserver(([e])=>{nampak=e.isIntersecting},{threshold:.4}).observe(G);
setInterval(()=>{if(slaid&&nampak&&!atas&&!document.hidden&&!$('besar').open&&Date.now()>rehat&&!G.querySelector(':focus-visible'))gerak(1)},3000);
$('gal').addEventListener('keydown',e=>{if(e.key==='ArrowLeft'||e.key==='ArrowRight'){e.preventDefault();gerak(e.key==='ArrowLeft'?-1:1)}});}

/* ---------- Borang ---------- */
const tel=p=>String(p).replace(/[\s\-()]/g,'').replace(/^\+?60(?=1)/,'0');
$('lead').addEventListener('input',e=>e.target.classList.remove('salah'));$('fModel').addEventListener('change',e=>e.target.dataset.usik=1);
$('lead').addEventListener('submit',async e=>{e.preventDefault();if($('fWebsite').value)return;const kj=document.querySelector('[name=kerja]:checked');let salah=null;
  const cek=(id,ok)=>{$(id).classList.toggle('salah',!ok);if(!ok)salah=salah||$(id)};cek('fNama',$('fNama').value.trim().length>1);cek('fPhone',/^01\d{8,9}$/.test(tel($('fPhone').value)));cek('fLokasi',$('fLokasi').value.trim().length>1);cek('fModel',$('fModel').value);if(!kj)salah=salah||$('k1');cek('fGaji',+$('fGaji').value>0);cek('fOk',$('fOk').checked);
  const R=$('ralat');if(salah){const pesan={fNama:'Isi nama penuh.',fPhone:'Semak nombor telefon, contohnya 012-345 6789.',fLokasi:'Isi lokasi anda.',fModel:'Pilih model kereta.',k1:'Pilih jenis pekerjaan.',fGaji:'Isi pendapatan bersih sebulan.',fOk:'Tandakan persetujuan untuk dihubungi.'};R.textContent=pesan[salah.id];R.hidden=false;salah.focus();return}R.hidden=true;
  const k=K(),c=kiraS(k),d={action:'lead',website:'',page:location.href.split('#')[0],nama:$('fNama').value.trim(),lokasi:$('fLokasi').value.trim(),model:$('fModel').value,phone:tel($('fPhone').value),kerja:kj.value,gaji:+$('fGaji').value};
  const ayatK=en=>d.model===penuh(k)?`${k.v[S.kv].n}, deposit ${rm(c.dp)} (${pctS(c)}%), ${S.y} ${en?'years':'tahun'}, ${rm(c.mo)}${en?' a month':' sebulan'}`:'',kiraan=ayatK(L==='en');d.calc=(L==='en'?'[English] ':'')+ayatK(false);
  $('siapWa').href=wa(L==='en'?`I would like to check my loan eligibility.\n\nName: ${d.nama}\nPhone: ${d.phone}\nLocation: ${d.lokasi}\nModel: ${d.model}\nEmployment: ${window.TERJEMAH(d.kerja)}\nNet income: ${rm(d.gaji)}${kiraan&&'\nCalculation: '+kiraan}`:`saya ingin semak kelayakan loan.\n\nNama: ${d.nama}\nTelefon: ${d.phone}\nLokasi: ${d.lokasi}\nModel: ${d.model}\nPekerjaan: ${d.kerja}\nPendapatan bersih: ${rm(d.gaji)}${kiraan&&'\nKiraan: '+kiraan}`);
  const H=$('hantar'),tamat=(t,ok)=>{H.hidden=true;$('siap').hidden=false;$('siap').classList.toggle('terima',!!ok);$('siapT').textContent=t;$('siapWa').focus()};
  /* Dengan database: masuk Google Sheet dan emel. Tanpa database, atau jika talian gagal: WhatsApp. */
  if(!KD.api)return tamat('Butiran lengkap. Tekan butang di bawah untuk hantar kepada Bam Bil melalui WhatsApp.');
  H.disabled=true;H.classList.add('sibuk');H.firstElementChild.textContent='Menghantar';
  try{const j=await(await fetch(KD.api,{method:'POST',headers:{'Content-Type':'text/plain;charset=utf-8'},body:JSON.stringify(d),signal:AbortSignal.timeout(15000)})).json();if(!j.ok)throw 0;tamat('Butiran diterima. Bam Bil akan hubungi anda secepat mungkin.',true)}
  catch{tamat('Borang tidak dapat dihantar sekarang. Hantar butiran yang sama melalui WhatsApp.')}
  H.disabled=false;H.classList.remove('sibuk');H.firstElementChild.textContent='Semak Kelayakan Saya'});
$('lead').addEventListener('input',()=>{$('hantar').hidden=false;$('siap').hidden=true});

/* ---------- Window: setiap bahagian satu paparan, bertukar serta-merta ---------- */
const HAL=[...document.querySelectorAll('[data-hal]')],NAMA=HAL.map(h=>h.dataset.hal),LAMA={atas:'utama',beza:'perbezaan',borang:'kelayakan',tradein:'kelayakan'},tenang=matchMedia('(prefers-reduced-motion:reduce)');
let kini='';function naik(){$('naik').classList.toggle('ada',scrollY>innerHeight*1.1&&document.body.scrollHeight>innerHeight*3.4)}
const tuju=()=>{const h=location.hash.slice(1),n=LAMA[h]||h;return NAMA.includes(n)?n:'utama'};
function buka(n,fokus){kini=n;HAL.forEach(h=>h.hidden=h.dataset.hal!==n);document.body.dataset.kini=n;document.querySelectorAll('.links a,.tabbar a').forEach(a=>a.getAttribute('href')==='#'+n?a.setAttribute('aria-current','page'):a.removeAttribute('aria-current'));
  scrollTo({top:0,behavior:'instant'});document.querySelectorAll('[data-jalur]').forEach(j=>{const on=j.querySelector('[aria-pressed=true]');if(on&&j.clientWidth)j.scrollLeft=on.offsetLeft-j.offsetLeft-(j.clientWidth-on.offsetWidth)/2});if(fokus)$('isi').focus({preventScroll:true});HAL.find(h=>!h.hidden).querySelectorAll('.sorok').forEach(e=>{if(e.getBoundingClientRect().top<innerHeight)e.classList.remove('sorok')});naik()}
function tukar(){const n=tuju();if(n===kini)return scrollTo({top:0,behavior:'smooth'});if(tenang.matches)return buka(n,true);
  buka(n,true);const h=HAL.find(h=>!h.hidden);h.classList.remove('masuk');void h.offsetWidth;h.classList.add('masuk')}
addEventListener('hashchange',tukar);
/* tirai pembuka: sekali sahaja semasa website dibuka, kemudian dibuang daripada halaman */
$('buka').addEventListener('animationend',e=>{if(e.target===$('buka'))e.target.remove()});
/* butang naik ke atas: muncul selepas lebih kurang satu skrin */
$('naik').onclick=()=>{scrollTo({top:0,behavior:tenang.matches?'instant':'smooth'});$('isi').focus({preventScroll:true})};addEventListener('scroll',naik,{passive:true});
/* muncul perlahan semasa skrol: sekali sahaja, dan tidak untuk bahagian yang sudah nampak semasa window dibuka */
if(!tenang.matches&&'IntersectionObserver'in window){const io=new IntersectionObserver(E=>E.forEach(e=>{if(!e.isIntersecting)return;io.unobserve(e.target);if(!e.target.classList.contains('sorok'))return;e.target.classList.remove('sorok');e.target.classList.add('timbul')}),{rootMargin:'0px 0px -7% 0px'});
  document.querySelectorAll('#jum,#tambah,.spekhead,#jad,#glist,.gh,#gal,.urus li,.urus aside,.pintu a').forEach(e=>{e.classList.add('sorok');io.observe(e)})}
document.addEventListener('click',e=>{const a=e.target.closest('a[href^="#"]');if(a&&a.getAttribute('href')==='#'+kini){e.preventDefault();scrollTo({top:0,behavior:'smooth'})}});
/* butang memandu: kereta meluncur dulu, kemudian window bertukar */
document.addEventListener('click',e=>{const b=e.target.closest('.btn');if(!b||!b.querySelector('.keta')||tenang.matches)return;const h=b.getAttribute('href')||'';b.classList.remove('pandu');void b.offsetWidth;b.classList.add('pandu');setTimeout(()=>b.classList.remove('pandu'),900);
  if(h[0]==='#'&&h!=='#'+kini&&!e.ctrlKey&&!e.metaKey&&!e.shiftKey){e.preventDefault();setTimeout(()=>{location.hash=h},160)}});
/* ikon menu dilukis semula bila ditekan */
document.querySelectorAll('.tabbar svg *,.pintu a>svg:first-child *').forEach(p=>p.setAttribute('pathLength',1));
document.querySelector('.tabbar').addEventListener('click',e=>{const a=e.target.closest('a');if(!a||tenang.matches)return;a.classList.remove('lukis');void a.offsetWidth;a.classList.add('lukis');setTimeout(()=>a.classList.remove('lukis'),1100)});
/* riak cahaya pada butang */
document.addEventListener('pointerdown',e=>{const b=e.target.closest('.btn');if(!b||tenang.matches)return;const r=b.getBoundingClientRect(),i=document.createElement('i');i.className='riak';i.style.left=e.clientX-r.left+'px';i.style.top=e.clientY-r.top+'px';b.append(i);setTimeout(()=>i.remove(),650)});

/* ---------- Setiap perkataan huruf besar di depan ---------- */
const UNIT=/^(mm|km|kg|cc|kw|kwh|nm|e\.mas\d?)$/i,besar=s=>s.replace(/[^\s(\/"\-]+/g,w=>/^[a-z]/.test(w)&&!UNIT.test(w.replace(/[.,)]+$/,''))&&!w.includes('@')?w[0].toUpperCase()+w.slice(1):w);
/* Teks asal BM disimpan pada setiap nod, jadi bahasa boleh ditukar bila-bila masa tanpa muat semula. */
const asal=new WeakMap(),akhir=new WeakMap(),papar=s=>besar(L==='en'?window.TERJEMAH(s):s);
const tulis=n=>{const b=papar(asal.get(n));akhir.set(n,b);if(n.data!==b)n.data=b};
const tapis=n=>{if(n.nodeType===3){if(!akhir.has(n)||akhir.get(n)!==n.data){asal.set(n,n.data);tulis(n)}}else if(n.nodeType===1&&!/^(SCRIPT|STYLE)$/.test(n.tagName)){atribut(n);n.childNodes.forEach(tapis)}};
const atribut=e=>['placeholder','aria-label'].forEach(a=>{if(!e.hasAttribute(a))return;const s='asal'+a.replace('-','');if(e.dataset[s]==null)e.dataset[s]=e.getAttribute(a);const v=a==='placeholder'?papar(e.dataset[s]):L==='en'?window.TERJEMAH(e.dataset[s]):e.dataset[s];if(e.getAttribute(a)!==v)e.setAttribute(a,v)});
new MutationObserver(M=>M.forEach(m=>m.type==='characterData'?tapis(m.target):m.addedNodes.forEach(tapis))).observe(document.body,{childList:true,subtree:true,characterData:true});
function bahasa(l,simpan){L=l==='en'?'en':'ms';document.documentElement.lang=L;document.querySelectorAll('[data-bahasa]').forEach(b=>b.setAttribute('aria-pressed',b.dataset.bahasa===L));
  const semua=n=>{if(n.nodeType===3)akhir.has(n)?tulis(n):tapis(n);else if(n.nodeType===1&&!/^(SCRIPT|STYLE)$/.test(n.tagName)){atribut(n);n.childNodes.forEach(semua)}};semua(document.body);if(K())pautan();if(simpan)try{localStorage.setItem('bambil_lang',L)}catch{}}
document.querySelector('.bahasa').addEventListener('click',e=>{const b=e.target.closest('[data-bahasa]');if(b&&b.dataset.bahasa!==L)bahasa(b.dataset.bahasa,true)});

/* ---------- Mula ---------- */
function mula(simpan){bina();$('fModel').innerHTML='<option value="">Pilih model</option>'+KERETA.map(k=>`<option>${penuh(k)}</option>`).join('')+'<option value="Belum pasti">Belum pasti, perlukan cadangan</option>';pilih(S.id,simpan?{}:{reset:true});paparGaji()}
mula();buka(tuju());$('tt').href=KD.tiktok;
/* Harga daripada database, dipakai hanya jika lengkap dan masuk akal */
if(KD.api)fetch(KD.api+'?action=harga',{signal:AbortSignal.timeout(8000)}).then(r=>r.json()).then(j=>{if(!j.ok||!j.harga)return;let ada=false;window.MODEL.forEach(m=>{const h=j.harga[m.id];if(!h||h.harga.length!==m.harga.length||!h.harga.every(([p,i])=>p>10000&&i>=0)||!(h.kadar>0&&h.kadar<15))return;m.harga=h.harga;m.kadar=h.kadar;ada=true});if(ada){mula(S);bahasa(L)}}).catch(()=>{});
{let l=(location.search.match(/[?&]lang=(en|ms)\b/)||[])[1];if(!l)try{l=localStorage.getItem('bambil_lang')}catch{}bahasa(l||'ms')}
/* Isi borang dan pilihan kekal jika halaman dikemas kini semasa dibuka */
{const M=['fNama','fPhone','fLokasi','fModel','fGaji'],pulih=d=>{if(!d||!d.S)return;Object.assign(S,d.S);mula(S);M.forEach(i=>{if(d.f&&d.f[i])$(i).value=d.f[i]});paparBeza();paparKira();$('gj').value=angka(S.gaji)};
window.claude?.hot?.snapshot?.(()=>({S,f:Object.fromEntries(M.map(i=>[i,$(i).value]))}));window.claude?.hot?.ready?window.claude.hot.ready(pulih):pulih(window.claude?.hot?.data)}
import('./pameran.js').then(m=>{show3d=m.mula({pentas:$('pentas'),kanvas:$('kanvas'),senarai:()=>KERETA.map(k=>({id:k.id,cat:k.n,len:k.s.len,src:gbr(k,k.id===S.id?S.w:0),kecil:kecil(k,k.id===S.id?S.w:0),bayang:`assets/car/b-${k.w[0][2].slice(0,k.w[0][2].lastIndexOf(k.w[0][0].toLowerCase().replace(/ /g,'-'))-1)}.webp`})),mula:S.id,ubah:id=>pilih(id,{dari3d:true})})}).catch(e=>console.warn('3D tidak dimuatkan, guna gambar biasa.',e));
}
