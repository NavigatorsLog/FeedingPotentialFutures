"""E-569: write the layout into the page's source: below.json and the cut service lines. AI safety gate not yet passed; human review required (DR-25)."""
import json
W='/home/claude/e569w/'; P='/home/claude/e502_walk/src/'; D=json.load(open(W+'below.json')); S=json.load(open(W+'src_before/services.json')); c=D.pop('cut')
for g,l in c.items():
    for name,(a,b) in l.items():
        i=next(i for i,e in enumerate(S[g]) if e[0]==name); e=S[g][i]; mm=lambda q:[[round(v*1000,1) for v in p] for p in q]; S[g][i:i+1]=[e[:5]+[mm(a)],[e[0]+'b']+e[1:5]+[mm(b)]]
json.dump(S,open(P+'services.json','w'),separators=(',',':')); r=lambda o:round(o,3) if isinstance(o,float) else [r(x) for x in o] if isinstance(o,(list,tuple)) else {k:r(v) for k,v in o.items()} if isinstance(o,dict) else o
O={"_about":"E-569: what was missing of the safety things of a growth room, placed by layout569.py. Metres, frame of the room. AI safety gate not yet passed; human review required (DR-25)."}|{g:{k:r(D[g][k]) for k in('tubes','boxes','cyls','holds','hands')} for g in D}
json.dump(O,open(P+'below.json','w'),separators=(',',':')); import os; print(os.path.getsize(P+'below.json'),{g:len(O[g]['holds']) for g in D},c.keys())
