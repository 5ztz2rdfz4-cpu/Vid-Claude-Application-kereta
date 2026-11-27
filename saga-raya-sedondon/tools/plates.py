import sys
from PIL import Image, ImageDraw, ImageFilter
D=sys.argv[1]; mode=sys.argv[2]
BOX={ "d1.png":[(360,1060,620,1145)],
      "d2.jpg":[(508,1030,698,1095)],
      "d3.jpg":[(540,1128,790,1208)],
      "d4.jpg":[(445,1472,868,1580),(1196,1128,1268,1224)],
      "d5.jpg":[(495,1355,798,1440)] }
tiles=[]
for f,boxes in BOX.items():
    im=Image.open(f"{D}/{f}").convert("RGB")
    if mode=="preview":
        for b in boxes:
            x0,y0,x1,y1=b; pad=60
            c=im.crop((max(0,x0-pad),max(0,y0-pad),min(im.width,x1+pad),min(im.height,y1+pad))).copy()
            d=ImageDraw.Draw(c); d.rectangle((x0-max(0,x0-pad),y0-max(0,y0-pad),x1-max(0,x0-pad),y1-max(0,y0-pad)),outline=(255,0,0),width=3)
            tiles.append(c)
    else:
        for (x0,y0,x1,y1) in boxes:
            reg=im.crop((x0,y0,x1,y1))
            w,h=reg.size
            # pixelate + heavy blur so characters are unrecoverable
            reg=reg.resize((max(1,w//18),max(1,h//18)),Image.BILINEAR).resize((w,h),Image.BILINEAR).filter(ImageFilter.GaussianBlur(10))
            mask=Image.new("L",(w,h),0); ImageDraw.Draw(mask).rounded_rectangle((0,0,w-1,h-1),radius=14,fill=255)
            mask=mask.filter(ImageFilter.GaussianBlur(3))
            im.paste(reg,(x0,y0),mask)
        im.save(f"{D}/blur_{f.split('.')[0]}.jpg",quality=92)
        tiles.append(im.resize((im.width//4,im.height//4)))
W=sum(t.width for t in tiles)+10*len(tiles); H=max(t.height for t in tiles)
sheet=Image.new("RGB",(W,H),(30,30,30)); x=0
for t in tiles: sheet.paste(t,(x,0)); x+=t.width+10
sheet.save(f"{D}/{mode}_sheet.jpg")
