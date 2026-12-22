"""seg.py klip f0 f1 langkah nthread -> msk/klip/00000.png (saiz 648x1152)"""
import onnxruntime as o,cv2,numpy as np,sys,os,time
n,f0,f1,st,nt=sys.argv[1],*map(int,sys.argv[2:6]); os.makedirs(f'msk/{n}',exist_ok=True)
so=o.SessionOptions(); so.intra_op_num_threads=nt; so.enable_cpu_mem_arena=False; so.enable_mem_pattern=False; s=o.InferenceSession('../models/birefnet-lite.onnx',so,providers=['CPUExecutionProvider'])
v=cv2.VideoCapture(f'sdr/{n}.mp4'); v.set(1,f0); mu,sd=np.float32([.485,.456,.406]),np.float32([.229,.224,.225]); t=time.time(); c=0
for k in range(f0,f1):
    ok,f=v.read()
    if not ok: break
    if (k-f0)%st or os.path.exists(f'msk/{n}/{k:05d}.png'): continue
    x=cv2.resize(f,(1024,1024),interpolation=cv2.INTER_AREA)[...,::-1].astype(np.float32)/255; x=((x-mu)/sd).transpose(2,0,1)[None]
    y=s.run(None,{'input_image':x})[0][0,0]; y=1/(1+np.exp(-y)) if y.min()<-.01 or y.max()>1.01 else y
    cv2.imwrite(f'msk/{n}/{k:05d}.png',cv2.resize((y*255).clip(0,255).astype(np.uint8),(648,1152),interpolation=cv2.INTER_AREA)); c+=1
print(n,c,'bingkai',round(time.time()-t,1),'s')
