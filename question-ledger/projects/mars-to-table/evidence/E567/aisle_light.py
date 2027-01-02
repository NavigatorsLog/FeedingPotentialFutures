"""E-567 A6: escape light in the cross aisle before the breathing sets and the panel, by the sum of E-565 (240 lm, even over the lower half). Frame of the room. AI safety gate not yet passed; human review required (DR-25)."""
import json,numpy as np,re
A=np.load('/tmp/dl_567/C1.npy').astype(float); J=json.load(open('/tmp/dl_567/C1.json')); part=np.repeat([m['part'] for m in J['meshes']],[m['n'] for m in J['meshes']]); mv=np.repeat([m['part'] in('ESCL','suit','suit2','') for m in J['meshes']],[m['n'] for m in J['meshes']])
E=A[part=='ESCL']; c=E.mean(1); L=[]
for p in c:   # one middle for each lamp
    for q in L:
        if np.linalg.norm(q[0]/q[1]-p)<.35: q[0]+=p; q[1]+=1; break
    else: L.append([p.copy(),1])
L=[q[0]/q[1] for q in L]; L=[l for l in L if 2.3<l[1]<2.7 or l[2]>8];   # the hanging rods are not lamps
print(len(L),[l.round(2).tolist() for l in L]); T=A[~mv]
def free(a,b):
    d=b-a; e1,e2=T[:,1]-T[:,0],T[:,2]-T[:,0]; h=np.cross(d,e2); k=(e1*h).sum(1); ok=abs(k)>1e-12; f=np.where(ok,1/np.where(ok,k,1),0); s=a-T[:,0]; u=f*(s*h).sum(1); q=np.cross(s,e1); v=f*(q@d); t=f*(e2*q).sum(1); return not (ok&(u>=0)&(v>=0)&(u+v<=1)&(t>1e-3)&(t<1-1e-3)).any()
import sys,itertools
def col(l,P): return np.array([240/(2*np.pi)*(l[1]-p[1])/np.linalg.norm(l-p)**3 if free(p,np.array(l)-[0,.06,0]) else 0. for p in P])

import sys
G=[(x,z) for x in np.arange(-2.78,2.51,.18) for z in np.arange(-6.58,-6.27,.10)]+[(x,-6.46) for x in np.arange(-2.7,2.5,.3)]
sys.path.insert(0,'/home/claude/e544w'); from lib544 import pts as P5; from scipy.spatial import cKDTree
q=T[(T[:,:,1].max(1)>.06)&(T[:,:,1].min(1)<1.6)&(T[:,:,2].min(1)<-5.5)]; K=cKDTree(np.unique(np.round(np.concatenate([P5(c,.03) for c in np.array_split(q,40) if len(c)])[:,[0,2]],2),axis=0)); P=[np.array([x,.01,z]) for x,z in G if K.query([x,z])[0]>.18]; print(len(P),'points')
B=np.stack([col(l,P) for l in L],1); rate=lambda M: (round(float(M.sum(1).min()),2),round(float(M.sum(1).mean()),1),round(float((M.sum(1)-M.max(1)).min()),2)); print('as it is',rate(B)); s=B.sum(1)
for p,v in sorted(zip([tuple(np.round(p[[0,2]],2).tolist()) for p in P],s.round(2)))[::3]: print(p,v,end=' ')
print()
C=[(x,y,z) for x in(-2.6,-2.2,-1.8,-1.4) for y,z in((2.40,-6.34),(2.40,-6.27))]+[(x,2.40,z) for x in(1.0,1.4,1.8,2.2,2.5) for z in(-6.05,-6.45,-6.60)]+[(-1.0,2.40,-6.28),(-.75,2.40,-6.28)]
Q=[col(np.array(c),P) for c in C]
for n in(1,2,3):
    o=[]
    for k in itertools.combinations(range(len(C)),n):
        r=rate(np.c_[B,np.stack([Q[i] for i in k],1)]); o.append((min(r[0]/1.1,r[2]/.55),r,[C[i] for i in k]))
    o.sort(key=lambda t:-t[0]); print(n,o[:4])
