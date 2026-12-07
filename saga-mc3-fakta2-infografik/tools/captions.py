import json, sys, html
END=36.55
words=json.load(open(sys.argv[1]))
GOLD={"saga","mc3","1.5","i-gt","118","hp","ama","proton","3","cvt","premium","5","tahun","150,000","km","10,000","pertama","komen","nombor","lagi","sendiri"}
RED={"tak","tahu","bukan","1,000"}
BLUE={"4at","standard","executive"}
def key(t): return t.lower().strip(".,?!")
SIZES=[4,3,4, 4,5,3,3, 3,3,2,3, 3,3,3, 3,3,2,3,3, 3,3,2, 3,4,2,3,2, 3,3,4]
assert sum(SIZES)==len(words), (sum(SIZES),len(words))
groups=[];i=0
for n in SIZES: groups.append(words[i:i+n]); i+=n
out=[];js=[]
for gi,g in enumerate(groups):
    st=max(0.0,g[0]["start"]-0.08)
    nx=groups[gi+1][0]["start"]-0.08 if gi+1<len(groups) else END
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
