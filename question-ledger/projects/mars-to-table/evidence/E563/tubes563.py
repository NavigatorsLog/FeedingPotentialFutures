"""E-563: every new or moved cable, head, rail, motor, step and valve of the build against everything else of the room, by exact distance. Cables: 10 mm (rule of E-561), solids: nothing may cut another. Usage: python3 tubes563.py DUMP OUT.json
AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,numpy as np; src=open("/home/claude/e563w/judge563.py").read(); exec(src[src.index("def dist("):src.index("def near(")])
dl,out=sys.argv[1:3]; C=json.load(open("/home/claude/e502_walk/src/cables.json")); MOVED=("smoke detector at the ceiling","smoke detector over the lamp drivers","fan A and heater","fan B","air valves, lower pair","air valves, upper pair","robot, down to its plug","robot, from the plug to the end of the right rail","lamps right wall far top","lamps left wall far top","lamps right wall far top, from the plug","lamps left wall far top, from the plug","mist valve"); NEW=("LED-DRV-Gn","RAIL-Gn","AT-Gn","STEP-Gn","XV-WM-Gn"); res={}
def tris(g):
    J=json.load(open(f"{dl}/{g}.json")); A=np.load(f"{dl}/{g}.npy",mmap_mode="r"); i=0; T=[];N=[]
    for m in J["meshes"]:
        t=np.asarray(A[i:i+m["n"]],np.float32); i+=m["n"]; p=m["part"] or "?"
        if p!="CREW": T.append(t); N+=[p]*len(t)
    return np.concatenate(T),np.array(N)
for gi,g in enumerate(("G1","G2","G3","G4")):
    T,N=tris(g); lo,hi=T.min(1),T.max(1); bad=[]; low={}
    for t in C["tubes"]:
        if t[0] not in MOVED or (len(t)>4 and not t[4]&1<<gi): continue
        P=np.array(t[1])/1000; r=t[2]/1000; q=[]
        for a,b in zip(P,P[1:]): n=max(2,int(np.linalg.norm(b-a)/.02)+1); q.append(a+(b-a)*np.linspace(0,1,n)[:,None])
        q=np.concatenate(q); L=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; keep=(L>.10)&(L<L[-1]-.07); k=((lo<q.max(0)+.05)&(hi>q.min(0)-.05)).all(1); TT,NN=T[k],N[k]
        own=NN=="CBL-Gn"; own&=False; d=np.full(len(q),9.)
        o=NN!="CBL-Gn"; d=dist(q[keep],TT[o])-r if o.any() else d[keep]; i=d.argmin(); near_=sorted({str(n) for n,a,b in zip(NN[o],TT[o].min(1),TT[o].max(1)) if (a<q[keep][i]+r+d[i]+.004).all() and (b>q[keep][i]-r-d[i]-.004).all()}); low[t[0]]=(round(1000*float(d.min()),1),near_[:4],q[keep][i].round(2).tolist())
        for u in C["tubes"]:     # against the other cables, axis to axis
            if u is t or (len(u)>4 and not u[4]&1<<gi) or {u[0],t[0]}<= {"robot, down to its plug","robot, from the plug to the end of the right rail"} or u[0].split(" far")[0]==t[0].split(" far")[0] and "wall far" in u[0] and "wall far" in t[0]: continue
            Q=np.array(u[1])/1000; z=[]; 
            for a,b in zip(Q,Q[1:]): n=max(2,int(np.linalg.norm(b-a)/.02)+1); z.append(a+(b-a)*np.linspace(0,1,n)[:,None])
            z=np.concatenate(z); dd=np.sqrt(((q[keep][:,None]-z[None])**2).sum(-1)); m=dd.min()-r-u[2]/1000
            if m<.008: bad.append([t[0],"cable "+u[0],round(1000*float(m),1),q[keep][dd.min(1).argmin()].round(2).tolist()])
        if low[t[0]][0]<9: bad.append([t[0],low[t[0]][1],low[t[0]][0],low[t[0]][2]])
    for p in NEW+("TEL-motor",):
        if p=="TEL-motor": mine=(N=="TEL-Gn")&(hi[:,1]<.31)&(lo[:,1]>.015)&(np.abs(np.abs(T.mean(1)[:,2])-1.18)<.07); rest=(N!="TEL-Gn")
        else: mine=N==p; rest=~mine
        if not mine.any(): bad.append([p,"is not there",0,[]]); continue
        t=T[mine]; k=((lo<t.reshape(-1,3).max(0)+.03)&(hi>t.reshape(-1,3).min(0)-.03)).all(1)&rest; TT,NN=T[k],N[k]
        from collections import defaultdict
        # cut: edges of one through the triangles of the other, both ways
        def cuts(A,B):
            o=set(); n=0
            for i in range(0,len(A),1):
                a=A[i]; m=((B.min(1)<a.max(0)-.0005)&(B.max(1)>a.min(0)+.0005)).all(1)
                if not m.any(): continue
                b=B[m]; idx=np.where(m)[0]
                for e in range(3):
                    s,d=a[e],a[(e+1)%3]-a[e]; E1,E2=b[:,1]-b[:,0],b[:,2]-b[:,0]; h=np.cross(d,E2); det=(E1*h).sum(1); ok=np.abs(det)>1e-12; f=np.where(ok,1/np.where(ok,det,1),0); S=s-b[:,0]; u=f*(S*h).sum(1); q=np.cross(S,E1); v=f*(q@d); w=f*(E2*q).sum(1); z=ok&(u>0)&(v>0)&(u+v<1)&(w>.02)&(w<.98)
                    o|=set(idx[z])
            return o
        t64,B64=t.astype(float),TT.astype(float); c=cuts(t64,B64); names=defaultdict(int)
        for j in c: names[NN[j]]+=1
        for i,a in enumerate(B64):
            m=((t64.min(1)<a.max(0)-.0005)&(t64.max(1)>a.min(0)+.0005)).all(1)
            if m.any() and cuts(a[None],t64[m]): names[NN[i]]+=1
        for n,k in names.items(): bad.append([p,"cuts "+str(n),k,[]])
    res[g]=dict(least_mm=low,bad=bad); print(g,"lowest",sorted((v[0],k) for k,v in low.items())[:4]); [print("   ",b) for b in bad]
json.dump(res,open(out,"w"),indent=1,default=str)
