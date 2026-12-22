import cv2,numpy as np,json,sys
S=sys.argv[1]; im=cv2.imread(f"{S}/raw/t.png"); print(im.shape); H,W=im.shape[:2]
K=4; up=cv2.resize(im,None,fx=K,fy=K,interpolation=cv2.INTER_CUBIC); up=cv2.GaussianBlur(up,(0,0),2.2)
f=up.astype(np.float32); lum=f.mean(2); sat=f.max(2)-f.min(2)
ink=lum<205
gold=ink&(sat>45); dark=ink&~gold
# dark letters only: gold fringe cleaned by opening
gold=cv2.morphologyEx(gold.astype(np.uint8),cv2.MORPH_OPEN,np.ones((7,7))); dark=cv2.morphologyEx((ink&(gold==0)).astype(np.uint8),cv2.MORPH_OPEN,np.ones((5,5)))
out=[]
def add(mask,col):
    cs,h=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_NONE)
    if h is None: return
    for i,c in enumerate(cs):
        if h[0][i][3]!=-1 or cv2.contourArea(c)<250: continue
        def simp(c):
            p=c[:,0,:].astype(np.float32); n=len(p); k=np.array([1,2,3,2,1],np.float32); k/=k.sum()
            q=sum(np.roll(p,j-2,0)*k[j] for j in range(5)); a=cv2.approxPolyDP(q.reshape(-1,1,2),1.1,True)[:,0,:]
            return [[round(float(x)/K,2),round(float(y)/K,2)] for x,y in a]
        holes=[]; j=h[0][i][2]
        while j!=-1:
            if cv2.contourArea(cs[j])>60: holes.append(simp(cs[j]))
            j=h[0][j][0]
        x,y,w,hh=cv2.boundingRect(c); cy=(y+hh/2)/K
        grp='mark' if cy<700 else 'salam' if cy<840 else 'auto' if cy<920 else 'tag'
        out.append(dict(c=col,g=grp,x=x/K,p=simp(c),h=holes))
add(gold,'gold'); add(dark,'dark')
print(len(out),{(o['g'],o['c']):sum(1 for a in out if a['g']==o['g'] and a['c']==o['c']) for o in out}, sum(len(o['p']) for o in out))
json.dump(out,open(f"{S}/logo.json",'w'))
v=np.full((H*2,W*2,3),255,np.uint8)
for o in out:
    cv2.fillPoly(v,[ (np.array(q)*2).astype(np.int32) for q in [o['p']]+o['h']],(80,160,200) if o['c']=='gold' else (40,30,30),cv2.LINE_AA)
cv2.imwrite(f"{S}/sheets/logo.png",cv2.resize(v,None,fx=.4,fy=.4,interpolation=cv2.INTER_AREA))
