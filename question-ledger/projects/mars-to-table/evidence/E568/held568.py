"""E-568: how far along each cable of a growth room from one thing that carries it to the next? Carrying counts only when something solid (tray, clip, rack, wall, cabinet, machine case) is within 12 mm of the cable's skin; its two ends count as held. python3 held568.py cables.json DUMPDIR OUT [G1 ...]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts
L=json.load(open(sys.argv[1])); D=sys.argv[2]; OUT=sys.argv[3]; G=sys.argv[4:] or ["G1","G2","G3","G4"]; NEAR=.012; MAXFREE=1.15
NOT=("CBL-Gn","CREW","suit","A-Gn","NS-Gn-02","NS-Gn-04","CW-Gn-17","CW-Gn-18","LED-Gn","AT-Gn","SV-W","SV-EM","SIGN","ESCL","CROP","lamp","TRY-Gn","VLV-Gn","CDS","STEP-Gn")
def walk(P,st=.02):
    o=[]
    for a,b in zip(P,P[1:]): a,b=np.array(a,float),np.array(b,float); n=max(1,int(np.ceil(np.linalg.norm(b-a)/st))); o+=[a+(b-a)*i/n for i in range(n)]
    return np.array(o+[np.array(P[-1],float)])
R={}
for g in G:
    M=json.load(open(f"{D}/{g}.json")); A=np.nan_to_num(np.load(f"{D}/{g}.npy")).astype(float); part=np.repeat([m["part"] or "?" for m in M["meshes"]],[m["n"] for m in M["meshes"]]); mv=np.repeat([bool(m["move"]) for m in M["meshes"]],[m["n"] for m in M["meshes"]]); k=~mv&~np.isin(part,NOT); A=A[k]; pa=part[k]; mn,mx=A.min(1),A.max(1); R[g]={}
    for t in L["tubes"]:
        if len(t)>4 and not t[4]&1<<(int(g[1])-1): continue
        W=walk(np.array(t[1])/1000.); r=t[2]/2000. if False else t[2]/1000.; s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(W,axis=0),axis=1))]; lo,hi=W.min(0)-.06,W.max(0)+.06
        q=np.flatnonzero(((mn<hi)&(mx>lo)).all(1)); held=np.zeros(len(W),bool); by=[""]*len(W)
        if len(q):
            P=[];N=[]
            for n in np.unique(pa[q]):
                u=A[q[pa[q]==n]]
                for c in np.array_split(u,max(1,len(u)//3000)):
                    x=pts(c,.01); x=x[((x>lo)&(x<hi)).all(1)]; P.append(x); N+=[n]*len(x)
            P=np.concatenate(P)
            if len(P):
                d,i=cKDTree(P).query(W,distance_upper_bound=r+NEAR+.002); held=np.isfinite(d); by=[N[j] if h else "" for j,h in zip(i,held)]
        at=[0.]+[x for x,h in zip(s,held) if h]+[s[-1]]; gap=[b-a for a,b in zip(at,at[1:])]; j=int(np.argmax(gap)); R[g][t[0]]=dict(free=round(float(gap[j]),2),length=round(float(s[-1]),2),between=[W[np.searchsorted(s,at[j])].round(2).tolist(),W[min(len(W)-1,np.searchsorted(s,at[j+1]))].round(2).tolist()],by=sorted(set(b for b in by if b)))
    bad={k:v for k,v in R[g].items() if v["free"]>MAXFREE}; print(g,len(R[g]),"cables,",len(bad),"with a free stretch over",MAXFREE,"m"); 
    for k,v in sorted(bad.items(),key=lambda x:-x[1]["free"]): print("  ",k,v["free"],"of",v["length"],v["between"])
json.dump(R,open(OUT,"w"),indent=0)
