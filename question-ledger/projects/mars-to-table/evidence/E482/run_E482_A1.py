"""E-482 amendment A1: exact answer to rule C1, two methods. AI safety gate not yet passed; human review required (DR-25)."""
import json,math
from collections import deque
import numpy as np
from scipy.optimize import milp,LinearConstraint,Bounds
F=json.load(open("results_E482_first_run.json")); NEED={g:{c:n for c,n in v.items() if c!="total"} for g,v in F["need"].items()}; R=list(NEED); FIX=("lettuce","pepper")
C=sorted({c for v in NEED.values() for c in v}); T={c:sum(v.get(c,0) for v in NEED.values()) for c in C}
def exact(cap,need=NEED):
    T={c:sum(v.get(c,0) for v in need.values()) for c in C}
    V=[(c,g) for g in R for c in need[g]]; n=len(V); cost=[]; A=[]; lo=[]; hi=[]
    # x = places given; moved = places above the original plan in that room; short = crop places not given
    N=2*n+len(C); obj=np.zeros(N); obj[2*n:]=1000; obj[n:2*n]=1
    for i,c in enumerate(C):
        r=np.zeros(N); r[2*n+i]=1
        for k,(cc,g) in enumerate(V): r[k]=cc==c
        A.append(r); lo.append(T[c]); hi.append(T[c])
    for g in R:
        r=np.zeros(N)
        for k,(c,gg) in enumerate(V): r[k]=gg==g
        A.append(r); lo.append(0); hi.append(cap[g])
    for k,(c,g) in enumerate(V):
        r=np.zeros(N); r[k]=1; r[n+k]=-1; A.append(r); lo.append(-np.inf); hi.append(need[g][c])
    ub=np.full(N,np.inf)
    for k,(c,g) in enumerate(V):
        if c in FIX: ub[k]=need[g][c]
    s=milp(obj,constraints=LinearConstraint(np.array(A),lo,hi),integrality=np.ones(N),bounds=Bounds(np.zeros(N),ub)); assert s.success
    x=np.rint(s.x).astype(int); use={g:{c:int(x[k]) for k,(c,gg) in enumerate(V) if gg==g} for g in R}
    return int(x[2*n:].sum()),use
def flow(cap,need=NEED):   # independent: augmenting paths, crop -> room
    T={c:sum(v.get(c,0) for v in need.values()) for c in C}; cp={}; adj={}
    def e(a,b,w): cp[a,b]=cp.get((a,b),0)+w; cp.setdefault((b,a),0); adj.setdefault(a,set()).add(b); adj.setdefault(b,set()).add(a)
    for c in C: e("s",c,T[c])
    for g in R:
        e(g,"t",cap[g])
        for c in need[g]: e(c,g,10**6)
    tot=0
    while 1:
        p={"s":None}; q=deque(["s"])
        while q and "t" not in p:
            a=q.popleft()
            for b in adj[a]:
                if b not in p and cp[a,b]>0: p[b]=a; q.append(b)
        if "t" not in p: return sum(T.values())-tot
        path=[]; b="t"
        while p[b] is not None: path.append((p[b],b)); b=p[b]
        w=min(cp[x] for x in path); tot+=w
        for a,b in path: cp[a,b]-=w; cp[b,a]+=w
base={"G1":252,"G2":248,"G3":252,"G4":252}
CAP={"as drawn, tunnels blocked":{g:256 for g in R},"tunnels moved, nothing else":base,"two rooms longer by one bay in one half":dict(base,G1=268,G2=264),"pepper on two levels":dict(base,G1=265),"sweet potato on three levels in G2":dict(base,G2=268),"shelf kept over each emergency hatch":{"G1":254,"G2":252,"G3":254,"G4":254},"four more bays at the far end of each room":{g:base[g]+8 for g in R}}
out={"options":{}}; agree=True
for k,cap in CAP.items():
    assert sum(cap.values())==F["options"][k]["places"],(k,sum(cap.values()),F["options"][k]["places"])
    a,use=exact(cap); b=flow(cap); agree&=a==b; o={q:w for q,w in F["options"][k].items() if q not in("moves","left_over","C1","pass")}
    o.update(left_over=a,left_over_second_method=b,C1=a==0); o["pass"]=all(o.get(r,True) for r in("C1","C2","C3","C4","C5","C6")); out["options"][k]=o
    if "far end" in k: out["plan"]={g:{"holds":cap[g],"uses":sum(use[g].values()),"crops":use[g],"change":{c:use[g][c]-NEED[g][c] for c in use[g] if use[g][c]!=NEED[g][c]}} for g in R}
out["options"]["trim the plan"]=F["options"]["trim the plan"]
need=sum(T.values()); p1={g:v for g,v in CAP["four more bays at the far end of each room"].items()}; p1["G4"]-=sum(p1.values())-need+1
p2={"G1":200,"G2":300,"G3":300,"G4":300}
out["planted"]={"one place short":[exact(p1)[0],flow(p1)],"places in the wrong rooms":[exact(p2)[0],flow(p2)]}; out["planted_caught"]=all(min(v)>0 for v in out["planted"].values())
out["methods_agree"]=agree and all(v[0]==v[1] for v in out["planted"].values())
ok=[(v["added_kg"],k) for k,v in out["options"].items() if v["pass"] and k not in("as drawn, tunnels blocked","tunnels moved, nothing else")]; out["winner"]=min(ok)[1] if ok else None; out["need_total"]=need; out["spare"]=sum(p["holds"]-p["uses"] for p in out["plan"].values())
json.dump(out,open("results_E482.json","w"),indent=1); print(json.dumps(out,indent=1))
