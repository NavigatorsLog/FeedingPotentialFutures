"""E-567 rule 10: can a short woman and a tall man reach every plug, sensor, socket and lamp, from the floor, on the knees or from a step of at most 1.2 m, and bring a pole to what hangs higher? Rules, bodies, steps and arm of E-566 (reach566.py), written new so that it is fast, with one thing more (A4): the place to stand must be joined to the aisle by free floor 0.40 m wide, so nobody stands inside a cabinet. python3 reach567.py DUMP OUT.json [only ID ...] [old566 : the 48 places of E-566]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,re,numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import label,distance_transform_edt as edt
sys.path.insert(0,"/home/claude/e544w"); from lib544 import pts as P5
DL,OUT=sys.argv[1:3]; EV="/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/"; I=json.load(open(EV+"E563/inputs_E563.json")); IN=.0254; BO={k:[q*IN for q in v] for k,v in I["bodies_in"]["v"].items()}; RB=dict(zip(BO,I["body_radius_m"]["v"])); CL,RA,HS=[I[k]["v"] for k in("clear_m","arm_radius_m","hand_space_m")]
st=[(h,n) for w,hs in(("two treads",2),("four treads",4)) for n,h in enumerate(I["steps"]["v"][w]["h"],1) if n==hs or w=="four treads"]; STEPS=["kneel",(0,0)]+sorted(set(st)); TOP,WID=.28,.40
J=json.load(open(f"{DL}/C1.json")); A=np.load(f"{DL}/C1.npy").astype(float); part=np.repeat([m["part"] or "?" for m in J["meshes"]],[m["n"] for m in J["meshes"]]); mv=np.repeat([bool(m["move"]) or m["part"] in("suit","CREW") for m in J["meshes"]],[m["n"] for m in J["meshes"]]); A=A[~mv]; part=part[~mv]; A=np.nan_to_num(A)
def pts(t):   # points at most 20 mm apart, rounded to 5 mm, one a place (saves memory)
    o=[np.unique(np.rint(P5(c,.02)*200).astype(np.int16),axis=0) for c in np.array_split(t,max(1,len(t)//3000)) if len(c)]; return np.unique(np.concatenate(o),axis=0).astype(np.float32)/200 if o else np.zeros((0,3),np.float32)
front=(part=="WT-C1")&(A[:,:,0].min(1)>2.82)&(A[:,:,0].max(1)<2.905)&(A[:,:,1].max(1)<.86)&(A[:,:,1].min(1)>.05)   # A4: the doors of the cupboards, open when a hand is in there
A=A[~front]; A=A[(A[:,:,1].min(1)<4.2)&(abs(A[:,:,0]).min(1)<3.6)&(A[:,:,1].max(1)>-2.4)]; ALL=pts(A); ALL=ALL[(abs(ALL[:,0])<3.9)&(ALL[:,1]<4.6)&(ALL[:,1]>-2.5)]; print(len(ALL),'points',flush=True)
DOOR=json.load(open("/home/claude/e566w/digester.json"))["door"]
def door_pts(open_):
    q=DOOR; w,h=q["x1"]-q["x0"],q["y1"]-q["y0"]; u,v=[g.ravel() for g in np.meshgrid(np.arange(0,w,.02),np.arange(0,h,.02))]; an=1.30 if open_ else 0.; return np.stack([q["x0"]+u*np.cos(an),q["y0"]+v,q["z"]-u*np.sin(an)],1)
REG={}
def region(base,seed):
    if base in REG: return REG[base]
    q=ALL[(ALL[:,1]>base+.06)&(ALL[:,1]<base+1.60)]; c=.04; n=np.array([190,410]); i=np.rint((q[:,[0,2]]-[-3.8,-8.2])/c).astype(int); i=i[((i>=0)&(i<n)).all(1)]; o=np.zeros(n,bool); o[i[:,0],i[:,1]]=True; f=edt(~o)*c>=.20; L,_=label(f,np.ones((3,3))); s=np.rint((np.array(seed)-[-3.8,-8.2])/c).astype(int); ok=L==L[s[0],s[1]]; ok=edt(~ok)*c<=.10; REG[base]=(ok,c); return REG[base]
def inreg(R,x,z): ok,c=R; i=np.rint((x+3.8)/c).astype(int); k=np.rint((z+8.2)/c).astype(int); g=(i>=0)&(k>=0)&(i<ok.shape[0])&(k<ok.shape[1]); r=np.zeros(len(x),bool); r[g]=ok[i[g],k[g]]; return r
def look(t,who,base,cloud,K,R):
    sta0,sh0,gr=BO[who]; arm=gr-sh0+EX; r0=RB[who]+CL; g=np.arange(-1.1,1.11,.05)
    for S in STEPS[1:]+STEPS[:1]:
        kn=S=="kneel"; h,n=(0.,0) if kn else S; sta,sh=(sta0*.715,sh0-.285*sta0) if kn else (sta0,sh0); r=.30 if kn else r0; X,Z=[q.ravel() for q in np.meshgrid(t[0]+g,t[2]+g)]; y0=base+h
        hz=np.hypot(X-t[0],Z-t[2]); dl,dx=(.288*sta0*(1-np.cos(np.pi/4)),.288*sta0*np.sin(np.pi/4)) if kn else (0.,0.); d=np.sqrt(np.maximum(0,hz-dx)**2+(y0+sh-dl-t[1])**2); k=(d<=arm)&(abs(X)<=3.4)&inreg(R,X,Z); X,Z,d,hz=X[k],Z[k],d[k],hz[k]
        if not len(X): continue
        sl=cloud[(cloud[:,1]>base+max(0.,h)+.04)&(cloud[:,1]<y0+sta+.02)]
        if len(sl): k=cKDTree(sl[:,[0,2]]).query(np.c_[X,Z])[0]>=r; X,Z,d,hz=X[k],Z[k],d[k],hz[k]
        o=np.argsort(d); low=cloud[cloud[:,1]<y0+.02]
        for i in o:
            if n:
                L=.18*(n-1)+TOP; q=low[:,[0,2]]-[X[i],Z[i]]; q=q[(abs(q)<1.2).all(1)]; ok=False
                for a in np.arange(8)*np.pi/4:
                    u=q[:,0]*np.cos(a)+q[:,1]*np.sin(a); v=-q[:,0]*np.sin(a)+q[:,1]*np.cos(a)
                    if not((u>-TOP/2)&(u<L-TOP/2)&(abs(v)<WID/2)).any(): ok=True; break
                if not ok: continue
            m0=min(dx,hz[i]); s=np.array([X[i]+(t[0]-X[i])/max(hz[i],1e-9)*m0,y0+sh-dl,Z[i]+(t[2]-Z[i])/max(hz[i],1e-9)*m0]); l=np.linalg.norm(t-s)
            if kn and m0>0:   # A4: the trunk that leans forward must not go through anything either
                hip=np.array([X[i],y0+sh0-.573*sta0,Z[i]]); f=np.arange(.35,1.01,.08)
                if (K.query(hip+(s-hip)*f[:,None])[0]<.10).any(): continue
            if l>r+.03+HS:
                m=np.arange(r+.02,max(r+.03,l-HS),.03); q=s+(t-s)/l*m[:,None]
                if (K.query(q)[0]<RA).any(): continue
            return dict(step_m="kneels" if kn else h,stands=[round(float(X[i]),2),round(float(Z[i]),2)],reach_m=round(float(l),2),arm_m=round(arm,2))
    return None
def pole(t,cloud,K,R,base):
    t=np.array(t,float); sl=cKDTree(cloud[(cloud[:,1]>base+.04)&(cloud[:,1]<base+1.95)][:,[0,2]])
    for an in np.radians(range(0,31,5)):
        for az in np.radians(range(0,360,15)):
            hnd=t-np.array([np.cos(az)*np.tan(an),1,np.sin(az)*np.tan(an)])*(t[1]-base-1.25); L=np.linalg.norm(t-hnd); m=np.arange(0,L-.06,.03); q=hnd+(t-hnd)/L*m[:,None]
            if (K.query(q)[0]<np.where(m>L-.34,.055,.023)).any(): continue
            a=np.radians(range(0,360,30)); X,Z=hnd[0]+.36*np.cos(a),hnd[2]+.36*np.sin(a); k=inreg(R,X,Z)&(sl.query(np.c_[X,Z])[0]>=.28)
            if k.any(): i=int(np.argmax(k)); return dict(way="pole",angle=round(float(np.degrees(an))),hands=[round(float(x),2) for x in hnd],stands=[round(float(X[i]),2),round(float(Z[i]),2)])
    return None
EX=0.
if __name__=="__main__":
    T=[]
    if "old566" in sys.argv:
        src=open("/home/claude/e566w/reach566.py").read(); T=[(n,np.array(t,float),bool(d),False) for n,t,d in eval("["+re.search(r"T=\[(.*?)\]\nSTEPS",src,re.S)[1]+"]")]
        if "moved" in sys.argv: T=[(n,np.array({"KIT-CO2-C1":(-1.90,.25,-6.80),"ESS-C1-01":(2.54,1.95,-.66)}.get(n,t),float),d,q) for n,t,d,q in T]   # the two parts that E-567 moved
    else:
        for id,p in json.load(open("places_E567.json")).items():
            t=np.array(p["end"])+.02*np.array(p["way"]); t=np.array(p["plug"]) if p.get("plug") else t
            if t[1]>3.3 and p["body"]: T.append((id+" head",np.array(p["body"])-[0,.05,0],False,True)); continue
            T.append((id,t,False,False))
            if p["inside"]=="EN-C1-03": b=p["body"] or [-1.90,1.64,.90]; T.append((id+" in the box",np.array([b[0],b[1],b[2]-.04]),True,False))
        T+=[(n,np.array(t),False,False) for n,t in(("INV-GAL-C1, its front",(2.90,1.45,-6.60)),("PNL-C1, breakers",(1.42,1.40,-6.90)),("PNL-C1, left box",(-1.0,1.5,-6.96)),("KIT-CO2-C1",(-1.90,.25,-6.80)),("PBA, the far set",(-2.20,1.24,-6.89)),("PNL-GAL-C1, breakers",(2.98,1.45,4.57)))]
    if "escl" in sys.argv: T=[("escape lamp at the breathing sets, left",np.array((-1.05,2.37,-6.33)),False,False),("escape lamp at the breathing sets, right",np.array((-.72,2.37,-6.33)),False,False)]   # A6
    if "only" in sys.argv: T=[t for t in T if t[0] in sys.argv]
    if "part" in sys.argv: k=sys.argv.index("part"); T=T[int(sys.argv[k+1])::int(sys.argv[k+2])]
    Rr={}
    for id,t,dr,pl in T:
        base=-2.25 if t[1]<-.03 else 0.; R=region(base,(0.,1.0) if base==0 else (0.,-2.0)); c=ALL[(abs(ALL[:,0]-t[0])<2.4)&(abs(ALL[:,2]-t[2])<2.4)&(ALL[:,1]>base+.03)]; c=np.concatenate([c,door_pts(dr)]) if base==0 else c[c[:,1]<.2]; K=cKDTree(c); Rr[id]={w:(pole(t,c,K,R,base) if pl else look(t,w,base,c,K,R)) for w in BO}
    if "miss" in sys.argv:
        for id,t,dr,pl in T:
            base=-2.25 if t[1]<-.03 else 0.; R=region(base,(0.,1.0) if base==0 else (0.,-2.0)); c=ALL[(abs(ALL[:,0]-t[0])<2.4)&(abs(ALL[:,2]-t[2])<2.4)&(ALL[:,1]>base+.03)]; K=cKDTree(c)
            for w in BO:
                if Rr[id][w] is None:
                    for EX in(.05,.10,.15,.20,.30,.45):
                        r=look(t,w,base,c,K,R)
                        if r: print("  short by at most",EX,id,w,np.round(t,2),r); break
                    else: print("  nothing within 0.45 m more",id,w,np.round(t,2))
    bad=[(k,w) for k,r in Rr.items() for w,b in r.items() if b is None]; json.dump(dict(_about="E-567 rule 10. AI safety gate not yet passed; human review required (DR-25).",targets=len(Rr),out_of_reach=bad,how=Rr),open(OUT,"w"),indent=0); from collections import Counter
    print(len(Rr),"places; out of reach:",len(bad),[f"{a} ({b.split()[0]})" for a,b in bad]); print(Counter(str(b.get("step_m",b.get("way"))) for r in Rr.values() for b in r.values() if b))
