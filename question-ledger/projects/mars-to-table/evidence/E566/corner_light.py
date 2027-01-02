"""E-566: escape light in the new work place, by the sum of E-565 (240 lm, even over the lower half). Frame of the room. AI safety gate not yet passed; human review required (DR-25)."""
import json,numpy as np,re
A=np.load('/tmp/dl_566/C1.npy').astype(float); J=json.load(open('/tmp/dl_566/C1.json')); part=np.repeat([m['part'] for m in J['meshes']],[m['n'] for m in J['meshes']]); mv=np.repeat([m['part'] in('ESCL','suit','suit2','') for m in J['meshes']],[m['n'] for m in J['meshes']])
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
G=[(x,z) for x in np.arange(-2.5,-.6,.15) for z in np.arange(-.40,1.45,.15)]; solid=[(-3.4,-1.72,.76,2.3),(-3.4,-2.53,-.2,.8),(-2.56,-1.96,-.5,.11),(-1.98,-1.70,-.5,-.22),(-1.06,-.6,-.5,.77),(-1.82,-1.38,1.39,1.9),(-1.4,-.6,1.43,2.2)]
P=[np.array([x,.01,z]) for x,z in G if not any(a-.15<x<b+.15 and c-.15<z<d+.15 for a,b,c,d in solid)]; print(len(P),'points'); B=np.stack([col(l,P) for l in L],1); rate=lambda M: (round(float(M.sum(1).min()),2),round(float(M.sum(1).mean()),1),round(float((M.sum(1)-M.max(1)).min()),2)); print('as it is',rate(B))
C=[(x,y,z) for x,y,z in [(-2.0,2.42,.745),(-1.35,2.42,-.46),(-1.20,2.42,-.46),(-2.2,2.42,-.46),(-2.35,2.42,-.46),(-1.76,2.45,1.35),(-.8,2.42,-.46),(-1.76,2.62,1.32),(-1.9,2.2,.745),(-1.2,2.42,2.19)]]
K=[col(np.array(c),P) for c in C]
for c,k in zip(C,K): print(c,rate(np.c_[B,k]))
for (c,k),(d,q) in itertools.combinations(zip(C,K),2):
    r=rate(np.c_[B,k,q])
    if r[0]>=1.1 and r[2]>=.55: print(c,d,r)
best=[]
for (c,k),(d,q) in itertools.combinations(zip(C,K),2): M=np.c_[B,k,q]; o=M.sum(1)-M.max(1); best.append((int((o<.55).sum()),c,d,rate(M),[tuple(np.round(P[i][[0,2]],2)) for i in np.where(o<.55)[0]][:6]))
for b in sorted(best,key=lambda t:t[0])[:6]: print(b)
