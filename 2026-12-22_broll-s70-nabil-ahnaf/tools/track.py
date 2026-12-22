"""track.py klip t0 t1 tref nama [x0 y0 x1 y1 kawasan (0-1) pada frame rujukan] -> trk/nama.json: matriks (rujukan -> frame k), k dalam 60fps"""
import cv2,sys,json,numpy as np
cv2.setNumThreads(1)
n,t0,t1,tr,name=sys.argv[1],*map(float,sys.argv[2:5]),sys.argv[5]; R=[float(v) for v in sys.argv[6:10]] or [0,0,1,1]
EX=[float(v) for v in sys.argv[10:14]]
v=cv2.VideoCapture(f'sdr/{n}.mp4'); N=int(v.get(7)); a,b=max(0,int(t0*60)),min(N-1,int(t1*60)); r=min(max(int(tr*60),a),b); v.set(1,a); G=[]
for k in range(a,b+1):
    ok,f=v.read()
    if not ok: b=k-1; break
    G.append(cv2.resize(cv2.cvtColor(f,cv2.COLOR_BGR2GRAY),(648,1152),interpolation=cv2.INTER_AREA))
def step(A,B,M):
    h,w=A.shape; q=np.float32([[R[0]*w,R[1]*h],[R[2]*w,R[1]*h],[R[2]*w,R[3]*h],[R[0]*w,R[3]*h]]); q=cv2.transform(q[None],M)[0]
    m=np.zeros_like(A); cv2.fillConvexPoly(m,q.astype(np.int32),255)
    if EX: e=np.float32([[EX[0]*w,EX[1]*h],[EX[2]*w,EX[1]*h],[EX[2]*w,EX[3]*h],[EX[0]*w,EX[3]*h]]); cv2.fillConvexPoly(m,cv2.transform(e[None],M)[0].astype(np.int32),0)
    p=cv2.goodFeaturesToTrack(A,500,.005,6,mask=m)
    if p is None or len(p)<15: p=cv2.goodFeaturesToTrack(A,500,.003,6)
    z,s,_=cv2.calcOpticalFlowPyrLK(A,B,p,None,winSize=(23,23),maxLevel=4); y,s2,_=cv2.calcOpticalFlowPyrLK(B,A,z,None,winSize=(23,23),maxLevel=4)
    ok=(s[:,0]>0)&(s2[:,0]>0)&(np.abs(y-p).reshape(-1,2).max(1)<.7)
    if ok.sum()<8: return np.float64([[1,0,0],[0,1,0]]),0
    T,i=cv2.estimateAffinePartial2D(p[ok],z[ok],ransacReprojThreshold=1.2,maxIters=3000); return (T if T is not None else np.float64([[1,0,0],[0,1,0]])),int(i.sum()) if i is not None else 0
def mul(A,B): return (np.vstack([A,[0,0,1]])@np.vstack([B,[0,0,1]]))[:2]
Q={r:np.float64([[1,0,0],[0,1,0]])}; mi=999
for rng,d in ((range(r,b),1),(range(r,a,-1),-1)):
    for k in rng: T,i=step(G[k-a],G[k+d-a],Q[k]); mi=min(mi,i); Q[k+d]=mul(T,Q[k])
out={}
for k,M in Q.items(): M=M.copy(); M[:,2]*=2; out[k]=M.round(5).tolist()
json.dump(dict(clip=n,ref=r,a=a,b=b,M=out),open(f'trk/{name}.json','w')); print(name,a,b,'ref',r,'min inlier',mi,'hujung',np.round(Q[a][:,2],0),np.round(Q[b][:,2],0),'skala',round(float(np.hypot(*Q[a][:,0])),3),round(float(np.hypot(*Q[b][:,0])),3))
