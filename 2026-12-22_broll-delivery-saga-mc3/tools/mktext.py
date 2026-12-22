import json,sys
from fontTools.ttLib import TTFont
from fontTools.pens.recordingPen import DecomposingRecordingPen
S=sys.argv[1]; f=TTFont(f"{S}/npm/node_modules/@fontsource/anton/files/anton-latin-400-normal.woff"); gs=f.getGlyphSet(); cm=f.getBestCmap(); U=f['head'].unitsPerEm
def glyph(ch):
    n=cm[ord(ch)]; pen=DecomposingRecordingPen(gs); gs[n].draw(pen); cs=[];cur=[]
    for op,a in pen.value:
        if op=='moveTo': cur=[a[0]]
        elif op=='lineTo': cur.append(a[0])
        elif op=='qCurveTo':
            pts=[cur[-1]]+list(a); off=pts[1:-1]; end=pts[-1]; s=pts[0]
            for i,o in enumerate(off):
                e=end if i==len(off)-1 else ((o[0]+off[i+1][0])/2,(o[1]+off[i+1][1])/2)
                for k in range(1,9): t=k/8; cur.append(((1-t)**2*s[0]+2*t*(1-t)*o[0]+t*t*e[0],(1-t)**2*s[1]+2*t*(1-t)*o[1]+t*t*e[1]))
                s=e
        elif op=='curveTo':
            s=cur[-1];b,c,e=a
            for k in range(1,11): t=k/10;u=1-t; cur.append(tuple(u**3*s[j]+3*u*u*t*b[j]+3*u*t*t*c[j]+t**3*e[j] for j in(0,1)))
        elif op in('closePath','endPath'):
            q=[[round(x/U,4),round(y/U,4)] for x,y in cur]
            if q[0]==q[-1]: q=q[:-1]
            cs.append(q)
    area=lambda p:sum(p[i][0]*p[(i+1)%len(p)][1]-p[(i+1)%len(p)][0]*p[i][1] for i in range(len(p)))/2
    if not cs: return dict(w=gs[n].width/U,s=[])
    sg=1 if area(max(cs,key=lambda c:abs(area(c))))>0 else -1
    outs=[c for c in cs if area(c)*sg>0]; hs=[c for c in cs if area(c)*sg<0]
    def inside(p,c):
        x,y=p;r=False
        for i in range(len(c)):
            (a,b),(d,e)=c[i],c[i-1]
            if (b>y)!=(e>y) and x<(d-a)*(y-b)/(e-b)+a: r=not r
        return r
    return dict(w=gs[n].width/U,s=[dict(p=o,h=[h for h in hs if inside(h[0],o)]) for o in outs])
chars=sorted(set("DELIVERY DAY PROTON SAGA MC3 1.5 EXECUTIVE READY STOCK KLIK LINK DI BIO FOLLOW"))
json.dump(dict(cap=f['OS/2'].sCapHeight/U,g={c:glyph(c) for c in chars}),open(f"{S}/glyphs.json",'w')); print(len(chars),f['OS/2'].sCapHeight/U)
