"""E-568: map of the far end of a room, 0.06 to 1.60 m up: '#' something in the way, '.' free for a body 0.40 m wide, 'o' joins the aisle. python3 map568.py G1 [nocable]   AI safety gate not yet passed; human review required (DR-25)."""
import numpy as np,json,sys
from scipy.ndimage import label,distance_transform_edt as edt
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts
g=sys.argv[1]; D="/tmp/dl_567"; M=json.load(open(f"{D}/{g}.json")); A=np.nan_to_num(np.load(f"{D}/{g}.npy")).astype(float); part=np.repeat([m["part"] or "?" for m in M["meshes"]],[m["n"] for m in M["meshes"]]); mv=np.repeat([bool(m["move"]) for m in M["meshes"]],[m["n"] for m in M["meshes"]])
k=~mv&~np.isin(part,["CREW","suit","STEP-Gn"]); 
if len(sys.argv)>2:
    c=A.mean(1); k&=~((part=="CBL-Gn")&(abs(c[:,0])>2.63)&(c[:,2]>6.85)&(c[:,2]<7.02)&(c[:,1]>1.1)&(c[:,1]<1.97))
A=A[k]; part=part[k]; s=(A[:,:,1].max(1)>.06)&(A[:,:,1].min(1)<1.6)&(A[:,:,2].max(1)>5.9); A=A[s]; part=part[s]
lo=np.array([-3.9,-9.2]); c=.04; n=np.array([196,460]); P=[];Q=[]
for q in np.array_split(np.arange(len(A)),max(1,len(A)//3000)):
    for a in q: 
        p=pts(A[a:a+1],.02) if False else None
    x=pts(A[q],.02); P.append(x)
q=np.concatenate(P); q=q[(q[:,1]>.06)&(q[:,1]<1.6)]; i=np.rint((q[:,[0,2]]-lo)/c).astype(int); i=i[((i>=0)&(i<n)).all(1)]; o=np.zeros(n,bool); o[i[:,0],i[:,1]]=True; o[:,0:int((5.9-lo[1])/c)]=False
L,_=label(edt(~o)*c>=.20,np.ones((3,3))); s0=np.rint((np.array([0,6.0])-lo)/c).astype(int); l0=L[s0[0],s0[1]]; R=edt(~(L==l0))*c<=.10
for z in np.arange(6.0,9.3,.08):
    j=int(round((z-lo[1])/c)); 
    if j<n[1]: print(f"{z:5.2f} "+"".join("o" if R[a,j] else "#" if o[a:a+2,j:j+2].any() else "." if L[a,j] else " " for a in range(4,192,2)))
