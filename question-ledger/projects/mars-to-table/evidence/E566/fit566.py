"""E-566 rules 1 and 2: does everything new fit, and what does it touch? python3 fit566.py DUMP OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np,collections
DL,OUT=sys.argv[1:3]; A=np.load(f"{DL}/C1.npy").astype(float); J=json.load(open(f"{DL}/C1.json")); D=json.load(open("digester.json")); SV=json.load(open("/home/claude/e502_walk/src/services.json")); part=np.array(sum([[m["part"]]*m["n"] for m in J["meshes"]],[])); lo,hi=A.min(1),A.max(1); STEP=.01
def grid(a,b): return np.linspace(a,b,max(2,int(np.ceil((b-a)/STEP))+1))
def boxpts(x,y,z,w,h,d):
    X,Y,Z=grid(x-w/2,x+w/2),grid(y-h/2,y+h/2),grid(z-d/2,z+d/2); o=[]
    for (U,V,f) in((X,Y,lambda u,v,s:(u,v,np.full_like(u,z+s*d/2))),(X,Z,lambda u,v,s:(u,np.full_like(u,y+s*h/2),v)),(Y,Z,lambda u,v,s:(np.full_like(u,x+s*w/2),u,v))):
        u,v=[q.ravel() for q in np.meshgrid(U,V)]; o+=[np.stack(f(u,v,s),1) for s in(-1,1)]
    return np.concatenate(o)
def cylpts(c,r,l,ax,r2):
    k=max(8,int(2*np.pi*max(r,r2)/STEP)); t=np.linspace(0,2*np.pi,k,endpoint=False); o=[]
    for h in grid(-l/2,l/2): q=r2+(r-r2)*(h+l/2)/l; o.append(np.stack([q*np.cos(t),np.full(k,h),q*np.sin(t)],1))
    for h,R in((-l/2,r2),(l/2,r)):
        for q in np.arange(0,R,STEP): o.append(np.stack([q*np.cos(t),np.full(k,h),q*np.sin(t)],1))
    p=np.concatenate(o); p=p[:,[1,0,2]] if ax=="x" else p[:,[0,2,1]] if ax=="z" else p; return p+np.array(c)
def smooth(P,b):   # the page rounds its corners; here the corner is cut the same way, closely enough for 1 mm
    P=[np.array(p,float) for p in P]; o=[P[0]]
    for a,q,c in zip(P,P[1:],P[2:]):
        u,v=a-q,c-q; lu,lv=np.linalg.norm(u),np.linalg.norm(v); k=min(b,lu*.45,lv*.45); s,e=q+u/lu*k,q+v/lv*k
        o+=[(1-t)**2*s+2*t*(1-t)*q+t*t*e for t in np.linspace(0,1,7)]
    return o+[P[-1]]
def pipepts(P,r,b):
    o=[]; 
    for a,c in zip(*(lambda q:(q,q[1:]))(smooth(P,b))):
        d=c-a; l=np.linalg.norm(d); 
        if l<1e-6: continue
        d/=l; u=np.cross(d,[0,1,0] if abs(d[1])<.9 else [1,0,0]); u/=np.linalg.norm(u); v=np.cross(d,u); k=max(8,int(2*np.pi*r/STEP)); t=np.linspace(0,2*np.pi,k,endpoint=False)
        for h in grid(0,l): o.append(a+d*h+r*(np.cos(t)[:,None]*u+np.sin(t)[:,None]*v))
    return np.concatenate(o)
def dist(P,T):
    a,b,c=T[:,0],T[:,1],T[:,2]; ab,ac=b-a,c-a; n=np.cross(ab,ac); nn=np.maximum((n*n).sum(1),1e-18); best=np.full(len(P),9.); who=np.zeros(len(P),int)
    for s in range(0,len(P),400):
        p=P[s:s+400,None]; ap=p-a; v=(np.cross(ap,ac)*n).sum(2)/nn; w=(np.cross(ab,ap)*n).sum(2)/nn; d=np.where((v>=0)&(w>=0)&(v+w<=1),np.abs((ap*n).sum(2))/np.sqrt(nn),9.)
        for u,q in((a,b),(b,c),(c,a)): e=q-u; t=np.clip(((p-u)*e).sum(2)/np.maximum((e*e).sum(1),1e-18),0,1); d=np.minimum(d,np.linalg.norm(p-u-t[...,None]*e,axis=2))
        who[s:s+400]=d.argmin(1); best[s:s+400]=d.min(1)
    return best,who
items=[]
for i,e in enumerate(D["parts"]):
    if e[0]=="b": items.append((f"{e[1]}#{i}",e[1],boxpts(*e[4:10])))
    else: items.append((f"{e[1]}#{i}",e[1],cylpts(e[4:7],e[7],e[8],e[9],e[10])))
for t,p,m,r,P,b in D["lines"]: items.append((t,p,pipepts([[c/1000 for c in q] for q in P],r/1000,b)))
for e in SV["C1"]:
    if e[0] in("A-C1-01","NS-C1-02","CO2-C1-01","WW-C1-01","CD-C1-01","W-C1-01"): items.append((e[0],e[2],pipepts([[c/1000 for c in q] for q in e[5]],e[4]/1000,.10 if e[1]=="duct" else max(.035,1.6*e[4]/1000))))
q=D["door"]; _c,_s=np.cos(1.30),np.sin(1.30); _P=boxpts((q["x1"]-q["x0"])/2,(q["y0"]+q["y1"])/2,0,q["x1"]-q["x0"],q["y1"]-q["y0"],q["t"]); items.append(("door open",q["part"]+"*",np.stack([q["x0"]+_P[:,0]*_c+_P[:,2]*_s,_P[:,1],q["z"]-_P[:,0]*_s+_P[:,2]*_c],1))); items.append(("door",q["part"],boxpts((q["x0"]+q["x1"])/2,(q["y0"]+q["y1"])/2,q["z"],q["x1"]-q["x0"],q["y1"]-q["y0"],q["t"])))
R=[]
for n,p,P in items:
    a,b=P.min(0)-.012,P.max(0)+.012; k=((hi>=a)&(lo<=b)).all(1); T=A[k]; pt=part[k]
    if not len(T): continue
    # its own skin: triangles with all corners (and middles) on this shape
    V=np.concatenate([T.reshape(-1,3),T.mean(1)]); near=np.array([np.sqrt(((P-v)**2).sum(1).min()) for v in V]) if len(V)*len(P)<4e8 else np.full(len(V),9.); m=len(T); own=(near[:3*m].reshape(-1,3)<.0085).all(1)&(near[3*m:]<.0085)&(pt==p)
    T,pt=T[~own],pt[~own]
    if not len(T): continue
    d,w=dist(P,T)
    for o in sorted(set(pt[w[d<.0098]])): s=(pt[w]==o)&(d<.0098); i=int(np.where(s,d,9).argmin()); R.append(dict(item=n,part=p,other=o,mm=round(1000*float(d[i]),1),at=[round(float(v),3) for v in P[i]],points=int(s.sum()),box=[[round(float(v),3) for v in P[s].min(0)],[round(float(v),3) for v in P[s].max(0)]]))
json.dump(R,open(OUT,"w"),indent=0); print(len(items),"shapes,",len(R),"places closer than 9.8 mm to another part")
