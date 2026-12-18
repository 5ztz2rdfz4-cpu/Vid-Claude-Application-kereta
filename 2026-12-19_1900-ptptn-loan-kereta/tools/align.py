import sys,json; import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
exec(open(sys.argv[2]).read())
from aligner import align
out=align(sys.argv[1],WORDS)
for o,l in zip(out,LINE): o['line']=l
json.dump(out,open(sys.argv[3],'w'),ensure_ascii=False,indent=0)
cur=-1
for i,o in enumerate(out):
    if o['line']!=cur: cur=o['line']; print()
    print(f"{i}:{o['text']}[{o['start']:.2f}-{o['end']:.2f}]",end=' ')
print()
