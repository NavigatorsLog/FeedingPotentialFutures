"""E-565: pairs of lamp and point that the page calls hidden and the second program calls seen (and the reverse). python3 pairs3.py SEE.json DUMP LAMPS POSE.json"""
import sys; A_=sys.argv[:]; sys.argv=["x"]; exec(open("fine.py").read().split('if __name__')[0]); M=json.load(open(A_[1])); L=lamps(A_[3]); PS=json.load(open(A_[4])); OUTP=[]
RAW={}
for y in ("1.0","1.62"):
    for z0,side in ((-1.0,1),(1.0,-1)): a,b=PO[f"robot 0.0 {y} {z0}"],PO[f"robot 1.1 {y} {z0}"]; RAW[(y,side)]=(a-np.array([0,0,z0]),abs(a-b).max((1,2))<1e-4)
for s in ("G1","G2","G3","G4"):
    SF,T,W=fixed(A_[2],s); x,h,z,sd=PS[s]; t,k=RAW[(f"{h}",sd)]; t=t+np.array([0,0,z]); t[~k]+=np.array([x,0,0]); S=small(np.concatenate([T,PO["rest lifts"],t])); pi=[i for i,p in enumerate(M["P"]) if p[0]==s]; X,Z,g=O[s]; q=np.array([[g*(M["P"][i][1]-X),.08,g*(M["P"][i][2]-Z)] for i in pi]); lj=[j for j,l in enumerate(L) if l[0]==s]; A=light(S,[L[j] for j in lj],q,0.); B=np.zeros_like(A); ix={i:k for k,i in enumerate(pi)}; jx={j:k for k,j in enumerate(lj)}
    for j,i,v in M["S"]:
        if i in ix and j in jx: B[jx[j],ix[i]]=v*I["lamp_lm"]/np.pi
    d=(A>0)!=(B>0); a2=[(round(float(A[a,b]),2),[round(v,3) for v in L[lj[a]][1:4]],q[b].round(3)[[0,2]].tolist()) for a,b in zip(*np.where((A>0)&(B==0)))]; a2.sort(reverse=True); print(s,'pairs',d.size,'second only',len(a2),'page only',int(((A==0)&(B>0)).sum())); OUTP+=[[s,PS[s],l,p] for _,l,p in a2[:12]]
json.dump(OUTP,open("probe_in.json","w"))
