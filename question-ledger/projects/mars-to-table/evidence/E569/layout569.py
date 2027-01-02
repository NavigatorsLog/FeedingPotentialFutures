"""E-569: where the things of group 1 go, and how their pipes run. python3 layout569.py below.json [G1 ...]   All lengths in m, frame of the room. AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
from route569 import Room
S=json.load(open("/home/claude/e569w/src_before/services.json")); OUT={}; NOTE=[]
def svc(g,name): return next([tuple(v/1000 for v in p) for p in e[5]] for e in S[g] if e[0]==name)
def cut(P,z0,z1):
    """take the piece between z0 and z1 out of the long straight run of a line; returns before, after, the two open ends"""
    for i in range(len(P)-1):
        a,b=P[i],P[i+1]
        if a[0]==b[0] and a[1]==b[1] and min(a[2],b[2])<z0 and max(a[2],b[2])>z1: p,q=(a[0],a[1],z0),(a[0],a[1],z1); return P[:i+1]+[p],[q]+P[i+1:],p,q
    raise SystemExit("no run")
def build(g):
    R=Room(g); T=[]; B=[]; Y=[]; W={}; big=g in("G3","G4"); side=1 if g in("G1","G3") else -1
    def box(t,m,c,s,solid=1): B.append([t,m,[round(v,4) for v in c],[round(v,4) for v in s]]); c,s=np.array(c),np.array(s)/2; cl=R.clear(c-s,c+s) if solid else 9; solid and R.box(c-s,c+s); solid and cl<.012 and NOTE.append((g,t,"box",round(cl,3),[round(float(v),2) for v in c]))
    def cyl(t,m,r,l,c,ax="y",solid=1):
        s=np.full(3,r*.93); s["xyz".index(ax)]=l/2; c=np.array(c,float); cl=R.clear(c-s,c+s) if solid else 9; Y.append([t,m,r,l,[round(float(v),4) for v in c],ax]); solid and R.box(c-s,c+s); solid and cl<.012 and NOTE.append((g,t,"cyl",round(cl,3),[round(float(v),2) for v in c]))
    Q=[]
    def tube(*a,**k): Q.append((a,k))
    def lay(t,m,r,a,b,bend=.05,**k):
        a,b=[tuple(float(round(round(v/.02)*.02,3)) for v in p) for p in(a,b)]; P=R.route(a,b,k.pop("clear_r",r),**k)
        if P is None: NOTE.append((g,t,"NO WAY",a,b)); return None
        T.append([t,m,r,[list(map(float,p)) for p in P],bend]); return P
    def line(t,m,r,P,bend=.04): T.append([t,m,r,[list(map(float,p)) for p in P],bend]); R.add(P,r)
    # people keep: the lane under the floor, the space over the drip pan, the stairs, everything people and robots use above the floor
    for a,b in(((-.56,-2.36,-4.72),(.60,-.43,-.50)),((-.56,-2.36,3.26),(.60,-.43,6.82)),((-.02,-1.62,-.48),(.58,-.72,.55)),((.14,-1.62,.70),(.60,-.72,3.24))): R.shut(a,b)
    for a,b in(((-1.72,-.02,-8.4),(1.72,2.1,-6.2)),((-3.2,-.02,-6.98),(3.2,2.1,-6.33)),((-2.72,-.02,-6.9),(-1.70,2.9,6.9)),((1.70,-.02,-6.9),(2.72,2.9,6.9)),((-.5,-.02,-6.9),(.5,2.8,6.9)),((-3.2,-.02,-1.25),(3.2,4.9,1.25)),((-3.2,-.02,6.40),(3.2,2.05,6.99))): R.shut(a,b)
    # ---- draining without power: two open tanks beside the lane, behind the posts
    lz=.62 if big else .40
    for k,z in(("A",-1.80),("B",-2.55)):
        box(f"TK-DB-Gn-{k}","teal",(1.45,-1.365,z),(.62,.66,lz)); [box(f"TK-DB-Gn-{k}","alu",(1.45+sx*.27,(-1.70+y0)/2,z+sz*(lz/2-.09)),(.035,-1.70-y0,.035),0) for sx in(-1,1) for sz in(-1,1) for y0 in(1.275-np.sqrt(3.695**2-(1.45+sx*.27+.02)**2),)]
    for k,z,yv in(("A",.08,-1.38),("B",.20,-1.47)):
        cyl(f"FPV-CW-Gn-{k}1","amber",.030,.10,(.78,yv,z),"x"); W[f"FPV-CW-Gn-{k}1"]=(.78,yv+.03,z)
    line("TK-DB-Gn-A","teal",.0127,[(1.00,-1.30,.28),(1.00,-1.38,.28)]); tube("TK-DB-Gn-A","teal",.0127,(1.00,-1.38,.28),(.84,-1.38,.08),.02); line("TK-DB-Gn-B","teal",.0127,[(1.40,-1.30,.24),(1.40,-1.42,.24)]); tube("TK-DB-Gn-B","teal",.0127,(1.40,-1.42,.24),(.84,-1.48,.20),.02,gap=.022)
    tube("TK-DB-Gn-A","teal",.0127,(.72,-1.38,.08),(1.60,-1.14,-1.80+lz/2)); tube("TK-DB-Gn-B","teal",.0127,(.72,-1.48,.20),(1.60,-1.04,-2.55))
    for k,z in(("A",-1.80),("B",-2.55)): line(f"TK-DB-Gn-{k}","teal",.010,[(1.14,-1.64,z),(.84,-1.64,z)]); cyl(f"TK-DB-Gn-{k}","steel",.020,.06,(.82,-1.64,z),"x"); box(f"TK-DB-Gn-{k}","yellow",(.82,-1.60,z),(.07,.008,.018),0); W[f"TK-DB-Gn-{k}"]=(.80,-1.60,z)
    # its gas leaves under the floor, far from the lane
    box("VO-DB-Gn-A","yellow",(2.55,-.80,-3.42),(.07,.05,.07)); box("VO-DB-Gn-B","yellow",(2.55,-.80,-3.60),(.07,.05,.07)); tube("VO-DB-Gn-A","alu",.0127,(1.35,-1.03,-1.80),(2.515,-.80,-3.42)); tube("VO-DB-Gn-B","alu",.0127,(1.35,-1.03,-2.55),(2.515,-.80,-3.60))
    # nitrogen bottles at the sides of the cooler, where hands get to them; the gas enters at the top of the coil
    for s,k in((1,"A"),(-1,"B")):
        cyl(f"CYL-N2-Gn-{k}","steel",.055,.42,(s*1.58,.62,7.15)); cyl(f"PCV-CW-Gn-{k}","steel",.022,.07,(s*1.58,.865,7.15),"y",0); box(f"FPV-CW-Gn-{k}2","amber",(s*1.235,1.86,7.13),(.05,.07,.06)); tube(f"CYL-N2-Gn-{k}","steel",.004,(s*1.58,.90,7.15),(s*1.245,1.825,7.13),.02)
        W[f"CYL-N2-Gn-{k}"]=(s*1.58,.84,7.12); W[f"FPV-CW-Gn-{k}2"]=(s*1.25,1.86,7.10)
    W.update({"TK-CW-Gn-A":(.67,-1.20,-1.16),"TK-CW-Gn-B":(.67,-1.20,-1.44),"PSV-Gn-306":(.75,-1.02,-1.16),"PSV-Gn-316":(.75,-1.02,-1.44),"TK-CT-Gn":(.65,-1.80,-1.30),"LS-Gn-305":(.64,-1.34,-1.16),"LS-Gn-315":(.64,-1.34,-1.44),"FPV-NS-Gn":(-.30,-1.0,.92),"FPV-CD-Gn":(.17,-.80,2.78),"VB-CD-Gn":(.17,-.455,2.78)})
    # ---- small tanks of the two cooling loops, in one stand beside the lane
    for k,z in(("A",-1.16),("B",-1.44)): cyl(f"TK-CW-Gn-{k}","teal",.10,.40,(.77,-1.28,z)); cyl(f"PSV-Gn-3{'0' if k=='A' else '1'}6","orange",.018,.06,(.77,-1.035,z),"y",0); box(f"LS-Gn-3{'0' if k=='A' else '1'}5","white",(.77,-1.40,z-.0) if 0 else (.655,-1.34,z),(.03,.06,.05),0)
    cyl("TK-CT-Gn","steel",.13,.36,(.78,-1.86,-1.30))
    for x in(.645,.905):
        for z in(-1.02,-1.58): y0=1.275-np.sqrt(3.695**2-(x+.02)**2); box("TK-CW-Gn-A","alu",(x,(-1.08+y0)/2,z),(.03,-1.08-y0,.03),0); R.box((x-.02,y0,z-.02),(x+.02,-1.07,z+.02))
    for y in(-1.50,-2.07): box("TK-CW-Gn-A","alu",(.775,y,-1.30),(.29,.02,.59),0)
    line("TK-CW-Gn-A","teal",.008,[(.77,-1.48,-1.16),(.77,-1.56,-1.16)]); line("TK-CW-Gn-B","teal",.008,[(.77,-1.48,-1.44),(.77,-1.56,-1.44)])
    tube("TK-CW-Gn-A","teal",.008,(.77,-1.56,-1.16),(1.72,-1.34,.34)); tube("TK-CW-Gn-B","teal",.008,(.77,-1.56,-1.44),(1.78,-1.14,.24))
    tube("CW-Gn-23","steel",.008,(.77,-1.00,-1.16),(.84,-1.68,-1.22),.03,gap=.02); tube("CW-Gn-24","steel",.008,(.77,-1.00,-1.44),(.84,-1.68,-1.39),.03,gap=.02)
    for t,c in {}.items(): r=.0416 if big else .032; box(t,"white",(c[0],c[1]+r+.022,c[2]),(.05,.04,.05),0); W[t]=(c[0],c[1]+r+.03,c[2])
    r=.0416 if big else .032   # the four switches sit on the pipes under the right robot lane, where no water panel hangs: one lifts the plate
    for t,x in {"TS-Gn-308":2.235,"FS-Gn-307":2.33,"TS-Gn-318":2.425,"FS-Gn-317":2.52}.items(): z=5.0 if x<2.4 else 5.12; box(t,"white",(x,-.275+r+.022,z),(.05,.04,.05),0); W[t]=(x,-.275+r+.045,z)
    # ---- the emergency loop's valve where a hand gets to it
    P=svc(g,f"CW-{g}-14")
    if side>0: x,y=(.66,-.77) if g=="G1" else (.70,-.61); cyl("TCV-Gn-321","steel",.042,.11,(x,y,-2.05),"z",0); box("TCV-Gn-321","dark",(x,y-.085,-2.05),(.07,.08,.08),0); W["TCV-Gn-321"]=(x,y-.06,-2.05)
    else:
        a,b,p,q=cut(P,-2.36,-1.64); yr=-1.22; cyl("TCV-Gn-321","steel",.042,.11,(-.72,yr,-2.0),"z",0); box("TCV-Gn-321","dark",(-.72,yr-.085,-2.0),(.07,.08,.08),0); line(f"CW-{g}-14","purple",.0257,[(-.72,yr,-2.22),(-.72,yr,-1.78)]); tube(f"CW-{g}-14","purple",.0257,p,(-.72,yr,-2.22)); tube(f"CW-{g}-14","purple",.0257,(-.72,yr,-1.78),q); OUT.setdefault("cut",{}).setdefault(g,{})[f"CW-{g}-14"]=[a,b]; W["TCV-Gn-321"]=(-.72,yr-.06,-2.0)
    # ---- CO2: the five valves in one row beside the lane
    P=svc(g,f"CO2-{g}-01"); a,b,p,q=cut(P,-3.40,-2.60); X,yr=(.765 if side>0 else -.72),-1.16; zs=dict(zip(("V-CO2-Gn","XV-CO2-Gn","FCV-Gn-106","RO-CO2-Gn","CV-CO2-Gn"),(-3.28,-3.14,-3.00,-2.86,-2.72)))
    line("CO2-Gn-01","yellow",.0063,[(X,yr,-3.36),(X,yr,-2.62)]); tube("CO2-Gn-01","yellow",.0063,p,(X,yr,-3.36)); tube("CO2-Gn-01","yellow",.0063,(X,yr,-2.62),q); OUT.setdefault("cut",{}).setdefault(g,{})[f"CO2-{g}-01"]=[a,b]
    for t,z in zs.items(): cyl(t,"steel",.018,.055,(X,yr,z),"z",0); W[t]=(X,yr+.03,z)
    box("V-CO2-Gn","yellow",(X,yr+.045,zs["V-CO2-Gn"]+.03),(.018,.008,.08),0); box("XV-CO2-Gn","dark",(X,yr+.055,zs["XV-CO2-Gn"]),(.05,.07,.05),0); box("FCV-Gn-106","white",(X,yr+.060,zs["FCV-Gn-106"]),(.05,.08,.07),0); box("XV-CO2-Gn","alu",(X,yr-.030,-3.0),(.05,.006,1.04),0); [cyl("XV-CO2-Gn","alu",.006,-.15-yr+.030,(X,(-.15+yr-.030)/2,z),"y",0) for z in(-3.5,-2.5)]
    # ---- plant food and condensate lines that empty themselves in a freeze
    cyl("FPV-NS-Gn","amber",.028,.08,(-.33,-.98,.92),"x"); line("FPV-NS-Gn","green",.008,[(-.45,-.98,.92),(-.37,-.98,.92)]); tube("FPV-NS-Gn","green",.008,(-.29,-1.00,.92),(-.36,-.90,1.44),.03)
    line("FPV-CD-Gn","blue",.006,[(.06,-.50,2.78),(.15,-.50,2.78),(.15,-1.22,2.78),(.06,-1.22,2.78)],.02); box("FPV-CD-Gn","amber",(.15,-.80,2.78),(.045,.07,.05),0); box("VB-CD-Gn","white",(.15,-.462,2.78),(.04,.045,.04),0)
    # ---- air and fire
    for t,c in {"AT-Gn-144":(2.985,1.535,-1.341),"AT-Gn-154":(2.985,1.475,-1.341),"AT-Gn-362":(-2.19,-.535,-3.81),"AT-Gn-109":(.18,2.28,7.03),"TSH-Gn-134":(-.18,2.28,7.03)}.items(): cyl(t,"white",.028,.045,c,"z" if t[-3:] in("109","134") else "y",0); W[t]=c
    for t,z in(("FS-WM-Gn",-7.20),("FL-WM-Gn",-7.00)): cyl(t,"red",.024,.07,(-side*1.14,2.83,z),"z",0); W[t]=(-side*1.14,2.80,z)
    for s,t in((-1,"HV-PSV-Gn-02"),(1,"HV-PSV-Gn-03")): cyl(t,"steel",.055,.16,(s*.85,4.80,0),"y",0); cyl(t,"steel",.060,.02,(s*.85,4.71,0),"y",0); box(t,"yellow",(s*.85,4.80,-.095),(.016,.016,.09),0); box(t,"yellow",(s*.85,4.755,-.145),(.05,.006,.05),0); W[t]=(s*.85,4.74,-.145)
    box("HS-Gn-361","red",(-.84,1.10,-7.405),(.10,.10,.035),0); cyl("HS-Gn-361","yellow",.028,.03,(-.84,1.10,-7.375),"z",0); W["HS-Gn-361"]=(-.84,1.10,-7.36)
    box("HS-Gn-353","yellow",(-1.16,1.13,-7.405),(.12,.16,.03),0); box("HS-Gn-353","red",(-1.16,1.08,-7.355),(.13,.025,.025),0); [box("HS-Gn-353","steel",(-1.16+s*.05,1.10,-7.375),(.010,.012,.05),0) for s in(-1,1)]; W["HS-Gn-353"]=(-1.16,1.08,-7.34)
    box("KIT-CO2-Gn","orange",(-2.95,.90,-7.14),(.30,.24,.24)); box("KIT-CO2-Gn","alu",(-2.92,.772,-7.19),(.38,.012,.30),0); box("KIT-CO2-Gn","alu",(-2.76,.70,-7.34),(.05,.14,.012),0); W["KIT-CO2-Gn"]=(-2.95,.90,-7.0)
    # ---- the heater without power: two warm panels behind the wall racks, their glycol, the pull handle and the thermostat
    for s in(-1,1): box("RP-Gn","warm",(s*3.48,.73,-1.36),(.03,.72,11.0)); [box("RP-Gn","alu",(s*3.402,y,z+.035),(.146,.012,.03),0) for z in(-6.2,-5,-3.8,-2.6,-1.4,1.4,2.6,3.8) for y in(.46,1.0)]
    return R,T,B,Y,W,box,cyl,tube,line,lay,Q
NAMES={}
OKAY={"FLR","RK-Gn","RKU-Gn","SHL-Gn","HX-Gn","PNL-Gn","PNL-HV-Gn","TEL-Gn","A-Gn"}
def names(g):
    from scipy.spatial import cKDTree
    import os; os.environ["SKIP"]="CREW,suit"; import reach_low as q
    P,N=q.cloud("/tmp/dl_568",g); return cKDTree(P),N
def hold(R,g,T):
    """a clip and a rod to the floor beams, posts, racks or shell for every pipe: at most 2.0 m apart, 1.1 m for tubes under 12 mm"""
    from route569 import ix,C
    tree,N=names(g); H=[]; L=[]
    for t,m,r,P,_ in T:
        gap=2.0 if r>=.012 else 1.5; P=[np.array(p) for p in P]; S=[]; s0=0.
        for a,b in zip(P[:-1],P[1:]):
            l=np.linalg.norm(b-a); d=(b-a)/max(l,1e-9); n=max(1,int(l/.04)); S+=[(s0+l*i/n,a+(b-a)*i/n,d) for i in range(n+1)]; s0+=l
        if s0<gap*.75: continue
        cand=[]
        for s,p,d in S:
            best=None
            for u in np.vstack([np.eye(3),-np.eye(3)]):
                if abs(u@d)>.3: continue
                for k in np.arange(r+.05,1.60,.02):
                    q=p+u*k; i=ix(q)
                    if (i<0).any() or (i>=np.array(R.o.shape)).any(): break
                    if R.o[tuple(i)]:
                        e,j=tree.query(q); 
                        if e<.035 and N[j] in OKAY and k<1.5 and (best is None or k<best[0]): best=(k,u,N[j])
                        break
            if best: cand.append((s,p,d,*best))
        # walk along the pipe: always the farthest place within reach, the shortest rod when equal
        at=0.; got=[]
        while s0-at>gap:
            c=[x for x in cand if at+.05<x[0]<=at+gap]
            if not c: L.append((g,t,"HANGS FREE from",round(at,2),"of",round(s0,2))); at+=gap; continue
            x=max(c,key=lambda x:x[0]-at-.5*x[3]); got.append(x); at=x[0]
        H+=[[[round(float(v),4) for v in p],[round(float(v),2) for v in d],r,[round(float(v),4) for v in p+u*(k+.01)]] for s,p,d,k,u,w in got]
        for s,p,d,k,u,w in got: R.add([tuple(p),tuple(p+u*k)],.005)
    return H,L
if __name__=="__main__":
    for g in sys.argv[2:] or("G1","G2","G3","G4"):
        R,T,B,Y,W,box,cyl,tube,line,lay,Q=build(g); r=.021; rf=.038
        # the thermostat, the glycol tank and the handle's rope; floor plates and the walls' slots get holes where a pipe goes through
        box("TK-HL-Gn","orange",(-3.46,1.72,4.12),(.12,.26,.44)); box("TSL-Gn-350","white",(-1.21,.84,-1.62),(.05,.10,.05)); cyl("HS-Gn-353","steel",.012,.05,(-1.16,1.02,-7.40),"y",0)
        for s in(1,-1): [R.hole((s*x0,y0,z0),(s*3.50,y1,z1)) for z0,z1 in((4.18,4.43),(3.67,3.83)) for x0,y0,y1 in((3.28,-.10,.08),(3.26,-.46,-.14))]
        R.hole((-1.20,-.08,-7.42),(-1.12,.02,-7.34)); R.open((-1.22,-.10,-7.43),(-1.10,1.12,-7.34)); R.hole((-1.25,-.08,-1.66),(-1.17,.02,-1.58)); R.open((-1.27,-.10,-1.68),(-1.15,1.0,-1.56))
        for k,(t,m,x,y0,yp,zp) in {"hot":("HW-Gn-01","orange",.16,-1.06,1.08,4.24),"cold":("HW-Gn-02","blue",-.16,-1.62,.38,3.76)}.items():
            line(t,m,r,[(x,y0,8.32),(x,y0,7.98)],.1)
            for s in(1,-1):
                line(t,m,r,[(s*2.96,-.36,zp),(s*3.17,-.345,zp),(s*3.31,-.235,zp),(s*3.385,-.06,zp),(s*3.385,.03,zp),(s*3.44,.13,zp),(s*3.44,yp,zp),(s*3.48,yp,zp),(s*3.48,yp,4.12)],.03)   # under the rail of the drip pipes, past the racks' track, up through the slot
                lay(t,m,r,(x,y0,7.98),(s*2.96,-.36,zp),.10,clear_r=rf,gap=.008,ends=.12)
        for a,k in Q: lay(*a,**k)
        lay("HW-Gn-03","orange",.008,(-3.48,1.08,4.20),(-3.46,1.60,4.20),.03); lay("TSL-Gn-350","steel",.004,(-1.21,.785,-1.62),(-.46,-.50,8.34),.03,gap=.02,lo=(-3.5,-.64,-2.5),hi=(3.5,1.2,8.5)); lay("HS-Gn-353","steel",.005,(-1.16,.99,-7.40),(-.60,-.50,8.26),.06,gap=.02,lo=(-1.9,-.64,-7.6),hi=(1.9,1.2,8.5))
        H,loose=hold(R,g,T); NOTE.extend(loose)
        OUT[g]=dict(holds=H,tubes=T,boxes=B,cyls=Y,hands={k:[round(float(v),3) for v in w] for k,w in W.items()}); L={}
        for t in T: L[t[0]]=L.get(t[0],0)+sum(float(np.linalg.norm(np.subtract(a,b))) for a,b in zip(t[3][:-1],t[3][1:]))
        print(g,{k:round(v,1) for k,v in L.items()},flush=True)
    for g in OUT:   # both thin lines go on through the shell (found after the last look at pipe ends)
        for t in (OUT[g].get("tubes",[]) if g[0]=="G" else []):
            if t[0] in("TSL-Gn-350","HS-Gn-353") and abs(t[3][-1][1]+.5)<1e-6 and t[3][-1][2]>8.2: t[3][-1]=[*t[3][-1][:2],8.46]
            if t[0]=="HW-Gn-02": t[3][:]=[[*q[:2],8.08] if abs(q[2]-8.32)<1e-6 else q for q in t[3]]   # the cold pipe ends in the shell, which is nearer there; the sleeve outside goes on
    print(*NOTE,sep="\n"); json.dump(OUT,open(sys.argv[1],"w"),indent=0)
