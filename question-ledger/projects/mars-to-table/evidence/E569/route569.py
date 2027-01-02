"""E-569: a pipe finds its way through what stands in the room. 2 cm cells; every cell nearer than radius+gap to a thing is shut. from route569 import Room. AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np,itertools
from scipy.ndimage import distance_transform_edt as edt
from skimage.graph import MCP
C=.02; LO=np.array([-3.64,-2.40,-8.7]); N=np.array((364,370,870)); ax=[LO[i]+C*np.arange(N[i]) for i in range(3)]
d=np.clip((np.abs(ax[2])-13.667/2)/1.825,0,1); RZ=3.699*np.sqrt(1-d*d); r2=np.sqrt(ax[0][:,None]**2+(ax[1][None,:]-1.275)**2); OUT=np.stack([r2>=RZ[k]-.012 for k in range(N[2])],2)
def ix(p): return np.rint((np.array(p,float)-LO)/C).astype(int)
def pt(i): return LO+C*np.array(i)
class Room:
    def __init__(s,g):
        z=np.load(f"/home/claude/e569w/occ_{g}.npz"); f=lambda k:np.unpackbits(z[k])[:np.prod(N)].reshape(N).astype(bool); s.g=g; s.o=f("o")|f("mv")|OUT; s.keep=np.zeros(N,bool); s.lines=[]; s._d=None
    def shut(s,a,b): i,j=np.maximum(0,ix(np.minimum(a,b))),np.minimum(N,ix(np.maximum(a,b))+1); s.keep[i[0]:j[0],i[1]:j[1],i[2]:j[2]]=True
    def open(s,a,b): i,j=np.maximum(0,ix(np.minimum(a,b))),np.minimum(N,ix(np.maximum(a,b))+1); s.keep[i[0]:j[0],i[1]:j[1],i[2]:j[2]]=False
    def hole(s,a,b): i,j=np.maximum(0,ix(np.minimum(a,b))),np.minimum(N,ix(np.maximum(a,b))+1); s.o[i[0]:j[0],i[1]:j[1],i[2]:j[2]]=False
    def box(s,a,b): i,j=np.maximum(0,ix(np.minimum(a,b))),np.minimum(N,ix(np.maximum(a,b))+1); s.o[i[0]:j[0],i[1]:j[1],i[2]:j[2]]=True; s._d=None
    def dist(s):
        if s._d is None: s._d=edt(~s.o)*C
        return s._d
    def clear(s,a,b):
        i,j=np.maximum(0,ix(np.minimum(a,b))),np.minimum(N,ix(np.maximum(a,b))+1); l,h=np.maximum(0,i-8),np.minimum(N,j+8); D=edt(~s.o[l[0]:h[0],l[1]:h[1],l[2]:h[2]])*C; i,j=i-l,j-l; return float(D[i[0]:j[0],i[1]:j[1],i[2]:j[2]].min())
    def route(s,a,b,r,gap=.012,ends=.10,lo=None,hi=None,pad=.9,free_ends=True):
        """a, b: ends (m); within ENDS of an end things may be near (the pipe meets what it serves)"""
        lo=lo or np.minimum(a,b)-pad; hi=hi or np.maximum(a,b)+pad; A,Bb=ix(a),ix(b); l,h=np.maximum(0,ix(lo)),np.minimum(N,ix(hi)+1); w=tuple(slice(x,y) for x,y in zip(l,h)); D=(edt(~s.o[w])*C).astype(np.float32); bad=(D<r+gap)|s.keep[w]
        if free_ends:
            G=np.ogrid[w]; 
            for e in(A,Bb): bad&=~(((G[0]-e[0])**2+(G[1]-e[1])**2+(G[2]-e[2])**2)*C*C<=ends**2)
        cost=np.where(bad,np.float32(-1),1+np.float32(.6)*np.exp(-np.maximum(0,D-r-gap)/np.float32(.06))); del D; m=MCP(cost,fully_connected=False); c,_=m.find_costs([tuple(A-l)],[tuple(Bb-l)]); 
        if not np.isfinite(c[tuple(Bb-l)]): return None
        P=np.array(m.traceback(tuple(Bb-l))); ok=~bad
        def leg(p,q):
            i,j=np.minimum(p,q),np.maximum(p,q)+1; return ok[i[0]:j[0],i[1]:j[1],i[2]:j[2]].all()
        def link(p,q):
            d=[k for k in range(3) if p[k]!=q[k]]
            if len(d)<=1: return [q] if leg(p,q) else None
            for o in itertools.permutations(d):
                t=p.copy(); L=[]; good=True
                for k in o:
                    u=t.copy(); u[k]=q[k]
                    if not leg(t,u): good=False; break
                    L.append(u); t=u
                if good: return L
            return None
        out=[P[0]]; i=0
        while i<len(P)-1:
            best=None
            for j in range(len(P)-1,i,-max(1,(len(P)-1-i)//60)):
                L=link(out[-1],P[j])
                if L: best=(j,L); break
            if not best: best=(i+1,[P[i+1]])
            i=best[0]; out+=best[1]
        Q=[out[0]]
        for k in range(1,len(out)-1):
            a1,b1=out[k]-Q[-1],out[k+1]-out[k]
            if not(np.count_nonzero(a1)==1 and np.count_nonzero(b1)==1 and np.nonzero(a1)[0][0]==np.nonzero(b1)[0][0]): Q.append(out[k])
        Q.append(out[-1]); R=[pt(q+l) for q in Q]; R[0]=np.array(a,float); R[-1]=np.array(b,float); R=[tuple(np.round(x,3)) for x in R]; s.add(R,r); return R
    def add(s,R,r):
        for p,q in zip(R[:-1],R[1:]):
            p,q=np.array(p),np.array(q); n=max(1,int(np.linalg.norm(q-p)/.015)); k=int(np.ceil(r/C))
            for t in np.linspace(0,1,n+1):
                i=ix(p+t*(q-p)); s.o[tuple(slice(max(0,i[a]-k),i[a]+k+1) for a in range(3))]=True
        s._d=None
