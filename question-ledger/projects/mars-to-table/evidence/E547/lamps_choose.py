"""E-547 D2 with the lamps where they can really hang: the fewest heads found that keep the rule in every space. python3 lamps_choose.py"""
import json, numpy as np
I=json.load(open('inputs_E547.json'))['light']; V=lambda k:I[k]['v']; L=json.load(open('cand.json')); m=json.load(open('see.json')); P=m['P']; lm=V('lamp_lm')
out={}; keep=[]
for s in ['S1','S2','S3','G1','G2','G3','G4','C1','CEL']:
    pi=[i for i,p in enumerate(P) if p[0]==s]; ix={i:k for k,i in enumerate(pi)}; lj=[j for j,l in enumerate(L) if l[0]==s and not (l[4]=='LK-C1-01' and abs(l[1]-4.35)<.05)]; jx={j:k for k,j in enumerate(lj)}; A=np.zeros((len(lj),len(pi)))
    for j,i,g in m['S']:
        if i in ix and j in jx: A[jx[j],ix[i]]=g*lm/np.pi
    def ok(c):
        if not c: return False
        E=A[c].sum(0); dead=min((E-A[k]).min() for k in c); return E.mean()>=V('average_lux') and E.min()>=V('least_lux') and E.max()/max(E.min(),1e-9)<=V('ratio') and dead>=V('one_lamp_out_lux')
    c=[]; full=list(range(len(lj)))
    allE=A.sum(0); blind=[pi[k] for k in np.where(allE<V('least_lux'))[0]]
    while not ok(c) and len(c)<min(60,len(lj)):
        E=A[c].sum(0) if c else np.zeros(len(pi)); far=lambda k: all(abs(L[lj[k]][1]-L[lj[x]][1])+abs(L[lj[k]][3]-L[lj[x]][3])>=.28 for x in c); K=[k for k in full if k not in c and far(k)]
        if not K: break
        best=max(K, key=lambda k: (np.minimum(E+A[k],2.4)-np.minimum(E,2.4)).sum()+.02*A[k].sum()); c.append(best)
    ch=True
    while ch and ok(c):
        ch=False
        for k in sorted(c,key=lambda k:A[k].sum()):
            q=[x for x in c if x!=k]
            if ok(q): c=q; ch=True; break
    E=A[c].sum(0); out[s]=dict(lamps=len(c),ok=bool(ok(c)),average=round(float(E.mean()),1),least=round(float(E.min()),2),most=round(float(E.max()),1),one_dead=round(float(min((E-A[k]).min() for k in c)),2) if c else 0,points=len(pi),dark_points=[P[i] for i in blind][:6],n_blind=len(blind)); keep+=[L[lj[k]] for k in c]; print(s,out[s])
json.dump(dict(spaces=out,lamps=keep,total=len(keep)),open('lamps.json','w'),indent=1); print(len(keep))
