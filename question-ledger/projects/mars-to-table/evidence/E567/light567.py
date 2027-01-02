"""E-567 rule 8: is there enough light to work by? Direct light only, nothing thrown back by walls (so it errs to the dark side). Rays through the 3 cm grid of the model. python3 light567.py OCC.npy LAMPS.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,numpy as np,numba as nb
from scipy.ndimage import distance_transform_edt as edt
from occ567 import LO,HI,C
occ=np.load(sys.argv[1]); i,j,k=[np.rint((np.array(q)-LO)/C).astype(int) for q in((-2.52,.09,.77),(-1.85,2.14,.83),(0,0,0))]; occ[i[0]:j[0],i[1]:j[1],i[2]:j[2]+1]=False
for a,b in(((1.0,2.18,5.95),(2.85,2.32,6.25)),((-1.80,2.18,5.55),(-1.50,2.32,7.25)),((2.55,1.93,2.70),(3.45,1.98,2.95))): occ[tuple(slice(int(round((p-LO[n])/C)),int(round((q-LO[n])/C))+1) for n,(p,q) in enumerate(zip(a,b)))]=False   # lamps do not shade themselves   # the door of the digester's box is glass, and open when somebody works there
L=json.load(open(sys.argv[2])); I=json.load(open("inputs_E567.json")); lm=I["lamp_lm_W"]["v"]
@nb.njit(parallel=True,cache=True)
def lux(occ,P,N,E,I0,lo,c,turn):   # P points, N normals, E emitters that shine down (I = I0 cos), result per point and lamp
    R=np.zeros((len(P),len(E)),np.float32)
    for i in nb.prange(len(P)):
        for j in range(len(E)):
            d=E[j]-P[i]; r=np.sqrt((d*d).sum()); u=d/r; cl=u[1]; cp=1. if turn else (u*N[i]).sum()
            if cl<=0.02 or cp<=0.02: continue
            hit=False; s=.07
            while s<r-.05:
                a=int(round((P[i,0]+u[0]*s-lo[0])/c)); b=int(round((P[i,1]+u[1]*s-lo[1])/c)); k=int(round((P[i,2]+u[2]*s-lo[2])/c))
                if a>=0 and b>=0 and k>=0 and a<occ.shape[0] and b<occ.shape[1] and k<occ.shape[2] and occ[a,b,k]: hit=True; break
                s+=.02
            if not hit: R[i,j]=I0[j]*cl*cp/r**2
    return R
def emitters(L):
    E=[];I0=[];own=[]
    for k,l in L.items():
        x0,x1=np.array(l["from"]),np.array(l["to"]); m=max(2,int(np.linalg.norm(x1-x0)/.2)+1)
        for t in np.linspace(0,1,m): E.append(x0+(x1-x0)*t-[0,.03,0]); I0.append(l["W"]*lm/np.pi/m); own.append(k)
    return np.array(E),np.array(I0),np.array(own)
ax=[LO[a]+np.arange(occ.shape[a])*C for a in range(3)]
def tops(h0,h1,x0,x1,z0,z1,free=.30):   # free places on a surface between two heights
    o=[]
    for i in np.flatnonzero((ax[0]>x0)&(ax[0]<x1))[::3]:
        for k in np.flatnonzero((ax[2]>z0)&(ax[2]<z1))[::3]:
            a,b=int(round((h0-LO[1])/C)),int(round((h1-LO[1])/C)); q=np.flatnonzero(occ[i,a:b+1,k])
            if len(q):
                y=a+q[-1]
                if not occ[i,y+1:y+1+int(free/C),k].any(): o.append((ax[0][i],LO[1]+y*C+.03,ax[2][k]))
    return np.array(o)
def floor(y0,mask,r=.25):
    a,b=int(round((y0+.06-LO[1])/C)),int(round((y0+1.95-LO[1])/C)); f=~occ[:,a:b,:].any(1); e=edt(f)*C; o=[(ax[0][i],y0+.03,ax[2][k]) for i in range(0,occ.shape[0],4) for k in range(0,occ.shape[2],4) if e[i,k]>r and mask(ax[0][i],ax[2][k])]; return np.array(o)
A={"worktops of the kitchen":tops(.84,.96,2.7,3.45,.35,4.6),"island":tops(.84,.96,.36,1.1,-.4,4.6),"dining tables":tops(.70,.80,-2.6,3.2,5.2,7.5),"repair bench":tops(.84,.96,-2.4,-1.2,-6.2,-5.5)}
W={"ways and stores":floor(0.,lambda x,z:abs(z)<7.6 and abs(x)<3.3 and not(x<-.55 and(-6.23<z<4.3))),"repair room":floor(0.,lambda x,z:-3.4<x<-.6 and -6.2<z<-3.8),"racks on the left":floor(0.,lambda x,z:-3.4<x<-.6 and -3.7<z<-.55),"waste corner":floor(0.,lambda x,z:-3.4<x<-.6 and -.5<z<2.2),"cellar":floor(-2.25,lambda x,z:abs(x)<1.2 and abs(z)<6.2,.20)}
H=json.load(open("/home/claude/e566w/reach_4.json")); import re
src=open("/home/claude/e566w/reach566.py").read(); T=eval("["+re.search(r"T=\[(.*?)\]\nSTEPS",src,re.S)[1]+"]"); hands=np.array([t[1] for t in T],float); hn=[t[0] for t in T]
def run(L):
    E,I0,own=emitters(L); R={}
    for grp,D in(("work",A),("way",W)):
        for k,P in D.items():
            if len(P)==0: R[k]=dict(kind=grp,points=0); continue
            v=lux(occ,P,np.tile([0.,1.,0.],(len(P),1)),E,I0,LO,C,False); s=v.sum(1); R[k]=dict(kind=grp,points=len(P),mean=round(float(s.mean())),least=round(float(s.min())))
            g={l["circuit"] for l in L.values()}; R[k]["least mean with one circuit dead"]=round(min(float(v[:,[L[o]["circuit"]!=c for o in own]].sum(1).mean()) for c in g))
    q=np.max([lux(occ,hands+np.array(d),np.zeros((len(hands),3)),E,I0,LO,C,True).sum(1) for d in((0,0,0),(.1,0,0),(-.1,0,0),(0,.1,0),(0,0,.1),(0,0,-.1))],0); R["hands"]=dict(kind="hands",points=len(hands),least=round(float(q.min())),dark=[[hn[i],round(float(q[i]))] for i in np.argsort(q) if q[i]<I["lux"]["v"]["hands_least"]]); return R   # A2: some points lie inside the thing that is held; the best of it and five points 10 cm around it
if __name__=="__main__":
    R=run(L); v=I["lux"]["v"]; ok=all((r["mean"]>=v["work_mean"] if r["kind"]=="work" else r["mean"]>=v["way_mean"]) for r in R.values() if r["kind"]!="hands" and r["points"]) and not R["hands"]["dark"]; R["PASS"]=ok; json.dump(R,open(sys.argv[3],"w"),indent=1)
    for k,r in R.items(): print(k,r)
