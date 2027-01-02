"""E-566 rule 3: can a short woman and a tall man reach what needs a hand, from the floor or from a step of at most 1.2 m? Bodies, steps and arm as in E-563. python3 reach566.py DUMP OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
from scipy.spatial import cKDTree
DL,OUT=sys.argv[1:3]; EV='/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/'; I=json.load(open(EV+'E563/inputs_E563.json')); IN=.0254; BO={k:[q*IN for q in v] for k,v in I['bodies_in']['v'].items()}; RB=dict(zip(BO,I['body_radius_m']['v'])); CL,RA,HS=[I[k]['v'] for k in('clear_m','arm_radius_m','hand_space_m')]
A=np.load(f"{DL}/C1.npy").astype(float); J=json.load(open(f"{DL}/C1.json")); D=json.load(open("digester.json")); mv=np.repeat([bool(m["move"]) or m["part"]=="suit" for m in J["meshes"]],[m["n"] for m in J["meshes"]])
def pts(T,s=.02):
    o=[]
    for t in T:
        L=max(np.linalg.norm(t[i]-t[i-1]) for i in range(3)); n=min(400,max(1,int(np.ceil(L/s)))); u,v=np.meshgrid(np.arange(n+1)/n,np.arange(n+1)/n); k=u+v<=1+1e-9; u,v=u[k],v[k]; o.append(t[0]+u[:,None]*(t[1]-t[0])+v[:,None]*(t[2]-t[0]))
    return np.concatenate(o)
def cloud(c,rad,door):
    lo,hi=A.min(1),A.max(1); k=(hi[:,0]>c[0]-rad)&(lo[:,0]<c[0]+rad)&(hi[:,2]>c[2]-rad)&(lo[:,2]<c[2]+rad)&(hi[:,1]>.03)&~mv; q=D["door"]; P=pts(A[k]); P=P[(abs(P[:,0]-c[0])<rad)&(abs(P[:,2]-c[2])<rad)&(P[:,1]>.03)]; w,h=q["x1"]-q["x0"],q["y1"]-q["y0"]; u,v=[g.ravel() for g in np.meshgrid(np.arange(0,w,.02),np.arange(0,h,.02))]; an=1.30 if door else 0.; return np.concatenate([P,np.stack([q["x0"]+u*np.cos(an),q["y0"]+v,q["z"]-u*np.sin(an)],1)])
T=[("XV-OG-C1",(-1.93,1.64,.925),1),("CV-OG-C1",(-2.0,1.46,.895),1),("FA-C1-01",(-2.17,1.64,.855),1),("SCR-C1, lid",(-2.0,1.25,.90),1),("SCR-C1, inlet on the lid",(-1.90,1.34,.89),1),
("HV-BL-C1",(-1.70,1.52,.85),0),("XV-BL-C1",(-1.68,1.78,.85),0),("RO-C1-03",(-1.755,1.98,.82),0),("lid of the hopper",(-1.59,1.01,1.43),0),("FN-C1-02",(-2.62,1.80,.62),0),("CAT-C1",(-2.59,1.74,.22),0),("SB-C1",(-2.55,1.74,-.05),0),("XV-C1-424",(-2.57,1.90,.45),0),("HV-A-C1-07",(-2.61,2.28,.45),0),("FA-C1-02",(-2.62,2.04,.64),0),("EV-C1-01",(-2.80,1.94,.20),0),("HV-EV-C1-01",(-2.79,2.12,.20),0),("PSV-C1-01",(-2.40,2.795,.84),0),("HV-OG-C1-09",(-2.40,2.86,.82),0),("CV-C1-04",(-2.08,2.785,.83),0),("HV-A-C1-12",(-2.08,2.84,.81),0),
("HV-PG-C1",(-1.84,1.60,-.32),0),("valve of CYL-N2-C1",(-1.84,1.45,-.33),0),("P-RN-C1",(-1.41,1.18,-.355),0),("F-RN-C1, left",(-1.28,1.30,-.35),0),("F-RN-C1, right",(-1.14,1.30,-.35),0),("HV-NS-C1-02",(-1.14,1.66,-.39),0),("HV-NS-C1-06",(-1.058,1.05,-.40),0),("lid of TK-RN-C1",(-2.13,.91,-.065),0),("lid of NIT-C1",(-1.0,1.35,1.60),0),("press, inlet",(-.90,1.14,.60),0),("press, cake end",(-.85,.75,-.45),0),("HV-BR-C1",(-.64,1.20,.65),0),("P-BR-C1",(-.97,.20,.60),0),("P-PR-C1",(-.95,.16,-.05),0),("door of TOX-C1",(-2.50,1.0,.045),0),("ash drawer of TOX-C1",(-2.51,.25,.315),0),
("EIV-C1-01",(2.25,1.92,-1.08),0),("CV-C1-03",(2.20,2.15,-1.15),0),("XV-IN-C1",(2.48,1.98,-1.36),0),("ESS-C1-01",(2.79,1.95,-.66),0),("F-DX-C1, its door",(2.0,.50,-1.1),0),("F-GR-C1",(2.78,2.58,3.21),0),("DMP-C1-02",(2.82,2.32,3.21),0),("PFE-C1-02",(.86,.60,4.40),0),("KIT-CO2-C1",(-.61,.25,-6.57),0),("XV-W-C1",(-1.79,1.60,-7.56),0),("PSV-C1-02, shut-off",(2.89,2.58,-4.50),0)]
STEPS=[(0,0,0)]+[(h,n,I['steps']['v'][w]['run']) for w,hs in(("two treads",2),("four treads",4)) for n,h in enumerate(I['steps']['v'][w]['h'],1) if n==hs or w=="four treads"]; STEPS=[("kneeling",0)]+sorted({(h,n) for h,n,_ in STEPS}); TOP,WID=.28,.40
R={}
for name,t,door in T:
    t=np.array(t); P=cloud(t,1.9,door); K=cKDTree(P); R[name]={}
    for who,(sta,sh,gr) in BO.items():
        arm=gr-sh; r0=RB[who]+CL; best=None; full=(sta,sh)
        for h,n in STEPS[1:]+STEPS[:1]:
            kn=h=="kneeling"; sta,sh=(full[0]-.285*full[0],full[1]-.285*full[0]) if kn else full; r=.30 if kn else r0; h=0. if kn else h   # A2: on the knees the shoulder is a lower leg (28.5% of the height) lower and the body needs a place of 0.6 m
            g=np.arange(-1.1,1.11,.05); X,Z=[q.ravel() for q in np.meshgrid(t[0]+g,t[2]+g)]; ds=np.sqrt((X-t[0])**2+(Z-t[2])**2+(h+sh-t[1])**2); o=np.argsort(ds); o=o[ds[o]<=arm]
            low=max(0.,h); sl=P[(P[:,1]>low+.04)&(P[:,1]<h+sta+.02)]; k2=cKDTree(sl[:,[0,2]]) if len(sl) else None
            if kn: dl,dx=.288*full[0]*(1-np.cos(np.pi/4)),.288*full[0]*np.sin(np.pi/4); hz=np.maximum(0,np.hypot(X-t[0],Z-t[2])-dx); ds=np.sqrt(hz**2+(h+sh-dl-t[1])**2); o=np.argsort(ds); o=o[ds[o]<=arm]   # A3: on the knees people lean forward, trunk at 45 degrees; trunk 28.8% of the height
            for i in o:
                if abs(X[i])>3.4 or k2 is not None and k2.query([X[i],Z[i]])[0]<r: continue
                if n:   # the step itself: top tread under the feet, the others behind it, in one of eight directions
                    ok=False; L=.18*(n-1)+TOP; q=P[P[:,1]<h+.02]-[X[i],0,Z[i]]
                    for a in np.arange(8)*np.pi/4:
                        u=q[:,0]*np.cos(a)+q[:,2]*np.sin(a); v=-q[:,0]*np.sin(a)+q[:,2]*np.cos(a)
                        if not((u>-TOP/2)&(u<L-TOP/2)&(abs(v)<WID/2)).any(): ok=True; break
                    if not ok: continue
                s=np.array([X[i],h+sh,Z[i]]); z_=np.hypot(X[i]-t[0],Z[i]-t[2]); s=s+(np.array([(t[0]-X[i])/max(z_,1e-9)*min(dx,z_),-dl,(t[2]-Z[i])/max(z_,1e-9)*min(dx,z_)]) if kn else 0); l=np.linalg.norm(t-s); m=np.arange(r+.02,max(r+.03,l-HS),.03); q=s+(t-s)/l*m[:,None]
                if l>r+.03+HS and (K.query(q)[0]<RA).any(): continue
                best=dict(step_m="kneels" if kn else h,stands=[round(float(X[i]),2),round(float(Z[i]),2)],reach_m=round(float(l),2),arm_m=round(arm,2)); break
            if best: break
        R[name][who]=best
bad=[k for k,v in R.items() if not all(v.values())]; json.dump(dict(R=R,fails=bad),open(OUT,"w"),indent=1); print(len(R),"places;",len(bad),"fail:",bad); print({k:[v[w] and v[w]["step_m"] for w in BO] for k,v in R.items()})
