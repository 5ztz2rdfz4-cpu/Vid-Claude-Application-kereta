import json, sys, html
words=[w for w in json.load(open(sys.argv[1])) if w["start"]<42.2]
GOLD={"suami","raya","pertama","pasangan","kampung","persoalan","naik","isteri","keluarga","selesa","kereta","sesuai","salam","automobile","guide","satu","keperluan","form","bawah","link","bio","risau"}
RED={"nafsu","gaduh"}; BLUE=set()
def key(t): return t.lower().strip(".,?!")
# hand-picked phrase groups (word counts), so lines break on natural phrases
SIZES=[3,4,5,3,3,3,1,3,4,2,3,5,5,2,3,5,3,4,2,4,4,2,4,2,2,3,3,4,3,4,3,5]
assert sum(SIZES)==len(words), (sum(SIZES),len(words))
groups=[];i=0
for n in SIZES: groups.append(words[i:i+n]); i+=n
out=[];js=[]
for gi,g in enumerate(groups):
    st=max(0.08,g[0]["start"]-0.08)
    nx=groups[gi+1][0]["start"]-0.08 if gi+1<len(groups) else 42.2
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
