"""E-541: does anything new touch anything old? Every new pipe, nozzle, valve and bottle against every other triangle of the model. python3 clash.py DL_DIR GAP_m"""
import sys,json,numpy as np
D,gap=sys.argv[1],float(sys.argv[2])
from scipy.spatial import cKDTree
def pts(t,c=.02):
    a,b,q=t[:,0],t[:,1],t[:,2]; L=np.maximum(np.linalg.norm(b-a,axis=1),np.maximum(np.linalg.norm(q-a,axis=1),np.linalg.norm(q-b,axis=1))); n=np.clip(np.ceil(L/c).astype(int),1,200); o=[]
    for nn in np.unique(n):
        s=t[n==nn]; u=np.array([(x/nn,y/nn) for x in range(nn+1) for y in range(nn+1-x)]); o.append((s[:,None,0]+(s[:,None,1]-s[:,None,0])*u[None,:,:1]+(s[:,None,2]-s[:,None,0])*u[None,:,1:]).reshape(-1,3))
    return np.concatenate(o)
for r in ('G1','G2','G3','G4','C1','SP'):
    T=np.load(f'{D}/{r}.npy');J=json.load(open(f'{D}/{r}.json'));i=0;new=[];old={}
    for m in J['meshes']:
        t=T[i:i+m['n']];i+=m['n'];p=m['part'] or '?'
        if p.startswith(('WM','TK-WM')): new.append(t)
        else: old.setdefault(p+('*'+m['move'] if m['move'] else ''),[]).append(t)
    N=pts(np.concatenate(new)); lo,hi=N.min(0)-.1,N.max(0)+.1; tree=cKDTree(N); res={}
    for p,l in old.items():
        t=np.concatenate(l); k=(t.max(1)>lo).all(1)&(t.min(1)<hi).all(1)
        if not k.any(): continue
        for ch in np.array_split(t[k],max(1,k.sum()//20000)):
            P=pts(ch); P=P[((P>lo)&(P<hi)).all(1)]
            if not len(P): continue
            d,j=tree.query(P,distance_upper_bound=gap); g=d<gap
            if g.any(): b=np.argmin(d); q=(round(float(d[b]),3),[round(float(x),2) for x in P[b]],int(g.sum())); 
            if g.any() and (p not in res or q[0]<res[p][0]): res[p]=q
    print(r,len(N),res)
