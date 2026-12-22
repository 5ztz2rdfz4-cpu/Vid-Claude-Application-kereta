import json,cv2,numpy as np
from shapely.geometry import Polygon,Point
d=json.load(open('logo_raw.json'))
em=max(d['proton'],key=lambda o:o['w']); cx,cy=em['x']+em['w']/2,em['y']+em['H']/2; print('emblem c',cx,cy,em['w'],em['H'])
P=Polygon(em['p'],em['h']).buffer(0)
im=cv2.imread('raw/IMG_4273.png',cv2.IMREAD_UNCHANGED)
# cari jejari dalam gelang: alpha sepanjang sudut 60 darjah
for ang in (75,100,-60,20): 
    r=np.arange(230,345);a=[im[int(np.clip(cy+q*np.sin(np.radians(ang)),0,960)),int(cx+q*np.cos(np.radians(ang))),3] for q in r];print(ang,[int(r[i]) for i in range(1,len(r)) if (a[i]>127)!=(a[i-1]>127)])
R=300;T=P.intersection(Point(cx,cy).buffer(R,128));T=max(T.geoms,key=lambda g:g.area) if T.geom_type!='Polygon' else T
print('tiger',T.area,len(T.interiors))
rd=lambda c:[[round(x,2),round(y,2)] for x,y in list(c.coords)[:-1]]
out=dict(cx=cx,cy=cy,R=em['w']/2,tiger=[])
G=P.intersection(Point(cx,cy).buffer(R,128)); 
for g in (G.geoms if G.geom_type!='Polygon' else [G]):
    if g.area>400: out['tiger'].append(dict(p=rd(g.exterior),h=[rd(i) for i in g.interiors]))
s=sorted([o for o in d['s70'] if 100<o['y']<200],key=lambda o:o['x'])
out['s70']=[dict(p=o['p'],h=o['h'],x=o['x'],w=o['w'],k='big' if o['H']>150 else 'proton') for o in s]
print([(o['k'],round(o['x'])) for o in out['s70']],len(out['tiger']))
json.dump(out,open('g3/assets/logo.json','w'))
x0,x1=int(cx-345),int(cx+345);c=np.zeros((690,690,4),np.uint8);sub=im[0:688,x0:x1];c[2:2+688,:]=sub
cv2.imwrite('g3/assets/emblem.png',c);print(x0)
