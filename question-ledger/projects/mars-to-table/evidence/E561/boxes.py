"""E-561: where the parts of a growth room stand (3D model). AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
def boxes(s,only=None):
    L=json.load(open(f'/tmp/dl_s7/{s}.json')); T=np.load(f'/tmp/dl_s7/{s}.npy',mmap_mode='r'); i=0; R={}
    for m in L['meshes']:
        t=np.asarray(T[i:i+m['n']],float); i+=m['n']
        if only and m['part'] not in only: continue
        k=max(1,m['inst']); n=m['n']//k
        for j in range(k):
            q=t[j*n:(j+1)*n].reshape(-1,3)
            if len(q): R.setdefault(m['part'],[]).append((q.min(0),q.max(0)))
    return R
if __name__=='__main__':
    for p,b in sorted(boxes(sys.argv[1]).items(),key=lambda x:str(x[0])):
        a=np.array([x[0] for x in b]).min(0).round(2); c=np.array([x[1] for x in b]).max(0).round(2); print(p,len(b),a.tolist(),c.tolist())
