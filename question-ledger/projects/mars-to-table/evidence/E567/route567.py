"""E-567: trays and cables of the commons on a 3 cm grid of the 3D model. It proposes; judge567.py decides. python3 route567.py OCC.npy OUT.json [only ID ...]   AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,time,numpy as np
sys.path.insert(0,"/home/claude/e544w"); from route_E544 import Grid
from scipy.ndimage import distance_transform_edt as edt, binary_dilation as dil
from occ567 import LO,HI,C
occ=np.load(sys.argv[1]); OCS=None; P=json.load(open("places_E567.json")); t0=time.time()
OD={"feed":.018,"dc":.0085,"both":.0085,"light":.0075,"signal":.005,"drive":.0055,"ac":.012}; BIG={"INV-GAL-C1":.018,"E-GAL-C1":.009,"HOB-C1":.016,"CO-C1":.014,"TOX-C1":.012,"CS-C1":.010,"PR-C1":.010}
def cell(p): return np.rint((np.array(p,float)-LO)/C).astype(int)
def add(w,r=0.):
    for a,b in zip(w,w[1:]):
        a,b=np.array(a,float),np.array(b,float); m=max(2,int(np.linalg.norm(b-a)/C*1.5)+1); q=a+(b-a)*np.linspace(0,1,m)[:,None]; k=np.arange(-r,r+C/2,C) if r>C/2 else np.array([0.]); z=(q[:,None,None,None]+np.stack(np.meshgrid(k,k,k,indexing="ij"),-1)).reshape(-1,3); i=np.rint((z-LO)/C).astype(int); i=i[((i>=0)&(i<occ.shape)).all(1)]; occ[tuple(i.T)]=True
def box(c,h): a,b=cell(np.array(c)-h),cell(np.array(c)+h); occ[tuple(slice(max(0,i),j+1) for i,j in zip(a,b))]=True
def route(src,dst,R,gap=.010,bend=.12,clear=(),mar=.9,free_ok=False):
    A=np.array(list(src)+list(dst),float); lo=np.maximum(A.min(0)-mar,LO+C); hi=np.minimum(A.max(0)+mar,HI-C); i0,i1=cell(lo),cell(hi)+1; o=occ[tuple(slice(a,b) for a,b in zip(i0,i1))]; l=LO+i0*C
    g=Grid.__new__(Grid); g.lo=l; g.c=C; g.n=np.array(o.shape); g.occ=o.copy(); ax=[l[a]+np.arange(g.n[a])*C for a in range(3)]; g.X=np.meshgrid(*ax,indexing="ij"); g.e=edt(~o)*C; y=g.X[1]
    es=g.e if OCS is None else edt(~OCS[tuple(slice(a,b) for a,b in zip(i0,i1))])*C; g.wall=keep(*g.X)|(np.zeros(o.shape,bool) if free_ok else (y>.0)&(y<2.09)&(es>.13)); g.slow=(g.e>.20).astype(np.float32)*.12   # where people walk a cable stays close to something; free in the air it costs a little more, because it needs a longer hanger
    w,why=g.route([np.array(p,float) for p in src],[np.array(p,float) for p in dst],R,gap,bend,clear=[(np.array(p,float),r) for p,r in clear]); return w,why
import re
AREA=[[float(v) for v in q.split(",")] for q in re.findall(r"\[(-?[\d.]+, *-?[\d.]+, *-?[\d.]+, *-?[\d.]+)\]",re.search(r"C1: \[(\[.*?\])\], SP",open("/home/claude/e502_walk/src/app.js").read())[1])]
def keep(x,y,z):   # the two stairs with the room above them, the aisle of the cellar to 2.03 m, the deck itself but for its openings
    a=(x>.28)&(x<1.02)&(z>-5.55)&(z<-4.45)&(y<2.1); b=(x>-.50)&(x<.28)&(z>2.45)&(z<3.55)&(y<2.1); c=(abs(x)<.50)&(y<-.20)&(y>-2.25); d=(y<2.19)&(y>.04)&(z<.80)&(np.hypot(x+2.537,.80-z)<.75)&(x+2.537>(.80-z)*.268-.035)   # the door of the digester's box opens 75 degrees
    w=np.zeros(x.shape,bool)
    for x0,z0,x1,z1 in AREA: w|=(x>x0-.02)&(x<x1+.02)&(z>z0-.02)&(z<z1+.02)
    e=(x>-2.535)&(x<-1.95)&(y>1.0)&(y<2.85)&(z>0)&(z<.72)   # where somebody stands on the steps before the digester
    return a|b|c|d|e|(w&(y>.04)&(y<2.09)&(abs(z)<7.9))   # where the walkthrough lets people walk
def straight(w,m=.03): return [tuple(float(q) for q in p) for p in w]
def base(w,p):
    a=np.array(along(w,.03)); return int(np.argmin(np.linalg.norm(a-np.array(p),axis=1)))*.03
def along(w,step=.06):
    o=[]
    for a,b in zip(w,w[1:]): a,b=np.array(a,float),np.array(b,float); k=max(1,int(np.linalg.norm(b-a)/step)); o+=[a+(b-a)*t/k for t in range(k+1)]
    return o
TR={"R":dict(w=.24,way=[(1.60,1.93,-7.18),(1.60,3.35,-7.18),(1.60,3.35,-6.0),(2.43,3.35,-6.0),(2.43,3.35,4.69)]),"L":dict(w=.20,way=[(-.80,1.83,-7.03),(-.80,3.05,-7.03),(-.80,3.05,-6.85),(-1.45,3.05,-6.85),(-1.45,3.05,4.35)]),"K":dict(w=.08,way=[(2.95,1.03,4.69),(2.95,.79,4.69),(2.95,.79,.40)])}
HOLES={"DW-C1":(.90,1.31),"BL-C1":(.42,1.91),"WT-C1":(.42,1.97),"AT-C1-433":(3.03,4.83),"AT-C1-434":(-1.70,-.43),"MAG-C1-01":(.65,-5.66)}   # where a cable goes through the deck
BRANCH={"R-thresher":dict(of="R",w=.08,way=[(2.43,3.35,-3.74),(2.70,3.35,-3.74),(2.70,2.36,-3.74)]),"R-inverter":dict(of="R",w=.05,way=[(2.43,3.35,-6.0),(2.43,3.35,-6.60),(2.43,2.12,-6.60),(3.06,2.12,-6.60)]),"R-store":dict(of="R",w=.06,way=[(2.43,3.35,-2.72),(2.64,3.35,-2.72),(2.64,1.95,-2.72)]),"R-dryer":dict(of="R",w=.05,way=[(2.43,3.35,-2.02),(2.54,3.35,-2.02),(2.54,2.56,-2.02)]),"R-mill":dict(of="R",w=.08,way=[(2.43,3.35,-.74),(2.36,3.35,-.74),(2.36,1.86,-.74)]),
"R-lamps":dict(of="R",w=.05,way=[(2.43,3.35,-4.55),(.46,3.35,-4.55),(.46,2.82,-4.55),(.46,2.82,3.45)]),"R-hood":dict(of="R",w=.05,way=[(2.43,3.35,2.44),(2.66,3.35,2.44),(2.66,2.32,2.44)]),"R-kitchen":dict(of="R",w=.06,way=[(2.43,3.35,4.69),(2.80,3.35,4.69),(2.80,1.92,4.69)]),"L-press":dict(of="L",w=.06,way=[(-1.45,3.05,-.455),(-.92,3.05,-.455),(-.92,.95,-.455)]),"L-burner":dict(of="L",w=.06,way=[(-1.45,3.05,-.20),(-2.12,3.05,-.20),(-2.12,3.05,-.30),(-2.12,1.25,-.30)]),"L-box":dict(of="L",w=.06,way=[(-1.45,3.05,1.23),(-1.745,3.05,1.23),(-1.745,2.28,1.23)])}   # A3: channels that go down to the machines, so that cables do not hang free in the air
INNER={"AT-C1-402":(-1.925,2.30,.935),"AT-C1-430":(-1.925,2.14,.935),"AT-C1-431":(-1.925,1.98,.935),"AT-C1-412":(-2.085,1.955,.965),"PT-C1-401":(-1.925,1.82,.935),"XV-OG-C1":(-1.9014,1.655,.925)}
if __name__=="__main__":
    out={"_about":"E-567. AI safety gate not yet passed; human review required (DR-25).","trays":{},"cables":{}}; only=sys.argv[4:] if "only" in sys.argv else None
    for k,t in TR.items(): out["trays"][k]=dict(t); add(t["way"],t["w"]/2-.02)
    if "under" not in sys.argv:
        for k,t in BRANCH.items(): out["trays"][k]=dict(t); add(t["way"],.02)
    UF="under" in sys.argv; deck=None
    if UF:   # everything under the floor: the trays R, L and W lie against the cellar's ceiling, and a cable may come up through the deck beside what it serves
        for k in "RL": out["trays"].pop(k)
        occ[:]=np.load(sys.argv[1]); add(TR["K"]["way"],TR["K"]["w"]/2-.02)
        for k,src,dst,R in (("R",[(x,-.05,-6.9) for x in(1.2,1.5,1.8)],[(x,y,4.9) for x in(1.5,1.7,1.9,2.1) for y in(-.25,-.4)],.07),("L",[(x,-.05,-6.9) for x in(-.9,-1.2,-1.5)],[(x,y,4.3) for x in(-2.0,-2.3,-2.6,-1.8) for y in(-.25,-.4,-.3)],.07),("W",[(x,-.05,-6.9) for x in(-1.9,-2.2,-2.5)],[(x,y,4.3) for x in(-2.0,-2.3,-2.6,-2.9) for y in(-.25,-.4,-.3,-.55)],.05)):
            w,why=route(src,dst,R,clear=[(s_,.15) for s_ in src],free_ok=True,mar=1.0); print("under",k,why,None if w is None else np.round(w,2).tolist())
            if w is not None: out["trays"][k]=dict(w=2*R-.02,way=straight(w)); add(w,R-.02)
        for p in P.values():
            if p["tray"] not in out["trays"] and p["tray"] not in("U","UK"): p["tray"]="R"
        i0,i1=cell((0,-.10,0))[1],cell((0,.02,0))[1]; occ[:,i0:i1+1,:]&=False   # the deck plate lets a cable through anywhere; what stands on it does not
    for id,src,dst,R,cl in (("W",[(-1.2,1.84,-7.08)],[(-2.96,2.95,-5.6)],.045,.12),("U",[(x,-.05,-6.9) for x in(1.0,1.2,1.5,1.8)],[(x,-.18,5.2) for x in(-.13,.15,-.4,.4)],.030,.12),("UK",[(x,-.05,4.69) for x in(2.80,2.95,3.1)],[(.66,-.18,2.10),(.72,-.18,1.9),(.6,-.18,2.1)],.030,.12)):
        if UF and id=="W": continue
        w,why=route(src,dst,R,clear=[(s_,cl) for s_ in src],free_ok=id!="W",mar=1.0); print(id,why,None if w is None else np.round(w,2).tolist(),round(time.time()-t0,1),flush=True)
        if w is not None:
            w=straight(w); w=w+[(-2.96,2.95,4.4)] if id=="W" else w; out["trays"][id]=dict(w=.05,way=w); add(w,.02)
    for p in P.values():
        if p["body"]: box(p["body"],np.array(p["size"])/2)
    for p in P.values():
        if p.get("lead"): add(p["lead"],.004)
    box((2.215,1.85,-.74),(.02,.05,.19))   # kept free for the six plugs on the mill, so that no power cable runs across them
    occ[tuple(slice(a,b+1) for a,b in zip(cell((2.92,1.14,-6.85)),cell((3.14,1.76,-6.35))))]=True; occ[tuple(slice(a,b+1) for a,b in zip(cell((3.0,0,-6.63)),cell((3.06,1.14,-6.57))))]=True   # the inverter on its post, at its new place
    for a,b,y in((2.01,2.51,.9),): occ[tuple(slice(i,j+1) for i,j in zip(cell((a-.02,0,4.55)),cell((b+.02,1.9,4.83))))]=False   # its old place in the kitchen is empty
    for l in json.load(open("lamps_E567.json")).values():
        if l["new"] and l["from"][1]!=1.88: add([l["from"],l["to"]],.06)
    np.save("occ2.npy",occ); OO=occ.copy(); OO[:,:cell((0,.05,0))[1]+1,:]=False; globals()["OCS"]=OO; bad=[]; out["link"]={}
    for id,r,w in(("INV-GAL-C1",.018,[(2.10,1.90,-7.0),(2.10,2.12,-7.0),(3.03,2.12,-7.0),(3.03,2.12,-6.72),(3.03,1.76,-6.72)]),("E-GAL-C1",.009,[(3.03,1.76,-6.48),(3.03,2.12,-6.48),(2.90,2.12,-6.48),(2.90,2.12,-6.575)])): out["link"][id]=dict(r=r,way=w); add(w,0.)
    for id,p in sorted(P.items(),key=lambda q:(-BIG.get(q[0],OD[q[1]["kind"]]),q[0]!="AT-C1-423")):
        if only and id not in only or p["tray"]=="link": continue
        T=out["trays"].get(p["tray"]); G=[t for k,t in out["trays"].items() if k==p["tray"] or t.get("of")==p["tray"]]; R=BIG.get(id,OD[p["kind"]]/2+.0005); e=np.array(p["end"]); g=e+np.array(p["way"])*(.05 if R<.02 else .10); H=[((HOLES[id][0],y,HOLES[id][1]),.045) for y in np.arange(-.19,.05,.03)] if id in HOLES else []
        if T is None: bad.append((id,"no tray")); continue
        AL=[a for k_,t in ((next(k for k,u in out["trays"].items() if u is t),t) for t in G) for a in (along(t["way"],.12) if not t.get("of") else along(t["way"],.12)[-4:] if k_!="R-lamps" else along(t["way"],.12)[20:])]; q=sorted(AL,key=lambda a:abs(a-g).sum())[:10] if "start" not in p else [np.array(p["start"])]; w,why=route(q,[g],R,clear=[(a,.12) for a in q]+[(g,.042 if R<.006 else .065)]+H,mar=.7)
        if w is None: w,why2=route(AL[::2],[g],R,clear=[(a,.12) for a in AL[::2]]+[(g,.042 if R<.006 else .065)]+H,mar=1.2)
        if w is None: bad.append((id,why)); print("  FAIL",id,why,flush=True); continue
        w=straight(w)+[tuple(map(float,e))]; add(w,0.); run,bn=min(((lambda A_,d_:(float(np.min(np.linalg.norm(A_-np.array(w[0]),axis=1))),int(np.argmin(np.linalg.norm(A_-np.array(w[0]),axis=1)))*.03+(0 if not t.get("of") else base(out["trays"][t["of"]]["way"],t["way"][0]))))(np.array(along(t["way"],.03)),0)+(n,) for n,t in enumerate(G)),key=lambda q_:q_[0])[1:]
        out["cables"][id]=dict(r=R,way=w,in_tray=round(run,2),leaves=[k for k,t in out["trays"].items() if t is G[bn]][0],drop=round(float(sum(np.linalg.norm(np.subtract(b,a)) for a,b in zip(w,w[1:]))),2))
    for id,t in INNER.items():
        if id in out["cables"]: a=np.array(P[id]["end"])+[-.05-.03*round((P[id]["end"][1]-2.25)/.07),0,0]+([.03,0,.05] if id=="PT-C1-401" else [0,0,0]); a=np.array(a); w,why=route([a],[t],.003,gap=.014,clear=[(a,.05),(t,.05)],mar=.4,free_ok=True); print("   inside",id,why); (add(w,0.) if w is not None else 0); out["cables"][id]["inner"]=None if w is None else [tuple(map(float,P[id]["end"]))]+straight(w)
    json.dump(out,open(sys.argv[2],"w"),indent=1); print(len(out["cables"]),"ways, not found:",bad,round(time.time()-t0)); print("long drops",sorted([(c["drop"],k) for k,c in out["cables"].items()],reverse=True)[:16])
