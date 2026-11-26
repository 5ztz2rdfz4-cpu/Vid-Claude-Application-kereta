import fs from 'fs';
import {feature} from 'topojson-client';
import {geoMercator, geoPath} from 'd3-geo';
const topo = JSON.parse(fs.readFileSync('node_modules/world-atlas/countries-10m.json'));
const countries = feature(topo, topo.objects.countries);
const want = {'458':'MY','360':'ID','702':'SG','764':'TH'};
const feats = countries.features.filter(f => want[f.id]);
// framing box (lon/lat) for the projection
const box = {type:'Feature',geometry:{type:'Polygon',coordinates:[[[100.9,3.75],[104.3,3.75],[104.3,1.2],[100.9,1.2],[100.9,3.75]]]}};
const W=1080, X0=100, X1=980, Y0=450, Y1=1010;
const proj = geoMercator().fitExtent([[X0,Y0],[X1,Y1]], box); proj.clipExtent([[-20,300],[1100,1100]]);
const path = geoPath(proj).digits(1);
const out = {land:{}, pts:{}, route:[]};
for (const f of feats) out.land[want[f.id]] = path(f);
const P = {
  KL:[101.6869,3.1390], BP:[102.9325,1.8548], YP:[103.0656,2.0136], SEREMBAN:[101.9381,2.7259], MELAKA:[102.2501,2.1896], JB:[103.7414,1.4927], SG:[103.8198,1.3521]
};
for (const [k,v] of Object.entries(P)) out.pts[k] = proj(v).map(n=>+n.toFixed(1));
// approximate PLUS E2 alignment then Federal road to Batu Pahat
const R = [[101.6869,3.1390],[101.7100,3.0600],[101.7700,2.9300],[101.8000,2.8200],[101.9000,2.7600],[102.0500,2.6200],[102.2300,2.4000],[102.2900,2.2700],[102.4600,2.2200],[102.7300,2.1500],[102.9000,2.0800],[103.0300,2.0500],[103.0656,2.0136],[103.1000,1.9600],[103.1800,1.9200],[103.0500,1.8800],[102.9325,1.8548]];
const rp = R.map(p=>proj(p));
// sample evenly along route
const seg=[];let L=0;for(let i=1;i<rp.length;i++){const d=Math.hypot(rp[i][0]-rp[i-1][0],rp[i][1]-rp[i-1][1]);seg.push(d);L+=d;}
const S=[];for(let k=0;k<=200;k++){let t=L*k/200,i=0;while(i<seg.length-1&&t>seg[i]){t-=seg[i];i++;}const f=seg[i]?Math.min(1,t/seg[i]):0;const a=rp[i],b=rp[i+1];S.push([+(a[0]+(b[0]-a[0])*f).toFixed(1),+(a[1]+(b[1]-a[1])*f).toFixed(1),+(Math.atan2(b[1]-a[1],b[0]-a[0])*180/Math.PI).toFixed(1)]);}
out.samples=S; out.len=+L.toFixed(1);
// fraction of route at Yong Peng
{let acc=0,best=0,bd=1e9;for(let i=0;i<rp.length;i++){if(i)acc+=seg[i-1];const d=Math.hypot(rp[i][0]-out.pts.YP[0],rp[i][1]-out.pts.YP[1]);if(d<bd){bd=d;best=acc;}}out.ypFrac=+(best/L).toFixed(3);}
out.route = 'M'+rp.map(p=>p.map(n=>n.toFixed(1)).join(',')).join(' L');
// haversine length
const hv=(a,b)=>{const r=Math.PI/180,dl=(b[1]-a[1])*r,dn=(b[0]-a[0])*r;const h=Math.sin(dl/2)**2+Math.cos(a[1]*r)*Math.cos(b[1]*r)*Math.sin(dn/2)**2;return 12742*Math.asin(Math.sqrt(h));};
let km=0; for(let i=1;i<R.length;i++) km+=hv(R[i-1],R[i]);
out.km = Math.round(km);
fs.writeFileSync('map.json', JSON.stringify(out));
console.log('km', out.km, out.pts, Object.fromEntries(Object.entries(out.land).map(([k,v])=>[k,v?v.length:0])));
