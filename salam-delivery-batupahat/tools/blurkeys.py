"""Blur a region given by keyframed boxes (x0,y0,x1,y1@t), linearly interpolated.
usage: python3 -I blurkeys.py IN OUT START END "x0,y0,x1,y1@t;..." pad"""
import sys, subprocess, cv2, numpy as np
src,out,t0,t1,spec=sys.argv[1],sys.argv[2],float(sys.argv[3]),float(sys.argv[4]),sys.argv[5]
pad=int(sys.argv[6]) if len(sys.argv)>6 else 40
K=[]
for p in spec.split(";"):
    b,t=p.split("@"); K.append((float(t),[float(v) for v in b.split(",")]))
K.sort()
def box(t):
    if t<=K[0][0]: return K[0][1]
    for (ta,a),(tb,b) in zip(K,K[1:]):
        if ta<=t<=tb:
            f=(t-ta)/(tb-ta); return [a[i]+(b[i]-a[i])*f for i in range(4)]
    return K[-1][1]
cap=cv2.VideoCapture(src); fps=cap.get(5); W,H=int(cap.get(3)),int(cap.get(4))
cap.set(cv2.CAP_PROP_POS_MSEC,t0*1000); n=int(round((t1-t0)*fps))
enc=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-",
 "-ss",str(t0),"-t",str(t1-t0),"-i",src,"-map","0:v","-map","1:a?","-c:v","libx264","-preset","medium","-crf","17","-g","30",
 "-pix_fmt","yuv420p","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-c:a","aac","-b:a","192k",out],stdin=subprocess.PIPE)
for i in range(n):
    ok,fr=cap.read()
    if not ok: break
    t=t0+i/fps; b=box(t)
    if b[2]>b[0]:
        x0,y0=max(0,int(b[0]-pad)),max(0,int(b[1]-pad)); x1,y1=min(W,int(b[2]+pad)),min(H,int(b[3]+pad))
        roi=fr[y0:y1,x0:x1].copy()
        sm=cv2.resize(roi,(max(1,(x1-x0)//30),max(1,(y1-y0)//30)),interpolation=cv2.INTER_AREA)
        bl=cv2.GaussianBlur(cv2.resize(sm,(x1-x0,y1-y0)),(0,0),20)
        m=np.zeros((y1-y0,x1-x0),np.float32)
        # solid core = the keyed box itself; extend to frame edge when the box touches it
        cx0=0 if x0==0 else int(b[0])-x0-pad//4; cy0=0 if y0==0 else int(b[1])-y0-pad//4
        cx1=(x1-x0) if x1==W else int(b[2])-x0+pad//4; cy1=(y1-y0) if y1==H else int(b[3])-y0+pad//4
        cv2.rectangle(m,(max(0,cx0),max(0,cy0)),(cx1,cy1),1.0,-1)
        m=cv2.GaussianBlur(m,(0,0),pad/4+1)
        m=np.maximum(m, cv2.rectangle(np.zeros_like(m),(max(0,cx0),max(0,cy0)),(cx1,cy1),1.0,-1))[...,None]
        fr[y0:y1,x0:x1]=(bl*m+roi*(1-m)).astype(np.uint8)
    enc.stdin.write(fr.tobytes())
enc.stdin.close(); enc.wait(); print("done",out)
