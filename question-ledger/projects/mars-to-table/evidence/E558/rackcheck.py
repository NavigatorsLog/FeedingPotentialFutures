import json, numpy as np, place4 as P, fineq as Q, frame as F, extras as X
F.v("metal_of").setdefault("SV-E","Ti-2"); S=json.load(open("services_RevGR.json"))["sp"]; L={e[0]:F.Line(e) for e in S if e[1]=="pipe" and e[2] in ("SV-CW","SV-EM","SV-W","WM-SP","CD-SP","SV-E")}
bad=[]
for i,r in enumerate(P.RK):
    for k in ("fronts","arms","singles","extra"):
        for b in r.get(k, []):
            for id,h in b["holds"].items():
                a=L[id]; u,g,d=h[:3]; p=a.at(u); W=.4; Pt,n=Q.near(p-W,p+W); m=Q.own_d(Pt,a)>a.r+.006; ss=P.solids("x",id,p,a.dirn(u),a.r,np.array(d,float),g,t=.003,w=.02,fw=.016,plate=False,to="RK"); c=P.clear(ss,a,"RK",Pt[m],n[m],Q.kind(Pt[m],n[m]))
                if c<.005: bad.append((i+1,k,id,round(c,4),p.round(3).tolist(),round(float(g),3),d))
[print(b) for b in bad]
n=len(X.sol); X.rack_solids()
for s in X.sol[n:]:
    p=P.JD.surf(s,.008); Pt,nn=Q.near(p.min(0)-.03,p.max(0)+.03)
    K=Q.kind(Pt,nn); m=~((K=='deck') if s['role']=='post' else (K=='plate') if s['role']=='arm' else np.zeros(len(K),bool)); from scipy.spatial import cKDTree
    if m.any():
        d,j=cKDTree(Pt[m]).query(p); 
        if d.min()<.005: print('solid',s['name'],s['role'],round(float(d.min()),4),Q.NM[nn[m][j[d.argmin()]]],Pt[m][j[d.argmin()]].round(3))
