/* Grid permulaan 3D: semua Proton beratur dua lajur atas litar malam. Tukar model, kamera bergerak ke petak seterusnya.
   Gambar kereta ialah gambar rasmi pengeluar, saiznya ikut panjang sebenar setiap model. */
import * as T from '../vendor/three.module.min.js';
export function mula({pentas,kanvas,senarai,mula:id0,ubah}){
  const R=new T.WebGLRenderer({canvas:kanvas,antialias:true,alpha:true,powerPreference:'low-power'});R.setPixelRatio(Math.min(devicePixelRatio,2.5));
  const sc=new T.Scene(),cam=new T.PerspectiveCamera(30,1,.1,90),muat=new T.TextureLoader(),tenang=matchMedia('(prefers-reduced-motion:reduce)').matches;
  sc.fog=new T.Fog(0x0c0c0d,15,44);
  const G=6.2,C=1.75,L=senarai(),N=L.length;let pos=0,arah=0,indeks=0,sapu=2,tx=0,ty=0,px=0,py=0,kx=0,perlu=true,nampak=true,lampu=9;
  const kan=(w,h,f)=>{const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy());return t};
  const ulang=(t,x,y)=>{t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(x,y);return t};
  const baring=(w,h,m,o)=>{const s=new T.Mesh(new T.PlaneGeometry(w,h),m);s.rotation.x=-Math.PI/2;s.renderOrder=o;sc.add(s);return s};
  const PJ=72;                                             // panjang litar yang dilukis
  /* tar: bintik halus dan kesan tayar */
  const tar=ulang(kan(512,512,(g,w,h)=>{g.fillStyle='#2b2c2f';g.fillRect(0,0,w,h);for(let i=0;i<9000;i++){const v=30+Math.random()*46|0;g.fillStyle=`rgba(${v},${v},${v+2},.55)`;g.fillRect(Math.random()*w,Math.random()*h,1.6,1.6)}
    for(const[x,l,a]of[[118,26,.34],[186,22,.28],[330,24,.32],[396,20,.24]]){const q=g.createLinearGradient(x-l,0,x+l,0);q.addColorStop(0,'rgba(8,8,9,0)');q.addColorStop(.5,`rgba(8,8,9,${a})`);q.addColorStop(1,'rgba(8,8,9,0)');g.fillStyle=q;g.fillRect(x-l,0,l*2,h)}}),1,PJ/9);
  const jalan=baring(10.4,PJ,new T.MeshBasicMaterial({map:tar}),0);
  const tepiT=ulang(kan(64,256,g=>{g.fillStyle='#f6b81e';g.fillRect(0,0,64,128);g.fillStyle='#f3f3f1';g.fillRect(0,128,64,128)}),1,PJ/2.6);
  const tepi=[-1,1].map(s=>{const m=baring(.62,PJ,new T.MeshBasicMaterial({map:tepiT}),1);m.position.x=s*5.5;return m});
  const luar=[-1,1].map(s=>{const m=baring(9,PJ,new T.MeshBasicMaterial({color:0x141516}),0);m.position.x=s*10.3;return m});
  /* papan iklan tepi litar */
  const papanT=kan(2048,128,(g,w,h)=>{});const tulisPapan=()=>{const c=papanT.image,g=c.getContext('2d'),w=c.width,h=c.height;const blok=[['#f6b81e','#0c0c0d','BAM BIL JUAL PROTON'],['#f3f3f1','#0c0c0d','KERETA PROTON'],['#0c0c0d','#f6b81e','SERVICE TIPTOP']];let x=0;const lb=[900,600,548];
    blok.forEach(([b,f,t],i)=>{g.fillStyle=b;g.fillRect(x,0,lb[i],h);g.fillStyle=f;g.font='italic 900 82px Saira, "Arial Black", sans-serif';g.textAlign='center';g.textBaseline='middle';g.fillText(t,x+lb[i]/2,h/2+5,lb[i]-60);x+=lb[i]});papanT.needsUpdate=true;perlu=true};
  ulang(papanT,PJ/15,1);const papan=[-1,1].map(s=>{const t=s<0?papanT:papanT.clone();if(s>0){t.wrapS=t.wrapT=T.RepeatWrapping}const m=new T.Mesh(new T.PlaneGeometry(PJ,.94),new T.MeshBasicMaterial({map:t}));m.position.set(s*6.6,.47,0);m.rotation.y=-s*Math.PI/2;m.renderOrder=1;sc.add(m);return m});
  tulisPapan();document.fonts?.load('italic 900 82px Saira').then(()=>{tulisPapan();papan[1].material.map.needsUpdate=true;K.forEach(k=>k.tulis&&k.tulis())}).catch(()=>{});
  /* gerbang lampu mula */
  const gb=new T.Group();sc.add(gb);const hitam=new T.MeshBasicMaterial({color:0x1b1c1f}),besi=new T.MeshBasicMaterial({color:0x34363a});
  const kotak=(w,h,x,y,m)=>{const q=new T.Mesh(new T.BoxGeometry(w,h,.4),m);q.position.set(x,y,0);q.renderOrder=2;gb.add(q)};
  kotak(13.8,.16,0,5.9,besi);kotak(13.8,.16,0,4.75,besi);for(let i=-6;i<=6;i++)if(Math.abs(i)>3)kotak(.09,1.1,i*1.1,5.32,besi);kotak(.34,6,-6.9,3,besi);kotak(.34,6,6.9,3,besi);kotak(6.6,1.45,0,5.3,hitam);
  const silau=kan(128,128,g=>{const r=g.createRadialGradient(64,64,2,64,64,63);r.addColorStop(0,'rgba(255,255,255,1)');r.addColorStop(.18,'rgba(255,255,255,.55)');r.addColorStop(1,'rgba(255,255,255,0)');g.fillStyle=r;g.fillRect(0,0,128,128)});
  const LM=[0,1,2,3,4].map(i=>{const b=new T.Mesh(new T.CircleGeometry(.4,28),new T.MeshBasicMaterial({color:0x2c2d30,fog:false})),s=new T.Sprite(new T.SpriteMaterial({map:silau,color:0xff3a20,transparent:true,opacity:0,depthWrite:false,blending:T.AdditiveBlending,fog:false}));b.position.set((i-2)*1.22,5.3,.6);s.position.set((i-2)*1.22,5.3,.8);s.scale.setScalar(2.3);b.renderOrder=3;s.renderOrder=4;gb.add(b,s);return{b,s}});
  const nyala=n=>LM.forEach((l,i)=>{const on=n>=9?1:i<n?2:0;l.b.material.color.setHex(on===2?0xff3a20:on===1?0xf0a51a:0x2c2d30);l.s.material.color.setHex(on===2?0xff3a20:0xffb52a);l.s.material.opacity=on===2?.95:on?.2:0});nyala(9);
  /* lampu limpah */
  const LP=[];for(let i=0;i<5;i++)for(const s of[-1,1]){const p=new T.Sprite(new T.SpriteMaterial({map:silau,color:0xfff3d6,transparent:true,opacity:.72,depthWrite:false,blending:T.AdditiveBlending,fog:false}));p.scale.set(5.4,3.2,1);p.renderOrder=1;sc.add(p);const t=new T.Mesh(new T.PlaneGeometry(.12,7.4),besi);t.renderOrder=1;sc.add(t);LP.push({p,t,s,i})}
  /* sorotan bawah kereta */
  const sorot=baring(8.4,4.6,new T.MeshBasicMaterial({map:kan(256,256,g=>{const r=g.createRadialGradient(128,128,6,128,128,127);r.addColorStop(0,'rgba(255,250,236,.5)');r.addColorStop(.5,'rgba(255,240,205,.17)');r.addColorStop(1,'rgba(255,236,190,0)');g.fillStyle=r;g.fillRect(0,0,256,256)}),transparent:true,depthWrite:false,fog:false}),2);sorot.position.y=.004;
  /* petak grid: garisan depan dan dua kaki */
  const cat=new T.MeshBasicMaterial({color:0xf3f3f1,transparent:true,opacity:.9}),petak=[...Array(N+2)].map(()=>{const g=new T.Group();for(const[w,h,x,z]of[[3.5,.13,0,1.75],[.13,1.5,-1.69,1],[.13,1.5,1.69,1]]){const m=new T.Mesh(new T.PlaneGeometry(w,h),cat);m.rotation.x=-Math.PI/2;m.position.set(x,.006,z);m.renderOrder=2;g.add(m)}sc.add(g);return g});
  // alfa pradarab: tepi kereta bersih, tiada garis gelap atau putih
  const bahan=()=>new T.MeshBasicMaterial({transparent:true,depthWrite:false,blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneMinusSrcAlphaFactor,toneMapped:false,fog:false});
  const muatkan=(src,f)=>muat.load(src,t=>{t.colorSpace=T.SRGBColorSpace;t.premultiplyAlpha=true;t.anisotropy=Math.min(8,R.capabilities.getMaxAnisotropy());f(t)});
  const satah=new T.PlaneGeometry(1,1);satah.translate(0,.5,0);
  const K=L.map((k,i)=>{const g=new T.Group(),len=k.len/1000*.97,u={value:2},a={value:1},m=new T.Mesh(satah,bahan()),s=new T.Mesh(satah,bahan());
    m.material.onBeforeCompile=s=>{s.uniforms.uS=u;s.uniforms.uA=a;s.fragmentShader=s.fragmentShader.replace('void main() {','uniform float uS;uniform float uA;\nvoid main() {').replace('#include <map_fragment>','#include <map_fragment>\n#ifdef USE_MAP\nfloat q=vMapUv.x+vMapUv.y*.35-uS;diffuseColor.rgb+=smoothstep(0.,.1,q)*(1.-smoothstep(.1,.24,q))*.3*diffuseColor.a;diffuseColor*=uA;\n#endif')};
    s.material.onBeforeCompile=s=>{s.uniforms.uA=a;s.fragmentShader=s.fragmentShader.replace('void main() {','uniform float uA;\nvoid main() {').replace('#include <map_fragment>','#include <map_fragment>\ndiffuseColor*=uA;')};
    s.position.z=-.02;m.visible=s.visible=false;g.add(s,m);sc.add(g);
    /* nama model dicat atas tar, betul-betul depan kereta */
    const ct=kan(1024,256,()=>{}),tulis=()=>{const c=ct.image.getContext('2d');c.clearRect(0,0,1024,256);c.fillStyle='#f3f3f1';c.font='italic 900 232px Saira, "Arial Black", sans-serif';c.textAlign='center';c.textBaseline='middle';c.fillText(k.cat.toUpperCase(),512,140,850);c.globalCompositeOperation='destination-out';for(let j=0;j<900;j++){c.fillStyle=`rgba(0,0,0,${Math.random()*.55})`;c.fillRect(Math.random()*1024,Math.random()*256,1+Math.random()*5,1+Math.random()*2)}c.globalCompositeOperation='source-over';ct.needsUpdate=true;perlu=true};tulis();
    const nm=baring(4.1,1.15,new T.MeshBasicMaterial({map:ct,transparent:true,depthWrite:false,fog:false}),3);nm.position.y=.008;
    const o={...k,i,g,m,b:s,len,u,a,nm,tulis};muatkan(k.bayang,t=>{s.material.map=t;s.material.needsUpdate=true;perlu=true});return o});
  function pasang(k,src,penuh){const n=k.no=(k.no||0)+1;muatkan(src,t=>{if(n!==k.no){t.dispose();return}const lama=k.m.material.map;k.m.material.map=t;k.m.material.needsUpdate=true;if(lama&&lama!==t)lama.dispose();k.h=k.len*t.image.height/t.image.width;k.m.scale.set(k.len,k.h,1);k.b.scale.set(k.len*620/480,k.h*(480*k.h/k.len+140)/(480*k.h/k.len),1);k.b.position.y=-k.h*70/(480*k.h/k.len);k.penuh=penuh;k.m.visible=k.b.visible=true;if(k.i===indeks)pentas.classList.add('siap');perlu=true;if(!penuh&&dekat(k))tajam(k)})}
  const dekat=k=>{const d=((k.i-indeks)%N+N)%N;return d<=1||d===N-1};
  const tajam=k=>{if(k.penuh!==k.src){k.penuh=k.src;pasang(k,k.src,k.src)}};
  const hampir=()=>{tajam(K[indeks]);K.forEach(k=>{if(dekat(k))tajam(k)})};
  const lajur=n=>(((n%2)+2)%2?1:-1)*C,halus=T.MathUtils.smoothstep;
  function letak(){const a=Math.floor(pos),f=pos-a,z0=pos*G;kx=lajur(a)+(lajur(a+1)-lajur(a))*halus(f,0,1);
    for(const k of K){let n=k.i+N*Math.ceil((pos-.98-k.i)/N);const u=n-pos,x=lajur(n);k.g.position.set(x,0,-u*G);k.a.value=halus(u,-.72,-.12)*(1-halus(u,N-3.4,N-1.6));k.m.material.color.setScalar(1-.62*halus(u,0,2.6));k.g.rotation.y=Math.atan2(cam.position.x-x,cam.position.z+u*G)*.85;k.u.value=k.i===indeks?sapu:2;k.g.visible=k.a.value>.01;k.b.renderOrder=20-u;k.m.renderOrder=20.5-u;k.nm.position.set(x,.008,-u*G+(cam.aspect>1.5?2.72:2.46));k.nm.material.opacity=.92*(1-halus(Math.abs(u),.12,.7));k.nm.visible=k.nm.material.opacity>.01}
    petak.forEach((p,i)=>{const n=a-1+i;p.position.set(lajur(n),0,-(n-pos)*G)});
    const geser=z0;tar.offset.y=geser/9%1;tepiT.offset.y=geser/2.6%1;for(const m of[jalan,...tepi,...luar])m.position.z=-PJ/2+12;papan.forEach((m,i)=>{m.position.z=-PJ/2+12;m.material.map.offset.x=(i?-1:1)*(geser/15%1)});
    gb.position.z=-19;LP.forEach(o=>{let z=-o.i*9+(z0%9);if(z>4)z-=45;o.p.position.set(o.s*8.6,7.1,z);o.t.position.set(o.s*8.6,3.6,z);o.p.material.opacity=.72*(1-halus(z,-2,4))});
    sorot.position.set(kx,.004,.35)}
  function saiz(){const w=kanvas.clientWidth,h=kanvas.clientHeight;if(!w||!h)return;R.setSize(w,h,false);cam.aspect=w/h;cam.updateProjectionMatrix();perlu=true}
  function kamera(){const a=cam.aspect,t=Math.tan(cam.fov*Math.PI/360),lebar=a>1.5,d=Math.max(5.15/(2*t*a),lebar?9.6:a>1.1?10.6:7.9);cam.position.set(kx+px*1.3,2.02+py*.35,d);cam.lookAt(kx+px*.15,lebar?1.62:a>1.1?1.5:1.35,0);
    const w=pentas.clientWidth,h=pentas.clientHeight;if(lebar&&w>=900)cam.setViewOffset(w,h,-w*.13,0,w,h);else cam.clearViewOffset()}
  const cari=id=>K.findIndex(k=>k.id===id),beza=(a,b)=>{const d=((a-b)%N+N)%N;return d>N/2?d-N:d};
  function ke(i){indeks=i;arah=pos+beza(i,pos);if(tenang)pos=arah;else lampu=0;sapu=-.3;perlu=true;hampir()}
  function pergi(id){const i=cari(id);if(i>=0&&i!==indeks)ke(i)}
  function warna(id,src){const k=K[cari(id)];if(k){k.src=src;k.penuh=src;pasang(k,src,src);sapu=-.3}}
  // seret untuk maju atau undur satu petak
  let sx=null,sp=0,lx=0,v=0;const LB=()=>Math.min(pentas.clientWidth,760);
  pentas.addEventListener('pointerdown',e=>{if(e.target.closest('button'))return;sx=lx=e.clientX;sp=pos;v=0;pentas.setPointerCapture(e.pointerId)});
  pentas.addEventListener('pointermove',e=>{if(e.pointerType==='mouse'&&!tenang){const b=pentas.getBoundingClientRect();tx=(e.clientX-b.left)/b.width-.5;ty=(e.clientY-b.top)/b.height-.5}if(sx===null){perlu=true;return}v=e.clientX-lx;lx=e.clientX;pos=arah=sp-(e.clientX-sx)/LB()*1.15;perlu=true});
  const lepas=e=>{if(sx===null)return;const d=e.clientX-sx;sx=null;if(e.type==='pointercancel'||Math.abs(d)<24&&Math.abs(v)<3){arah=pos+beza(indeks,pos);perlu=true;return}
    ke(((indeks-Math.sign(d)*Math.max(1,Math.round(Math.abs(d)/LB()*1.15)))%N+N)%N);ubah(K[indeks].id)};
  pentas.addEventListener('pointerup',lepas);pentas.addEventListener('pointercancel',lepas);
  let dulu=0;function lukis(t){requestAnimationFrame(lukis);if(!nampak)return;const dt=Math.min(.05,(t-dulu)/1000);dulu=t;const f=1-Math.exp(-dt*4.6);
    if(Math.abs(arah-pos)>.0004&&sx===null){pos+=(arah-pos)*f;perlu=true}if(sapu<1.6){sapu=tenang?2:sapu+dt*1.5;perlu=true}if(lampu<9){lampu+=dt*8.5;nyala(lampu<6?Math.min(5,Math.floor(lampu)+1):lampu<8?0:9);perlu=true}
    if(Math.abs(tx-px)+Math.abs(ty-py)>.002){px+=(tx-px)*f*.6;py+=(ty-py)*f*.6;perlu=true}
    if(perlu){perlu=false;kamera();letak();kamera();R.render(sc,cam)}}
  new ResizeObserver(saiz).observe(kanvas);new IntersectionObserver(([e])=>{nampak=e.isIntersecting;perlu=true}).observe(pentas);
  kanvas.addEventListener('webglcontextlost',()=>pentas.classList.remove('siap'));
  saiz();indeks=Math.max(0,cari(id0));arah=indeks;pos=tenang?indeks:indeks-.9;lampu=tenang?9:0;K.forEach(k=>pasang(k,k.kecil,''));requestAnimationFrame(lukis);
  return{pergi,warna};
}
