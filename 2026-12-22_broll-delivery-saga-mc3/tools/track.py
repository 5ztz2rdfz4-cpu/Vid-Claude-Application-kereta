import cv2,sys,json,numpy as np
cv2.setNumThreads(2)
S,n=sys.argv[1:3]
REF={'4090':(400,[(272,1735),(932,1348),(1008,1528),(362,1935)]),'4088':(330,[(305,1232),(952,1312),(935,1490),(292,1425)])}[n]
c=cv2.VideoCapture(f"{S}/sdr/IMG_{n}.mp4"); G=[]
while 1:
    ok,f=c.read()
    if not ok: break
    G.append(cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(648,1152),interpolation=cv2.INTER_AREA))
N=len(G); k0,q=REF; q=np.float32(q)/2; Q={k0:q}; info={}
def step(a,b,q):
    ctr=q.mean(0); big=((q-ctr)*np.float32([1.9,2.6])+ctr)
    m=np.zeros_like(a); cv2.fillConvexPoly(m,big.astype(np.int32),255)
    p=cv2.goodFeaturesToTrack(a,500,.006,5,mask=m)
    if p is None or len(p)<12: 
        m[:]=255; p=cv2.goodFeaturesToTrack(a,600,.006,7,mask=m)
    r,s,_=cv2.calcOpticalFlowPyrLK(a,b,p,None,winSize=(25,25),maxLevel=4); bk,s2,_=cv2.calcOpticalFlowPyrLK(b,a,r,None,winSize=(25,25),maxLevel=4)
    ok=(s[:,0]>0)&(s2[:,0]>0)&(np.abs(bk-p).reshape(-1,2).max(1)<.5)
    M,inl=cv2.estimateAffine2D(p[ok],r[ok],ransacReprojThreshold=1.0,maxIters=3000)
    return cv2.transform(q[None],M)[0].astype(np.float32),int(inl.sum()),int(ok.sum())
for rng,d in ((range(k0,N-1),1),(range(k0,0,-1),-1)):
    for k in rng: Q[k+d],i,o=step(G[k],G[k+d],Q[k]); info[k+d]=(i,o)
# betulkan hanyutan: SIFT terus ke frame rujukan
sf=cv2.SIFT_create(1500); 
def reg(k):
    q=Q[k]; ctr=q.mean(0); m=np.zeros_like(G[k]); cv2.fillConvexPoly(m,((q-ctr)*np.float32([1.6,2.0])+ctr).astype(np.int32),255); return sf.detectAndCompute(G[k],m)
K0,D0=reg(k0); fix=[]
for k in range(0,N,6):
    kp,d=reg(k)
    if d is None or len(d)<10: continue
    g=[a for a,*r in cv2.BFMatcher().knnMatch(D0,d,k=2) if r and a.distance<.72*r[0].distance]
    if len(g)<14: continue
    H,i=cv2.findHomography(np.float32([K0[a.queryIdx].pt for a in g]),np.float32([kp[a.trainIdx].pt for a in g]),cv2.RANSAC,2.)
    if H is None or i.sum()<12: continue
    t=cv2.perspectiveTransform(Q[k0][None],H)[0]; fix.append((k,int(i.sum()),round(float(np.abs(t-Q[k]).max()*2),1),t))
print(n,N,'min inliers',min(v[0] for v in info.values()),'drift',[(a,b,c) for a,b,c,_ in fix])
# gabung pembetulan (interp)
good=[(k,t-Q[k]) for k,b,e,t in fix if e<140]
if good:
    ks=[g[0] for g in good]; ds=np.array([g[1] for g in good])
    for k in range(N): Q[k]=Q[k]+np.float32([[np.interp(k,ks,ds[:,i,j]) for j in(0,1)] for i in range(4)])
json.dump([(Q[k]*2).round(1).tolist() for k in range(N)],open(f"{S}/plate_{n}.json",'w'))
c.set(1,0); T=[]
for k in range(N):
    ok,f=c.read()
    if k%(N//15)==0:
        cv2.polylines(f,[(Q[k]*2).astype(np.int32)],True,(0,0,255),6); T.append(cv2.resize(f,(216,384)))
while len(T)%8: T.append(T[0]*0)
cv2.imwrite(f"{S}/sheets/tr{n}.jpg",cv2.vconcat([cv2.hconcat(T[i:i+8]) for i in range(0,len(T),8)]))
