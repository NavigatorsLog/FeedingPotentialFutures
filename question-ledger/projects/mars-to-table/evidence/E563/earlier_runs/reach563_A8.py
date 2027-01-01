"""E-563: from where does a hand reach each high thing of a growth room? Floor only (the control), then a step of two treads, then a step of four. The body of the person, the step, the way on to it and the arm must all be free in the 3D model; the lowest tread that works wins.
AI safety gate not yet passed; human review required (DR-25). Usage: python3 reach563.py inputs.json out.json G1 [G2 ...]"""
import sys,json,numpy as np
from scipy.spatial import cKDTree
import os; CD=os.environ.get("CLOUDS","clouds"); I=json.load(open(sys.argv[1])); V=lambda k:I[k]["v"]; IN=.0254
B={k:dict(stat=b[0]*IN,sho=b[1]*IN,arm=(b[2]-b[1])*IN,r=r) for (k,b),r in zip(V("bodies_in").items(),V("body_radius_m"))}
ST=V("steps"); CL=V("clear_m"); ARM=V("arm_radius_m"); HAND=V("hand_space_m"); DIRS=((0,1),(0,-1),(1,0),(-1,0))
def cloud(g):
    z=np.load(f"{CD}/cloud_{g}.npz"); n=json.load(open(f"{CD}/cloud_{g}.json")); P=z["P"].astype(float); N=z["N"]; nm=np.array([s.split("|")[0] for s in n])
    k=(nm[N]!="TSD-Gn")&(P[:,1]>-.05)&(nm[N]!="STEP-Gn"); P,N=P[k],N[k]; u=np.unique(np.floor(P/.03).astype(np.int32),axis=0,return_index=True)[1]; return P[u],nm[N[u]]
def inside(X,h,b):
    """the person stands inside the room, not behind its rounded end"""
    X=np.asarray(X,float); z=np.abs(X[:,1]); q=np.clip((z-6.8335)/1.825,0,.999); R=3.699*np.sqrt(1-q*q); return (z<8.42)&np.all([np.hypot(X[:,0],y-1.275)+.101<R for y in (h+.2,h+b["stat"]-.05)],axis=0)
def body(T,X,h,b):
    """is a standing body free? X: (n,2) places x and z, h: height of the feet. Feet and head are slimmer than the trunk"""
    ys=np.r_[h+.16,np.arange(h+.10+b["r"]+CL,h+b["stat"]-.10,.12),h+b["stat"]-.10]; R=np.where((ys>h+b["stat"]-.30)|(ys<h+.20),.12,b["r"]); ok=inside(X,h,b)
    for y,r in zip(ys,R):
        i=np.where(ok)[0]
        if not len(i): break
        ok[i]=T.query(np.c_[X[i,0],np.full(len(i),y),X[i,1]],distance_upper_bound=.5)[0]>r+CL
    return ok
def arm(T,s,t):
    v=t-s; L=np.linalg.norm(v)
    if L<.35: return True
    q=s+np.outer(np.arange(.22,L-HAND,.04)/L,v); return len(q)==0 or bool((T.query(q,distance_upper_bound=.3)[0]>ARM).all())
def solid(st,i):
    """the step as points, standing on tread i at the origin, climbing along +u; also where a person stands before climbing"""
    H=st["h"]; n=len(H); run,top,w,wf=st["run"],st["top"],st["width"],st.get("foot_width",st["width"]); c=[run*(k+.5) for k in range(n-1)]+[run*(n-1)+top/2]; o=[]
    for k,h in enumerate(H):
        hw=(run if k<n-1 else top)/2
        for y in np.r_[np.arange(.06,h,.06),h]:
            b=wf if y<.10 else w
            for u in np.linspace(c[k]-hw,c[k]+hw,4):
                for x in np.linspace(-b/2,b/2,5): o.append((x,y,u-c[i]))
    return np.array(o),-c[i]-.28
def best(T,t):
    R={}; t=np.array(t,float)
    for k,b in B.items():
        r=b["arm"]; cand=[("floor",0.,None,0)]+[(n,h,st,i) for n,st in ST.items() for i,h in enumerate(st["h"])]; R[k]=None
        for n,h,st,i in cand:
            X=np.array([(x,z) for x in np.arange(t[0]-r,t[0]+r+.01,.05) for z in np.arange(t[2]-r,t[2]+r+.01,.05)]); X=X[np.sqrt((X[:,0]-t[0])**2+(X[:,1]-t[2])**2+(h+b["sho"]-t[1])**2)<=r]
            if not len(X): continue
            X=X[body(T,X,h,b)]; X=sorted(X.tolist(),key=lambda x:(x[0]-t[0])**2+(x[1]-t[2])**2)
            for x in X:
                if not arm(T,np.array([x[0],h+b["sho"],x[1]]),t): continue
                if st is None: R[k]=dict(way=n,h=h,at=[round(v,2) for v in x]); break
                S,a=solid(st,i); got=False
                for dx,dz in DIRS:
                    Q=np.c_[x[0]+S[:,2]*dx+S[:,0]*dz,S[:,1],x[1]+S[:,2]*dz-S[:,0]*dx]
                    if (T.query(Q,distance_upper_bound=.2)[0]<CL).any(): continue
                    if not body(T,np.array([[x[0]+a*dx,x[1]+a*dz]]),0.,b)[0]: continue
                    R[k]=dict(way=n,h=h,tread=i+1,at=[round(v,2) for v in x],climb=[dx,dz]); got=True; break
                if got: break
            if R[k]: break
    return R
def main():
    out={}
    for g in sys.argv[3:]:
        P,N=cloud(g); full=cKDTree(P); low=cKDTree(P[~((N=="TEL-Gn")&(P[:,1]>2.5)&(np.abs(np.abs(P[:,0])-1.105)>.05))]); out[g]={}
        for it in V("things"):
            for j,t in enumerate(it["at"]):
                R=best(low if it.get("lifts_down") else full,t); out[g][f'{it["id"]}#{j}']=dict(at=t,**R); print(g,f'{it["id"]}#{j}',t,"|".join(f"{k}: "+(f'{v["way"]} {v["h"]} at {v["at"]} {v.get("climb","")}' if v else "NOT REACHED") for k,v in R.items()),flush=True)
    json.dump(out,open(sys.argv[2],"w"),indent=1)
if __name__=="__main__": main()
