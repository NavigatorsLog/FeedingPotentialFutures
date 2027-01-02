"""E-569 rule 3 below the floor: from the lane (S standing, K kneeling) or lying beside a lifted plate of a robot lane (P). Uses the bodies of E-563 (SRC-488).
python3 reach_low.py DUMPDIR TARGETS.json OUT.json G1 ...   TARGETS: {"G1":[[name,x,y,z],...]} in m. HATCH=1: with the two stairs (deck at DECK). AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,os,numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import label,distance_transform_edt as edt
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts
IN=.0254; B={"short woman":(60.04*IN,48.9*IN,(71.34-48.9)*IN,.20),"tall man":(73.62*IN,60.87*IN,(91.9-60.87)*IN,.225)}; CL=.02; ARM=.05; HAND=.15; DECK=float(os.environ.get("DECK","-2.33")); SKIP=set(os.environ.get("SKIP","CREW,suit").split(","))
LANES=json.loads(os.environ.get("LANES","[[-4.72,-0.5],[3.26,6.82]]")); FEET=json.loads(os.environ.get("FEET","[[0,-3.1],[0,4.1]]"))
def cloud(D,g):
    J=json.load(open(f"{D}/{g}.json")); A=np.load(f"{D}/{g}.npy",mmap_mode="r"); i=0; o=[]; n=[]
    for k,m in enumerate(J["meshes"]):
        t=np.nan_to_num(np.asarray(A[i:i+m["n"]],float)); i+=m["n"]; p=m["part"] or "?"
        if p in SKIP or not len(t): continue
        t=t[(t[:,:,1].min(1)<1.9)&(abs(t[:,:,0]).max(1)<4)]
        for c in np.array_split(t,max(1,len(t)//3000)):
            if len(c): q=pts(c,.025); q=q[q[:,1]<1.9]; q=np.unique(np.rint(q/.02).astype(np.int16),axis=0)*.02; o.append(q); n+=[p]*len(q)
    return np.concatenate(o),np.array(n)
def dome(z): d=np.clip((np.abs(z)-13.667/2)/1.825,0,1); return 3.699*np.sqrt(1-d*d)
def free_body(T,X,base,top,r):
    ys=np.r_[base+.16,np.arange(base+.10+r+CL,top-.10,.12),top-.10]; R=np.where((ys>top-.30)|(ys<base+.20),.12,r); ok=np.ones(len(X),bool)
    for y,q in zip(ys,R):
        i=np.where(ok)[0]
        if not len(i): break
        ok[i]=(T.query(np.c_[X[i,0],np.full(len(i),y),X[i,1]],distance_upper_bound=.5)[0]>q+CL)&(np.hypot(X[i,0],y-1.275)+q*.6<dome(X[i,1]))
    return ok
def arm(T,s,t):
    v=t-s; L=np.linalg.norm(v)
    if L<.35: return True
    q=s+np.outer(np.arange(.22,L-HAND,.04)/L,v); return len(q)==0 or bool((T.query(q,distance_upper_bound=.3)[0]>ARM).all())
PANFEET=json.loads(os.environ.get("PANFEET","[[0.25,-0.1],[0.35,2.9]]")); SIT={"short woman":(31.61*IN,20.28*IN),"tall man":(38.46*IN,25.71*IN)}; PAN=-1.64
def region(P,level,feet,box,high):
    """free places at one level that join the foot of a stair: 0.40 m wide, HIGH m tall"""
    c=.04; lo=np.array([-1.3,-8.2]); n=np.array([66,410]); q=P[(P[:,1]>level+.05)&(P[:,1]<level+high)]; i=np.rint((q[:,[0,2]]-lo)/c).astype(int); i=i[((i>=0)&(i<n)).all(1)]; o=np.zeros(n,bool); o[i[:,0],i[:,1]]=True
    X=lo[0]+c*np.arange(n[0]); Z=lo[1]+c*np.arange(n[1]); in_=np.zeros(n,bool)
    for x0,x1,z0,z1 in box: in_|=((X>=x0)&(X<=x1))[:,None]&((Z>=z0)&(Z<=z1))[None,:]
    o|=~in_; L,_=label(edt(~o)*c>=.20,np.ones((3,3))); R=np.zeros(n,bool)
    for f in feet:
        s=np.rint((np.array(f)-lo)/c).astype(int); l=L[s[0],s[1]]
        if l: R|=edt(~(L==l))*c<=.10
    return lo+c*np.argwhere(R)
def run(D,g,things,hatch):
    P,N=cloud(D,g); res={}; low=P[P[:,1]<.3]; E=np.zeros((0,2))
    deck=region(P,DECK,FEET,[(-.55,.55,a,b) for a,b in LANES],1.0) if hatch else E
    # from the deck one climbs onto the drip pan (0.69 m higher) and sits or moves on hands and knees there
    pan=region(P,PAN,PANFEET,[(-.45,1.0,-.46,3.22)],.80) if hatch else E
    for nm,x,y,z in things:
        t=np.array([x,y,z],float); k=(np.abs(P-t)<1.9).all(1); Q=P[k]; M=N[k]; away=np.linalg.norm(Q-t,axis=1)>.07; T=cKDTree(Q[away]); o={}; s=np.sign(x) or 1
        hole=(s*Q[:,0]>2.14)&(s*Q[:,0]<3.24)&(np.abs(Q[:,2]-z)<.45)&(Q[:,1]>-.12)&(Q[:,1]<.05)&np.isin(M,["SHL-Gn","SIGN","?"]); TP=cKDTree(Q[away&~hole])
        for b,(st,sh,r,rad) in B.items():
            o[b]=None; ways=[("standing",deck,DECK,st,sh),("on a 0.3 m tread",deck,DECK+.3,st,sh),("kneeling",deck,DECK,.74*st,sh-.26*st),("sitting on the drip pan",pan,PAN,*SIT[b]),("kneeling on the drip pan",pan,PAN,.74*st,sh-.26*st)]
            for way,Rg,base,top,shd in ways:
                if not len(Rg): continue
                X=Rg[(Rg[:,0]-x)**2+(Rg[:,1]-z)**2+(base+shd-y)**2<=r*r]
                if not len(X): continue
                X=X[free_body(T,X,base,base+top,rad)]; X=sorted(X.tolist(),key=lambda q:(q[0]-x)**2+(q[1]-z)**2)
                for q in X[:80]:
                    if arm(T,np.array([q[0],base+shd,q[1]]),t): o[b]=dict(way=way,at=[round(v,2) for v in q]); break
                if o[b]: break
            if not o[b] and abs(x)>1.3:
                for sy in(.12,-.10):   # lying on the floor; or with head and shoulder through the opening
                    for sx in np.arange(2.25 if sy<0 else 2.16,2.62 if sy<0 else 2.71,.09):
                        for sz in np.arange(z-.36,z+.37,.12):
                            a=np.array([s*sx,sy,sz])
                            if np.linalg.norm(a-t)<=r and (sy>0 or TP.query(a)[0]>.14) and arm(TP,a,t): o[b]=dict(way="lying at a lifted lane plate"+(", shoulder through" if sy<0 else ""),at=[round(s*sx,2),round(sz,2)]); break
                        if o[b]: break
                    if o[b]: break
        res[nm]=dict(at=[x,y,z],**o)
    return res,np.concatenate([deck,pan])
if __name__=="__main__":
    D,tf,out=sys.argv[1:4]; TT=json.load(open(tf)); res={}; h=os.environ.get("HATCH","1")=="1"
    for g in sys.argv[4:]:
        res[g],Rg=run(D,g,TT[g] if g in TT else TT["all"],h); r=res[g]; bad=[k for k,v in r.items() if not all(v[b] for b in B)]; print(g,len(r),"things; lane spots",len(Rg),"; not reached by both:",len(bad),flush=True)
    json.dump(res,open(out,"w"),indent=1)
