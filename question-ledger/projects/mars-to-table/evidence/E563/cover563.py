"""E-563 A3: the fewest places where a step is locked to the floor, so that both bodies still reach every thing that needs a step. All four feet must stand on the floor panel, not on a grating, a slot, a cover or a drain.
AI safety gate not yet passed; human review required (DR-25). Usage: python3 cover563.py results.json out.json G1 [..]"""
import sys,json; rf,out=sys.argv[1:3]; rooms=sys.argv[3:]; sys.argv=["x","inputs_E563.json","o"]; exec(open("reach563.py").read().split("def main")[0]); ARM=.05; R=json.load(open(rf)); G=.05; res=json.load(open(out)) if __import__("os").path.exists(out) else {}
def feet(st,dx,dz):
    L=st["run"]*(len(st["h"])-1)+st["top"]; w=st["width"]; return [(u*dx+x*dz,u*dz-x*dx) for u in (.03,L-.03) for x in (-w/2+.03,w/2-.03)]
for g in rooms:
    P,N=cloud(g); T=cKDTree(P); k=np.abs(P[:,1])<.03; FP=P[k][:,[0,2]]; FN=N[k]; fl=cKDTree(FP[FN=="SHL-Gn"]); ot=cKDTree(FP[FN!="SHL-Gn"]); need=[]
    for i,x in enumerate(R["rooms"][g]["things"]):
        for b in B:
            if x[b]["way"]!="floor": need.append((i,x["id"],x["at_"],b))
    cov={}; memo={}
    def stand(n,st,dx,dz,ax,az):
        key=(n,dx,dz,ax,az)
        if key in memo: return memo[key]
        x0,z0=ax*G,az*G; F=np.array([(x0+u,z0+v) for u,v in feet(st,dx,dz)]); ok=bool((fl.query(F)[0]<.03).all() and (ot.query(F)[0]>.045).all())
        if ok:
            S,a=solid(st,0); c0=st["run"]/2; u=S[:,2]+c0; Q=np.c_[x0+u*dx+S[:,0]*dz,S[:,1],z0+u*dz-S[:,0]*dx]; ok=not (T.query(Q[::3],distance_upper_bound=.2)[0]<CL).any() and not (T.query(Q,distance_upper_bound=.2)[0]<CL).any()
        memo[key]=ok; return ok
    wayon={}
    for j,(i,idn,t,b) in enumerate(need):
        bb=B[b]; r=bb["arm"]; t=np.array(t)
        for n,st in ST.items():
            nn=len(st["h"]); c=[st["run"]*(k+.5) for k in range(nn-1)]+[st["run"]*(nn-1)+st["top"]/2]
            for q,h in enumerate(st["h"]):
                rr=r*r-(h+bb["sho"]-t[1])**2
                if rr<=0: continue
                rr=rr**.5
                for dx,dz in DIRS:
                    ox,oz=c[q]*dx,c[q]*dz
                    C=[(ax,az) for ax in range(int(np.ceil((t[0]-rr-ox)/G)),int((t[0]+rr-ox)//G)+1) for az in range(int(np.ceil((t[2]-rr-oz)/G)),int((t[2]+rr-oz)//G)+1) if (ax*G+ox-t[0])**2+(az*G+oz-t[2])**2<=rr*rr]
                    if not C: continue
                    X=np.array([(ax*G+ox,az*G+oz) for ax,az in C]); okb=body(T,X,h,bb)
                    for (ax,az),x,o in zip(C,X,okb):
                        if not o or not stand(n,st,dx,dz,ax,az): continue
                        w=(b,n,dx,dz,ax,az)
                        if w not in wayon: wayon[w]=bool(body(T,np.array([[ax*G-.28*dx,az*G-.28*dz]]),0.,bb)[0])
                        if not wayon[w] or not arm(T,np.array([x[0],h+bb["sho"],x[1]]),t): continue
                        cov.setdefault((n,dx,dz,ax,az),{}).setdefault(j,q)
    left=set(range(len(need))); pick=[]
    never=[need[j][1:] for j in left if not any(j in v for v in cov.values())]
    while left:
        bestk=max(cov,key=lambda k:(len(left&set(cov[k])),k[0]=="two treads",-abs(k[3])),default=None)
        if bestk is None or not left&set(cov[bestk]): break
        got=left&set(cov[bestk]); n,dx,dz,ax,az=bestk; st=ST[n]; pick.append(dict(step=n,climb=[dx,dz],low_end=[round(ax*G,2),round(az*G,2)],feet=[[round(ax*G+u,3),round(az*G+v,3)] for u,v in feet(st,dx,dz)],serves=[dict(id=need[j][1],at_=list(map(float,need[j][2])),body=need[j][3],tread=cov[bestk][j]+1) for j in sorted(got)])); left-=got
    res[g]=dict(need=len(need),places=pick,never=never); print(g,len(need),"need a step; places",len(pick),"never:",never,flush=True)
    for p in pick: print("  ",p["step"],p["low_end"],p["climb"],len(p["serves"]),sorted({s["id"][:28] for s in p["serves"]}),flush=True)
json.dump(res,open(out,"w"),indent=1)
