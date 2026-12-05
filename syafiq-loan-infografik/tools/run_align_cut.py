import json,sys; sys.path.insert(0,'.')
exec(open('words_cut.py').read())
from aligner import align
out=align('voice_cut.wav', WORDS)
for o,l in zip(out,LINE): o['line']=l
json.dump(out,open('words.json','w'),ensure_ascii=False,indent=0)
cur=-1
for i,o in enumerate(out):
    if o['line']!=cur: cur=o['line']; print()
    print(f"{i}:{o['text']}[{o['start']:.2f}-{o['end']:.2f}]",end=' ')
