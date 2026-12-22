import cv2,sys,numpy as np
# sheet.py out n t0 t1 count clip...
out=sys.argv[1];h=int(sys.argv[2]);rows=[]
for a in sys.argv[3:]:
    n,t0,t1,c=a.split(',');v=cv2.VideoCapture(f'sdr/{n}.mp4');r=[]
    for t in np.linspace(float(t0),float(t1),int(c)):
        v.set(1,int(t*60));ok,f=v.read()
        if not ok: f=np.zeros((2304,1296,3),np.uint8)
        f=cv2.resize(f,(h*9//16,h),interpolation=cv2.INTER_AREA);cv2.putText(f,f'{n} {t:.2f}',(6,22),0,.6,(0,255,255),2);r.append(f)
    rows.append(cv2.hconcat(r))
w=max(r.shape[1] for r in rows);rows=[cv2.copyMakeBorder(r,0,0,0,w-r.shape[1],0) for r in rows]
cv2.imwrite(out,cv2.vconcat(rows))
