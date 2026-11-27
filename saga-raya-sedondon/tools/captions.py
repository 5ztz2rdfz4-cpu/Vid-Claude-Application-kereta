import json, sys, html
words=[w for w in json.load(open(sys.argv[1])) if w["start"]<54.0]
GOLD={"raya","sedondon","family","kereta","saga","mc3","songket","malaysia","1.5","carplay","android","auto","adas","level","1","selesa","selamat","form","bawah","kampung","sampin","grill","motif","ngam","gila","team"}
RED={"merah"}; BLUE={"biru"}
def key(t): return t.lower().strip(".,?!")
groups=[];cur=[]
for i,w in enumerate(words):
    cur.append(w)
    nxt=words[i+1] if i+1<len(words) else None
    end_punct=w["text"][-1] in ".?,"
    gap=(nxt["start"]-w["end"]) if nxt else 9
    nchar=sum(len(x["text"])+1 for x in cur)
    glue = w["text"] in ("Apple","Saga","ADAS","Level","Android","Sampin","anak","team","enjin","baru","kat","dari","daripada","dengan","nak","untuk","kali")
    short_tail = nxt and len(nxt["text"].rstrip(".,?"))<=3 and nxt["text"][-1] in ".,?" and gap<0.35
    if not nxt or (end_punct and not (nchar<9 and gap<0.3)) or ((len(cur)>=4 or nchar>21 or gap>0.45) and not glue and not short_tail):
        groups.append(cur);cur=[]
out=[];js=[]
for gi,g in enumerate(groups):
    st=max(0.08,g[0]["start"]-0.08)
    nx=groups[gi+1][0]["start"]-0.08 if gi+1<len(groups) else 54.0
    en=min(nx, g[-1]["end"]+0.9)
    spans=[]
    for wi,w in enumerate(g):
        k=key(w["text"]); cls="cw"
        if k in GOLD: cls+=" kg"
        if k in RED: cls+=" kr"
        if k in BLUE: cls+=" kb"
        spans.append(f'<span class="{cls}" id="cp-g{gi}w{wi}">{html.escape(w["text"].rstrip(","))}</span>')
    out.append(f'    <div class="cp-group" id="cp-g{gi}">{"".join(spans)}</div>')
    js.append({"g":gi,"s":round(st,3),"e":round(en,3),"w":[round(w["start"],3) for w in g]})
tpl=open(sys.argv[2]).read().replace("%%GROUPS%%","\n".join(out)).replace("%%DATA%%",json.dumps(js))
open(sys.argv[3],"w").write(tpl); print(len(groups),"groups")
for g in groups: print(" ".join(w["text"] for w in g))
