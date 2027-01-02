"""E-569: the new things above the floor: reached from the floor, on the knees, or from the step? With the rule of joinrule.py; the relief valves' levers by the pole of E-563. python3 reach_up.py CLOUDS DUMP OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,os,numpy as np; sys.path.insert(0,"/home/claude/e563w")
cd,dl,out=sys.argv[1:4]; os.environ.update(CLOUDS=cd,DUMP=dl,JOINRULE="1"); D=json.load(open("/home/claude/e502_walk/src/below.json")); out=os.path.abspath(out)
os.chdir("/home/claude/e563w"); sys.argv=["x","/home/claude/e568w/inputs_E568.json","o"]; exec(open("reach563_A10.py").read().split("def main")[0]); exec(open("/home/claude/e568w/joinrule.py").read()); from pole563_A8 import pole
exec(open("/home/claude/e568w/reach564j.py").read().split("def kneel")[1].split("for g in rooms")[0].join(["def kneel",""])); R={}
for g in("G1","G2","G3","G4"):
    P,N=cloud(g); JOIN(g); R[g]={}
    L={k:v for k,v in D[g]["hands"].items() if v[1]>-.06}; L["PLANTED handle behind the end rack"]=[2.95,1.1,8.30]
    for k,t in L.items():
        t=np.array(t,float); T=cKDTree(P[np.linalg.norm(P-t,axis=1)>.07]); flr=k.startswith("HS")
        if k.startswith("HV"): q=pole(T,body,B,CL,t,I); R[g][k]=dict(at=t.tolist(),**{b:(dict(q[b] if isinstance(q[b],dict) else {},way="pole") if q[b] else None) for b in B}); continue
        r=best(T,t); 
        if t[1]<1.: w=kneel(T,t); r={b:r[b] or w.get(b) for b in B}
        if flr: r={b:(r[b] if r[b] and r[b]["h"]==0 else None) for b in B}   # a handle pulled in an alarm: from the floor only
        R[g][k]=dict(at=t.tolist(),**r)
    print(g,len(R[g]),"not reached:",[(k,[b for b in B if not v[b]]) for k,v in R[g].items() if not all(v[b] for b in B)],{k:(v["short woman"] or {}).get("way") for k,v in R[g].items()},flush=True)
json.dump(R,open(out,"w"),indent=1)
