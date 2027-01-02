"""E-567 A4: do the places to stand of E-563 and E-564 in the growth rooms join the aisle? Free floor 0.40 m wide, body from 0.06 to 1.60 m, on the model of today. python3 joined567.py DUMP OUT   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,glob,numpy as np
from scipy.ndimage import label,distance_transform_edt as edt
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts as P5
DL,OUT=sys.argv[1:3]; WO=sys.argv[3].split("+") if len(sys.argv)>3 else []; S={}; 
def put(g,k,x): S.setdefault(g,[]).append((k,x))
for f in("reach_12","reach_34"):
    for g,v in json.load(open(f"/home/claude/e564w/{f}.json")).items():
        if g[0]!="_":
            for k,r in v.items():
                for b,q in r.items():
                    if isinstance(q,dict) and q.get("at"): put(g,("E-564",k,b),q["at"])
J=json.load(open("/home/claude/e565w/reach_E563_on_GW.json"))
def go(o,path):
    if isinstance(o,dict):
        if isinstance(o.get("at"),list) and len(o["at"])==2 and ("way" in o or "h" in o): put(next(p for p in path if p in("G1","G2","G3","G4")),("E-563",)+tuple(path),o["at"]); return
        for k,v in o.items(): go(v,path+[k])
    elif isinstance(o,list):
        for i,v in enumerate(o): go(v,path+[str(i)])
try: go(J,[])
except StopIteration: print("no room in the path")
R={}
for g in sorted(S):
    M=json.load(open(f"{DL}/{g}.json")); A=np.nan_to_num(np.load(f"{DL}/{g}.npy")).astype(float); part=np.repeat([m["part"] or "?" for m in M["meshes"]],[m["n"] for m in M["meshes"]]); mv=np.repeat([bool(m["move"]) for m in M["meshes"]],[m["n"] for m in M["meshes"]]); A=A[~mv&~np.isin(part,["CREW","suit"]+WO)]; A=A[(A[:,:,1].max(1)>.06)&(A[:,:,1].min(1)<1.6)]
    q=np.unique(np.concatenate([np.rint(P5(c,.02)[:,:]*50).astype(np.int16) for c in np.array_split(A,max(1,len(A)//3000))]),axis=0)/50.; q=q[(q[:,1]>.06)&(q[:,1]<1.6)]; c=.04; lo=np.array([-3.9,-9.2]); n=np.array([196,460]); i=np.rint((q[:,[0,2]]-lo)/c).astype(int); i=i[((i>=0)&(i<n)).all(1)]; o=np.zeros(n,bool); o[i[:,0],i[:,1]]=True; L,_=label(edt(~o)*c>=.20,np.ones((3,3))); s=np.rint((np.array([0,0.])-lo)/c).astype(int)
    l0=L[s[0],s[1]]; ok=edt(~(L==l0))*c<=.10; bad=[]
    for k,x in S[g]:
        j=np.rint((np.array(x)-lo)/c).astype(int)
        if not ok[j[0],j[1]]: bad.append([list(k),x])
    R[g]=dict(places=len(S[g]),not_joined=bad,aisle_free=bool(l0)); print(g,len(S[g]),"places to stand; not joined to the aisle:",len(bad),"" if l0 else "AISLE NOT FREE",sorted({(b[0][0],round(b[1][0],1),round(b[1][1],1)) for b in bad}),flush=True)
json.dump(dict(_about="E-567 A4. AI safety gate not yet passed; human review required (DR-25).",rooms=R),open(OUT,"w"),indent=0)
