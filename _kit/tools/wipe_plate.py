# wipe thin bright lettering (motorbike plate) inside a fixed feathered box; big shapes such as the sleeve stay
import sys,cv2,subprocess,numpy as np,os
f=sys.argv[1]; x0,y0,x1,y1=165,485,300,625; c=cv2.VideoCapture(f); W,H=int(c.get(3)),int(c.get(4)); fps=c.get(5); o=f[:-4]+"_w.mp4"
p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{H}","-r",str(fps),"-i","-","-c:v","libx264","-preset","fast","-crf","15","-g","15","-pix_fmt","yuv420p","-movflags","+faststart",o],stdin=subprocess.PIPE)
m=np.zeros((H,W),np.float32); m[y0:y1,x0:x1]=1; m=cv2.GaussianBlur(m,(0,0),8)[...,None]; n=0
while True:
    ok,a=c.read()
    if not ok: break
    r=a[y0-40:y1+40,x0-40:x1+40]; q=cv2.morphologyEx(r,cv2.MORPH_OPEN,np.ones((23,23),np.uint8)); q=np.minimum(cv2.GaussianBlur(q,(0,0),3),255); k=m[y0-40:y1+40,x0-40:x1+40]
    g=cv2.cvtColor(q,cv2.COLOR_BGR2GRAY).astype(np.float32); sl=cv2.GaussianBlur((g>120).astype(np.float32),(0,0),2)[...,None]; k=k*(1-sl); a[y0-40:y1+40,x0-40:x1+40]=(q*k+r*(1-k)).astype(np.uint8); p.stdin.write(a.tobytes()); n+=1
p.stdin.close(); p.wait(); os.replace(o,f); print(f,n,fps)
