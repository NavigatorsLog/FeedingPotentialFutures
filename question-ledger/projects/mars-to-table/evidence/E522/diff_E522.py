import json, os
T="/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485/tables/"
def flat(o,p=""):
    if isinstance(o,dict):
        for k,v in o.items(): yield from flat(v,p+"/"+str(k))
    elif isinstance(o,list):
        for i,v in enumerate(o): yield from flat(v,p+"/"+str(i))
    else: yield p,o
def diff(A,B):
    r=[]
    for f in sorted(os.listdir(B)):
        a,b=dict(flat(json.load(open(A+"/"+f)))),dict(flat(json.load(open(B+"/"+f))))
        for k in sorted(set(a)|set(b)):
            x,y=a.get(k),b.get(k); n=isinstance(x,(int,float)) and isinstance(y,(int,float)) and not isinstance(x,bool)
            if (abs(x-y)>1e-9*max(1,abs(x)) if n else x!=y): r.append((f[:-5]+k,x,y))
    return r
n=diff(T,"t100"); d=diff("t100","t110"); print("null",len(n),n[:3]); print("moved",len(d))
o=[x for x in d if any(g in x[0] for g in("G1","G2","G3")) and "G4" not in x[0]]; print("other rooms",len(o),o[:6])
fam={"oxygen":"o2","water":"transp","plant food":"E186","CO2":"E188","harvest":"fresh_kg","exchange air":"E166"}
out={k:[x for x in d if v in x[0]][:400] for k,v in fam.items()}
for k,v in out.items(): print(k,len(v),[(a,round(x,3) if isinstance(x,float) else x,round(y,3) if isinstance(y,float) else y) for a,x,y in v[:3]])
json.dump(dict(null=len(n),moved=len(d),other_rooms=o,by_kind={k:len(v) for k,v in out.items()},examples={k:v[:12] for k,v in out.items()}),open("link_E522.json","w"),indent=1)
