"""E-569: free room under the floor and behind the end racks of the growth rooms, 2 cm grid, union of all four rooms (what fits there fits in each). python3 under569.py   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts
C=.02; LO=np.array([-3.64,-2.40,-8.7]); N=np.array([364,370,870])   # x, y up to 5.0, z
for g in("G1","G2","G3","G4"):
    J=json.load(open(f"/tmp/dl_568/{g}.json")); A=np.load(f"/tmp/dl_568/{g}.npy",mmap_mode="r"); i=0; o=np.zeros(N,bool); mv=np.zeros(N,bool)
    for m in J["meshes"]:
        t=np.nan_to_num(np.asarray(A[i:i+m["n"]],np.float32)); i+=m["n"]; p=m["part"] or "?"
        if p in("CREW","suit") or not len(t): continue
        t=t[(abs(t[:,:,1])<8).all(1)]
        for c in np.array_split(t,max(1,len(t)//2000)):
            if not len(c): continue
            q=np.rint((pts(c.astype(float),.018)-LO)/C).astype(int); q=q[((q>=0)&(q<N)).all(1)]; (mv if m["move"] else o)[q[:,0],q[:,1],q[:,2]]=True
    np.savez_compressed(f"occ_{g}.npz",o=np.packbits(o),mv=np.packbits(mv)); print(g,o.mean().round(4),flush=True)
