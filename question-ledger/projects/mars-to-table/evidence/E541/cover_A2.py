"""E-541 A2: which places in a growth room can a nozzle see? Rays through the 3D model's own triangles. python3 cover.py DL_DIR places.json OUT.json"""
import json,sys,numpy as np
D,PL,OUT=sys.argv[1:4]; P=json.load(open(PL)); R_=2*2**.5
def tri(r):
    T=np.load(f'{D}/{r}.npy').astype(np.float64); J=json.load(open(f'{D}/{r}.json')); i=0; keep=[]
    for m in J['meshes']:
        k=(m['part'] or ''); 
        if not (k.startswith(('WM','person','CR')) or m['move'] or 'plant' in (m['mat'] or '').lower()): keep.append(T[i:i+m['n']])
        i+=m['n']
    return np.concatenate(keep)
def hit(T,o,ds):
    """for one origin o and many end points: True where a triangle stands between"""
    a,b,c=T[:,0],T[:,1],T[:,2]; e1,e2=b-a,c-a; s=o-a; qv=np.cross(s,e1); out=np.zeros(len(ds),bool)
    for i,d in enumerate(ds):
        h=np.cross(d,e2); det=(e1*h).sum(1); ok=np.abs(det)>1e-12; inv=np.where(ok,1/np.where(ok,det,1),0); u=(s*h).sum(1)*inv; v=(d*qv).sum(1)*inv; t=(e2*qv).sum(1)*inv; out[i]=bool((ok&(u>=0)&(v>=0)&(u+v<=1)&(t>.02)&(t<.97)).any())
    return out
def judge(T,N,pts):
    seen=np.zeros(len(pts),bool)
    for n in N:
        n=np.array(n,float); d=pts-n; near=(np.hypot(d[:,0],d[:,2])<=R_)&(d[:,1]<0)&~seen
        if near.any(): idx=np.where(near)[0]; lo=np.minimum(n,pts[idx].min(0))-.05; hi=np.maximum(n,pts[idx].max(0))+.05; K=T[(T.max(1)>lo).all(1)&(T.min(1)<hi).all(1)]; seen[idx]=~hit(K,n,d[idx])
    return seen
res={}
for r in P['rooms']:
    T=tri(r); z=np.arange(-6.5,6.51,.5); aisle=np.array([[x,1.0,q] for x in (-2.2,0,2.2) for q in z]); crown=np.array([[x,y,q] for x in (-1.5,-.75,.75,1.5) for y in (3.2,) for q in np.arange(-5.5,5.51,.5)]); top=np.array([[x,4.34,q] for x in (-1.2,-.7,.7,1.2) for q in np.arange(-5.5,5.51,.5)]); shelf=np.array([[x,y,q] for x in (-2.985,-1.4225,-.7875,.7875,1.4225,2.985) for y in (.75,1.8) for q in np.arange(-6,6.01,.5) if abs(q)>1.5]); low=np.array([[x,-1.0,q] for x in (-.9,-.1,.7) for q in (.3,.9,1.5,2.5,3.1)])
    res[r]={k:{n:dict(seen=int(s.sum()),of=len(s),missed=[[round(float(c),2) for c in p] for p in q_[~s]][:8]) for n,q_ in (('aisles',aisle),('above the upper trays',crown),('pumps under the floor',low),('above the lights',top),('inside the shelves, told only',shelf)) for s in [judge(T,N,q_)]} for k,N in (('drawn, eight',P['old']),('new',P['new']))}; print(r,{k:{n:(x['seen'],x['of']) for n,x in v.items()} for k,v in res[r].items()})
json.dump(res,open(OUT,'w'),indent=1)
