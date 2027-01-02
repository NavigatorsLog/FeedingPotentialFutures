# E-568: the rule that is new: the spot where the feet are joins the aisle by free floor 0.40 m wide, 0.06 to 1.60 m up (DR-246). Stored steps and what moves (robot, doors) are taken away. AI safety gate not yet passed; human review required (DR-25).
import numpy as _n, json as _j, sys as _s, os as _o
from scipy.ndimage import label as _lab, distance_transform_edt as _edt
_s.path.insert(0,"/home/claude/e544w"); from lib544 import pts as _P5
_DL=_o.environ.get("DUMP","/tmp/dl_567"); _ON=_o.environ.get("JOINRULE","1")=="1"; _PL=_o.environ.get("PLANT",""); _lo=_n.array([-3.9,-9.2]); _c=.04; _R={}; _G=[None]
def region(g):
    if g in _R: return _R[g]
    M=_j.load(open(f"{_DL}/{g}.json")); A=_n.nan_to_num(_n.load(f"{_DL}/{g}.npy")).astype(float); part=_n.repeat([m["part"] or "?" for m in M["meshes"]],[m["n"] for m in M["meshes"]]); mv=_n.repeat([bool(m["move"]) for m in M["meshes"]],[m["n"] for m in M["meshes"]]); A=A[~mv&~_n.isin(part,["CREW","suit","STEP-Gn"])]; A=A[(A[:,:,1].max(1)>.06)&(A[:,:,1].min(1)<1.6)]
    q=_n.unique(_n.concatenate([_n.rint(_P5(c,.02)*50).astype(_n.int16) for c in _n.array_split(A,max(1,len(A)//3000))]),axis=0)/50.; q=q[(q[:,1]>.06)&(q[:,1]<1.6)]; n=_n.array([196,460]); i=_n.rint((q[:,[0,2]]-_lo)/_c).astype(int); i=i[((i>=0)&(i<n)).all(1)]; o=_n.zeros(n,bool); o[i[:,0],i[:,1]]=True
    if _PL=="cabinet": a=_n.rint((_n.array([-3.3,6.45])-_lo)/_c).astype(int); b=_n.rint((_n.array([3.3,6.85])-_lo)/_c).astype(int); o[a[0]:b[0],a[1]:b[1]]=True   # planted: a cabinet across the cross aisle at the far end
    L,_=_lab(_edt(~o)*_c>=.20,_n.ones((3,3))); s=_n.rint((_n.array([0,0.])-_lo)/_c).astype(int); l0=L[s[0],s[1]]; assert l0,"the aisle itself is not free"; _R[g]=_edt(~(L==l0))*_c<=.10; return _R[g]
def JOIN(g): _G[0]=g; region(g) if _ON else None
_body=body
def body(T,X,h,b):
    ok=_body(T,X,h,b)
    if not _ON: return ok
    X=_n.asarray(X,float); r=_R[_G[0]]; i=_n.clip(_n.rint((X-_lo)/_c).astype(int),0,_n.array(r.shape)-1); return ok&r[i[:,0],i[:,1]]
