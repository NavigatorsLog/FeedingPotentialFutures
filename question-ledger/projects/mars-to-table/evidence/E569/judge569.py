"""E-569 rule 2: every new thing keeps 10 mm from everything that stood there before, and from the other new things it does not belong to. python3 judge569.py OLD_DUMP below.json OUT.json [plant]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,re,numpy as np
from scipy.spatial import cKDTree
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts
import numba as nb
@nb.njit(fastmath=True)
def near(P,T,G):
    """smallest distance from any point to any triangle, exact below G; where"""
    best=9.; bi=0
    for m in range(T.shape[0]):
        a=T[m,0]; b=T[m,1]; c=T[m,2]; l0=min(a[0],b[0],c[0])-G; l1=min(a[1],b[1],c[1])-G; l2=min(a[2],b[2],c[2])-G; h0=max(a[0],b[0],c[0])+G; h1=max(a[1],b[1],c[1])+G; h2=max(a[2],b[2],c[2])+G
        for i in range(P.shape[0]):
            p=P[i]
            if p[0]<l0 or p[0]>h0 or p[1]<l1 or p[1]>h1 or p[2]<l2 or p[2]>h2: continue
            ab=b-a; ac=c-a; ap=p-a; d1=np.dot(ab,ap); d2=np.dot(ac,ap); bp=p-b; d3=np.dot(ab,bp); d4=np.dot(ac,bp); cp=p-c; d5=np.dot(ab,cp); d6=np.dot(ac,cp); vc=d1*d4-d3*d2; vb=d5*d2-d1*d6; va=d3*d6-d5*d4
            if d1<=0 and d2<=0: q=a
            elif d3>=0 and d4<=d3: q=b
            elif d6>=0 and d5<=d6: q=c
            elif vc<=0 and d1>=0 and d3<=0: q=a+ab*(d1/(d1-d3))
            elif vb<=0 and d2>=0 and d6<=0: q=a+ac*(d2/(d2-d6))
            elif va<=0 and (d4-d3)>=0 and (d5-d6)>=0: q=b+(c-b)*((d4-d3)/((d4-d3)+(d5-d6)))
            else:
                e=1/(va+vb+vc) if (va+vb+vc)!=0 else 0.; q=a+ab*(vb*e)+ac*(vc*e)
            e2=p-q; d=np.sqrt(e2[0]**2+e2[1]**2+e2[2]**2)
            if d<best: best=d; bi=i
    return best,bi
D,F,OUT=sys.argv[1:4]; PLANT=len(sys.argv)>4; L=json.load(open(F)); res={}; G=.010
def seg(a,b,r,st=.008):
    a,b=np.array(a,float),np.array(b,float); v=b-a; l=np.linalg.norm(v); 
    if l<1e-6: return np.zeros((0,3))
    v/=l; u=np.cross(v,[1,0,0] if abs(v[0])<.9 else [0,1,0]); u/=np.linalg.norm(u); w=np.cross(v,u); n=max(2,int(l/st)+1); k=max(6,int(6.3*r/st)); t=np.linspace(0,l,n); h=np.linspace(0,2*np.pi,k,endpoint=False)
    return (a+np.outer(t,v))[:,None,:]+r*(np.outer(np.cos(h),u)+np.outer(np.sin(h),w))[None,:,:]
def boxp(c,s,st=.008):
    c,s=np.array(c),np.array(s)/2; o=[]
    for i in range(3):
        j,k=[q for q in range(3) if q!=i]; A,B=np.meshgrid(np.linspace(-s[j],s[j],max(2,int(2*s[j]/st)+1)),np.linspace(-s[k],s[k],max(2,int(2*s[k]/st)+1)))
        for e in(-1,1): p=np.zeros((A.size,3)); p[:,i]=e*s[i]; p[:,j]=A.ravel(); p[:,k]=B.ravel(); o.append(p+c)
    return np.concatenate(o)
def items(R):
    o=[]
    for t,m,r,P,_ in R["tubes"]: rr=.034 if re.match("HW-Gn-0[12]",t) else r; o.append((t,"tube",np.concatenate([seg(a,b,rr).reshape(-1,3) for a,b in zip(P[:-1],P[1:])]),[P[0],P[-1]],rr))
    for t,m,c,s in R["boxes"]: o.append((t,"box",boxp(c,s),[c],max(s)/2))
    for t,m,r,l,c,a in R["cyls"]: e=np.zeros(3); e["xyz".index(a)]=l/2; o.append((t,"cyl",seg(np.array(c)-e,np.array(c)+e,r).reshape(-1,3),[c],max(r,l/2)))
    for p,d,r,q in R["holds"]: o.append(("hold","rod",seg(p,q,.005).reshape(-1,3),[p,q],.03))
    Y=-2.33
    for z0,z1 in((-4.72,-.52),(3.26,6.82)): o.append(("UF deck","box",boxp([0,Y-.01,(z0+z1)/2],[1.10,.02,z1-z0]),[],0))
    for zc,k in((-4,1),(5,-1)):
        zt=zc-k*.44; zf=zt+k*.82
        for i in range(1,9): o.append(("UF stair","box",boxp([0,Y+i*2.33/9,zf-k*.82*i/9],[.60,.02,.15]),[],0))
    for x,z in((-.31,-3.0),(-.31,-2.0),(-.31,4.0),(-.31,6.0)): o.append(("LT lamp","box",boxp([x,-.44,z],[.045,.03,.80]),[],0))
    return o
# what may touch what, and why
OKAY=[("hold","*","ends on what holds it"),("RP-Gn","RK-Gn","arms on the rack posts"),("TK-DB-Gn","SHL-Gn","feet on the shell"),("TK-CW-Gn","SHL-Gn","feet on the shell"),("AT-Gn-1[045]","CBL-Gn","end of its own cable"),("AT-Gn","CBT-Gn","end of its own cable"),("FL-WM","WM-Gn","on its pipe"),("FS-WM","WM-Gn","on its pipe"),("HV-PSV","PSV-Gn","on its pipe"),("HV-PSV","SHL-Gn","its pipe goes through the shell"),("HS-","PNL","on the cabinet"),("TCV","SV-EM","in its pipe"),("CW-G","SV-EM","joins its pipe"),("CO2","SV-W","joins its pipe"),("FS-Gn-3|TS-Gn-3","P-CW-Gn","on its pipe"),("TK-CW|FPV-CW|TK-DB","P-CW-Gn","joins its loop"),("FPV-NS","NS-Gn-04|P-NS-Gn|TK-NS-Gn","from the pipe to its tank"),("FPV-CD|VB-CD","TK-CD-Gn","from the pipe to its tank"),("KIT","PBA","shelf on the stand of the breathing sets"),("AT-Gn-1[45]4","CBT-Gn","on the bar of its plug"),("HW|TSL|HS-Gn-353","SHL-Gn","goes through the floor or the shell"),("FPV-CW-Gn-[AB]2|CYL","HX-Gn","on the cooler"),("XV-CO2","FLR","hangs from the beams"),("LT","FLR","hangs from the beams"),("AT-Gn-109|TSH-Gn-134","A-Gn","on the duct"),("UF deck","SHL-Gn","lies on the shell"),("TK-HL|HW-Gn-03","RP-Gn","joins its loop")]
def okay(t,p): return any(re.match(a,t) and (b=="*" or re.match(b,p)) for a,b,_ in OKAY)
for g in("G1","G2","G3","G4"):
    J=json.load(open(f"{D}/{g}.json")); A=np.load(f"{D}/{g}.npy",mmap_mode="r"); T=np.nan_to_num(np.asarray(A,np.float32)); part=np.repeat([m["part"] or "?" for m in J["meshes"]],[m["n"] for m in J["meshes"]]); k=~np.isin(part,["CREW","suit"]); T,part=T[k],part[k]
    J2=json.load(open(f"/tmp/dl_569/{g}.json")); A2=np.nan_to_num(np.asarray(np.load(f"/tmp/dl_569/{g}.npy",mmap_mode="r"),np.float32)); p2=np.repeat([m["part"] or "?" for m in J2["meshes"]],[m["n"] for m in J2["meshes"]]); k2=np.isin(p2,["FLR","TK-TM-Gn"]); k=~np.isin(part,["FLR","TK-TM-Gn"]); T=np.concatenate([T[k],A2[k2]]); part=np.concatenate([part[k],p2[k2]])   # floor and water panels as they are now
    lo,hi=T.min(1),T.max(1); cut=[]
    I=items(L[g]); bad=[]; n=0
    if PLANT: I.append(("PLANTED tank in the pump","box",boxp([1.0,-1.30,-.2],[.2,.2,.2]),[],0))
    trees=[cKDTree(i[2]) for i in I]; B=[(i[2].min(0),i[2].max(0)) for i in I]
    for (t,kind,P,E,r),(a,b) in zip(I,B):
        n+=1; q=((lo<b+.03)&(hi>a-.03)).all(1)
        if not q.any(): continue
        for p in set(part[q].tolist()):
            if okay(t,p) or p=="TK-TM-Gn" and t.startswith("UF"): continue
            if p=="SV-W" and t.startswith("CO2") or p in("SV-EM","CLP-Gn") and re.match("CW-G|CO2",t) and False: continue
            d,w=near(P.astype(float),T[q&(part==p)].astype(float),.012)
            if d<G: bad.append([t,kind,p,round(float(d),4),[round(float(v),3) for v in P[w]]])
    # new against new: only things that do not belong together
    fam=lambda t:"HW" if re.match("HW|RP|TK-HL",t) else "DB" if re.match("TK-DB|VO-DB|FPV-CW-Gn-.1",t) else "CWT" if re.match("TK-CW|TK-CT|PSV-Gn-3|CW-Gn-2|LS-",t) else "CO2" if re.search("CO2|FCV",t) and "KIT" not in t else "EM" if re.match("TCV|CW-G[1-4]",t) else "NB" if re.match("CYL|PCV|FPV-CW-Gn-.2",t) else "PF" if re.match("FPV-NS|FPV-CD|VB",t) else "HS353" if t=="HS-Gn-353" else "HV" if t.startswith("HV") else "hold" if t=="hold" else "WM" if "WM" in t else t
    for i in range(len(I)):
        for j in range(i+1,len(I)):
            if fam(I[i][0])==fam(I[j][0]) or "hold" in(I[i][0],I[j][0]) or I[i][0][:2]==I[j][0][:2]=="UF": continue
            if (B[i][0]>B[j][1]+.011).any() or (B[j][0]>B[i][1]+.011).any(): continue
            d=trees[i].query(I[j][2])[0].min()
            if d<G: bad.append([I[i][0],"new",I[j][0],round(float(d),4),[round(float(v),3) for v in I[j][2][trees[i].query(I[j][2])[0].argmin()]]])
    res[g]=dict(things=n,closer_than_10_mm=bad); print(g,n,"things,",len(bad),"closer than 10 mm"); [print("  ",x) for x in bad[:40]]
json.dump(res,open(OUT,"w"),indent=1)
