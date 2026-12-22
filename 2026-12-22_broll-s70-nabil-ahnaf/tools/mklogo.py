import cv2,numpy as np,json
from shapely.geometry import Polygon
def simp(c,K,eps,r=2):
    p=c[:,0,:].astype(np.float32); k=np.array([1,2,3,2,1],np.float32);k/=k.sum()
    q=sum(np.roll(p,j-2,0)*k[j] for j in range(5)); a=cv2.approxPolyDP(q.reshape(-1,1,2),eps,True)[:,0,:]
    return [[round(float(x)/K,2),round(float(y)/K,2)] for x,y in a]
def polys(mask,K,eps=1.1,amin=250,hmin=60):
    cs,h=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE);out=[]
    for i,c in enumerate(cs):
        if h[0][i][3]!=-1 or cv2.contourArea(c)<amin: continue
        holes=[];j=h[0][i][2]
        while j!=-1:
            if cv2.contourArea(cs[j])>hmin: holes.append(simp(cs[j],K,eps))
            j=h[0][j][0]
        x,y,w,hh=cv2.boundingRect(c);out.append(dict(x=x/K,y=y/K,w=w/K,H=hh/K,p=simp(c,K,eps),h=holes))
    return out
im=cv2.imread('raw/IMG_4273.png',cv2.IMREAD_UNCHANGED);a=im[...,3];K=3
up=cv2.GaussianBlur(cv2.resize(a,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC),(0,0),1.5)
P=polys((up>127).astype(np.uint8),K);print('proton',len(P),[(round(o['x']),round(o['y']),round(o['w']),round(o['H']),len(o['p']),len(o['h'])) for o in P])
s=cv2.imread('raw/IMG_4274.webp');g=cv2.cvtColor(s,cv2.COLOR_BGR2GRAY);K=2
up=cv2.GaussianBlur(cv2.resize(g,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC),(0,0),1.5)
Q=polys((up<128).astype(np.uint8),K);print('s70',len(Q),[(round(o['x']),round(o['y']),round(o['w']),round(o['H']),len(o['p']),len(o['h'])) for o in Q])
json.dump(dict(proton=P,s70=Q),open('logo_raw.json','w'))
