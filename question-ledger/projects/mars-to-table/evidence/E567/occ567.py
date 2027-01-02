"""E-567: the commons as a 3 cm grid of the 3D model. AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts
LO,HI,C=np.array([-3.9,-2.7,-8.2]),np.array([3.9,5.2,8.2]),.03
def load(dl="/tmp/dl_566",s="C1"):
    J=json.load(open(f"{dl}/{s}.json")); A=np.load(f"{dl}/{s}.npy",mmap_mode="r"); i=0
    for m in J["meshes"]:
        t=np.asarray(A[i:i+m["n"]],float); i+=m["n"]
        if len(t) and m["part"] not in("CREW",): yield m["part"] or "?",t
def grid(dl="/tmp/dl_566"):
    n=np.ceil((HI-LO)/C).astype(int)+1; o=np.zeros(n,bool)
    for k,t in load(dl):
        t=t[np.linalg.norm(np.cross(t[:,1]-t[:,0],t[:,2]-t[:,0]),axis=1)>1e-10]
        for ch in np.array_split(t,max(1,len(t)//15000)):
            if len(ch): i=np.rint((pts(ch,.02)-LO)/C).astype(np.int32); i=i[((i>=0)&(i<n)).all(1)]; o[i[:,0],i[:,1],i[:,2]]=True
    return o
if __name__=="__main__":
    o=grid(); np.save("occ.npy",o); print(o.shape,o.mean())
    import matplotlib; matplotlib.use("Agg"); import matplotlib.pyplot as plt
    f,a=plt.subplots(2,3,figsize=(20,13))
    for ax,(z0,z1) in zip(a.flat,[(-7.9,-6.9),(-6.9,-4.3),(-4.3,-.5),(-.5,2.3),(2.3,4.9),(4.9,7.8)]):
        i,j=[int((z-LO[2])/C) for z in(z0,z1)]; ax.imshow(o[:,:,i:j].mean(2).T,origin="lower",extent=(LO[0],HI[0],LO[1],HI[1]),cmap="viridis",vmax=.3); ax.set_title(f"z {z0} to {z1}"); ax.grid(alpha=.25); ax.set_xticks(np.arange(-3.5,3.6,.5)); ax.set_yticks(np.arange(-2.5,5.1,.5))
    plt.tight_layout(); plt.savefig("sec.png",dpi=55)
