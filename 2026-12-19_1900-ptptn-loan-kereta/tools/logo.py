import sys, numpy as np
from PIL import Image
src=sys.argv[1]; out=sys.argv[2]
d=np.asarray(Image.open(f"{src}/logo_dark.png").convert("RGB")).astype(np.float32)/255
l=np.asarray(Image.open(f"{src}/logo_light.png").convert("RGB")).astype(np.float32)/255
print(d.shape,l.shape)
# alpha from dark version (black bg) ; bg not perfectly black -> threshold
a=d.max(axis=2); a=np.clip((a-0.06)/(0.94),0,1)
# alpha from light version (white bg)
a2=1-l.min(axis=2); a2=np.clip((a2-0.04)/0.96,0,1)
print("alignment diff", np.abs(a-a2).mean())
def save(rgb,alpha,name,box=None):
    img=np.dstack([rgb,alpha]); im=Image.fromarray((np.clip(img,0,1)*255).astype(np.uint8),"RGBA")
    if box: im=im.crop(box)
    im.save(f"{out}/{name}")
# light-bg version colours: unpremultiply light logo over white
al=np.maximum(a2,1e-3)[...,None]
rgb_l=1-(1-l)/al
# dark-bg version colours: unpremultiply over black
ad=np.maximum(a,1e-3)[...,None]
rgb_d=d/ad
H,W=a.shape
# find row ranges
rows=np.where(a.max(axis=1)>0.3)[0]
# segment rows into bands
bands=[];start=rows[0];prev=rows[0]
for r in rows[1:]:
    if r-prev>8: bands.append((start,prev)); start=r
    prev=r
bands.append((start,prev)); print("bands",bands)
for nm,rgb,al_ in [("ondark",rgb_d,a),("onlight",rgb_l,a2)]:
    save(rgb,al_,f"logo_full_{nm}.png")
    names=["mark","salam","automobile","tagline"]
    for (b0,b1),n in zip(bands,names):
        save(rgb,al_,f"logo_{n}_{nm}.png",(0,max(0,b0-12),W,min(H,b1+12)))

# ---- full-canvas masked layers, cropped to common bbox ----
cols=np.where(a.max(axis=0)>0.3)[0]
x0,x1=cols[0]-16,cols[-1]+16; y0,y1=bands[0][0]-16,bands[-1][1]+16
print("bbox",x0,y0,x1,y1, "size",x1-x0,y1-y0)
sat=d.max(axis=2)-d.min(axis=2)
from PIL import ImageFilter
gold=((sat/np.maximum(d.max(axis=2),1e-3))>0.25)&(d.max(axis=2)>0.3)
gold=np.asarray(Image.fromarray((gold*255).astype(np.uint8)).filter(ImageFilter.MaxFilter(3)).filter(ImageFilter.GaussianBlur(0.6))).astype(np.float32)/255
ngold=1-gold
import os; os.makedirs(f"{out}/layers",exist_ok=True)
for nm,rgb,al_ in [("ondark",rgb_d,a),("onlight",rgb_l,a2)]:
    for i,n in enumerate(["mark","salam","automobile","tagline"]):
        m=np.zeros_like(al_); b0,b1=bands[i]; m[b0-12:b1+12]=1
        if n=="mark":
            save(rgb,al_*m*gold,f"layers/mark_gold_{nm}.png",(x0,y0,x1,y1))
            save(rgb,al_*m*ngold,f"layers/mark_letter_{nm}.png",(x0,y0,x1,y1))
        elif n=="automobile":
            # split the gold rules from the word
            save(rgb,al_*m*gold,f"layers/automobile_rules_{nm}.png",(x0,y0,x1,y1))
            save(rgb,al_*m*ngold,f"layers/automobile_word_{nm}.png",(x0,y0,x1,y1))
        else:
            save(rgb,al_*m,f"layers/{n}_{nm}.png",(x0,y0,x1,y1))
    save(rgb,al_,f"layers/full_{nm}.png",(x0,y0,x1,y1))
