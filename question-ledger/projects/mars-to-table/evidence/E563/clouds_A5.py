"""E-563: each room of the walkthrough model of Rev GT as points 2 cm apart, with the name of the part at each point. AI safety gate not yet passed; human review required (DR-25)."""
import sys; sys.path[:0]=["/home/claude/e562w","/home/claude/e544w"]; import os; os.chdir("/home/claude/e562w")
import firm562 as F, numpy as np, json
from lib544 import vox
dl,out=sys.argv[1:3]
for g in sys.argv[3:]:
    P=[];N=[];n=[]
    for m,t in F.meshes(g,dl):
        p=(m["part"] or "?")+"|"+str(m["mat"])
        if p.split("|")[0]=="CREW" or p.split("|")[0]=="STEP-Gn" or not len(t): continue
        if p not in n: n.append(p)
        t=t[t.reshape(len(t),-1)[:,1::3].max(1)>-.12]
        if not len(t): continue
        q=vox(t,.02,.02); P.append(q.astype(np.float32)); N.append(np.full(len(q),n.index(p),np.int16))
    P=np.concatenate(P);N=np.concatenate(N); np.savez_compressed(f"{out}/cloud_{g}.npz",P=P,N=N); json.dump(n,open(f"{out}/cloud_{g}.json","w")); print(g,len(P),len(n),flush=True)
