"""E-484: build and start-up of the base. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, itertools, sys
import numpy as np
S=json.load(open("sizing_dr88.json")); GR,CM,SP=S["growth"],S["commons"],S["spine"]; out={}; gM,gA=1.62,3.71
# ---- controls
out["control"]={"days_before_crew_launch":780-275,"vessel_flights_all":2*4+2+2,"vessel_flights_phase1":2*2+2+1}
# ---- A1 piece masses (t). structure 13.4 kg/m3 (DR-44); fit-out from mass register v1.7 shared by room
fit_room=(23.863+1.080)/4+(3.590+.270)/4+.5*(11.587)/5+(2.693+.122)/4; fit_c=13.406*.45+1.397+.084+.5*11.587/5   # half the power distribution hardware sits in the rooms and commons; kitchen hardware without food stores [CL]
half=lambda V,f:(V["vol"]*13.4/1000+f)/2
P={"growth half, racks in":half(GR,fit_room),"growth half, racks out":GR["vol"]*13.4/2000+.0,"commons half, fitted":half(CM,fit_c),"corridor piece, 8.7 m":SP["vol"]*13.4/3000,"reactor unit":11.0}
cr={"LSMS, 1 t on the Moon":1.0*gM,"reactor study, 7 t":11.445,"heavy lift study, 12 t":12*gM}
out["A1"]={k:{"t":round(m,1),"kN_Moon":round(m*gM,1),"kN_Mars":round(m*gA,1),"Moon":next((c for c,v in cr.items() if m*gM*1.25<=v),None),"Mars":next((c for c,v in cr.items() if m*gA*1.25<=v),None)} for k,m in P.items()}
out["A1_crane_needed_kN"]={"Moon":round(max(P.values())*gM*1.25,1),"Mars":round(max(P.values())*gA*1.25,1)}
# ---- A2 corridor pieces: necks at 4.35, 13.05, 21.75 (radius 1.27), length 26.1
necks=[4.35,13.05,21.75]; r=SP["D"]/2; tip=2.035
clear=lambda joints:min(abs(j-n)-1.27 for j in joints for n in necks)
def pack(k,neck):   # k pieces standing side by side: smallest circle, numeric search
    from shapely.geometry import Point, box
    from shapely.affinity import rotate, translate
    from shapely.ops import unary_union
    base=Point(0,0).buffer(r,64)
    if neck: base=unary_union([base,box(-tip,-1.27,tip,1.27)])
    best=99
    for d in np.arange(1.60,3.2,.02):
        for a in range(0,180,6):
            q=[translate(rotate(base,a+360/k*i,origin=(0,0)),d*math.cos(2*math.pi*i/k),d*math.sin(2*math.pi*i/k)) for i in range(k)]
            if any(q[i].distance(q[j])<.05 for i in range(k) for j in range(i)): continue
            R=max(math.hypot(x,y) for g in q for x,y in g.exterior.coords); best=min(best,R)
    return round(2*best,2)
opts={"two pieces of 13.05 m":([13.05],13.05),"three pieces of 8.7 m":([8.7,17.4],8.7),"17.4 and 8.7 m":([17.4],17.4)}; bay=8.0-2*.15; H=17.24-1.0   # bay height less a 1 m adapter (E-197 envelope, straight part shorter)
out["A2"]={k:{"joint_clear_of_necks_m":round(clear(j),2),"joint_ok":clear(j)>=.3,"longest_piece_m":L} for k,(j,L) in opts.items()}
out["A2_side_by_side"]={f"{k} pieces, necks {'fitted' if n else 'loose'}":pack(k,n) for k in(2,3) for n in(True,False)}; out["A2_bay_m"]=bay
# ---- B soil. plan: rooms at x 4.35, 13.05, 21.75; upper row z<0 C1,G2,G4, lower row G1,G3; corridor along x
ROOM=[(4.35,-1,CM),(13.05,-1,GR),(21.75,-1,GR),(4.35,1,GR),(13.05,1,GR)]; Rv=3.85; axis=Rv  # vessels resting on graded ground
step=.25; X,Z=np.meshgrid(np.arange(-16,44,step),np.arange(-36,36,step),indexing="ij")
def crown(ph):  # height of the vessel top above the ground line and the vessel volume above it, by column
    top=np.zeros_like(X)-9; low=np.zeros_like(X)+9; 
    for x,s,V in ROOM:
        if (x,s) not in ph: continue
        z0=2.035*s; zc=s*(2.035+V["overall_len"]/2); half=V["cyl_len"]/2; dz=np.maximum(0,np.abs(Z-zc)-half)/V["head_depth"]; dx=(X-x)/Rv; q=1-dx**2-dz**2; h=np.where(q>0,Rv*np.sqrt(np.maximum(q,0)),-1); m=q>0
        top=np.where(m,np.maximum(top,h),top); low=np.where(m,np.minimum(low,-h),low)
    m=(np.abs(Z)<r)&(X>0)&(X<(26.1 if len(ph)>3 else 17.4)); h=np.sqrt(np.maximum(r*r-Z**2,0)); top=np.where(m,np.maximum(top,h),top); low=np.where(m,np.minimum(low,-h),low)
    return top,low
from scipy.ndimage import grey_dilation, distance_transform_edt
PH1=[(4.35,-1),(13.05,-1),(4.35,1)]; ALL=[(x,s) for x,s,_ in ROOM]
def soil(ph,sink):   # sink: how far the vessel axis is below the resting height
    top,low=crown(ph); inside=top>-9; top_g=np.where(inside,top+axis-sink,-9.); low_g=np.where(inside,low+axis-sink,9.); n=int(.5/step); K=2*n+1
    need=grey_dilation(top_g,size=(K,K))+.5; need=np.where(need>0,need,0)      # 0.5 m over and beside
    slope=math.tan(math.radians(35)); surf=need.copy()                      # natural slope 35 degrees [CL]
    for _ in range(80):
        s2=surf.copy()
        for dx,dz in((1,0),(-1,0),(0,1),(0,-1)): s2=np.maximum(s2,np.roll(surf,(dx,dz),(0,1))-slope*step)
        for dx,dz in((1,1),(-1,1),(1,-1),(-1,-1)): s2=np.maximum(s2,np.roll(surf,(dx,dz),(0,1))-slope*step*math.sqrt(2))
        s2=np.maximum(s2,0)
        if np.abs(s2-surf).max()<1e-6: break
        surf=s2
    mound=(surf-np.where(inside,np.maximum(np.minimum(top_g,surf)-np.maximum(low_g,0),0),0)).sum()*step**2
    dig=np.where(inside,np.maximum(0,-low_g),0).sum()*step**2*1.6           # trench with sloped sides, 60% over the vessel's own volume below ground [CL]
    return mound,dig
rho=1.5; dig_t=2.7*.5
def area(V): a=Rv; e=math.sqrt(1-(V["head_depth"]/a)**2); head=math.pi*a*a*(1+(1-e*e)/e*math.atanh(e)); return math.pi*2*a*V["cyl_len"]+head  # two 2:1 heads together make one spheroid
B={}
for nm,ph in(("phase 1",PH1),("whole base",ALL)):
    m,_=soil(ph,0); m2,d2=soil(ph,Rv); shells=sum(area(V) for x,s,V in ROOM if (x,s) in ph)+math.pi*SP["D"]*(17.4 if nm=="phase 1" else 26.1)
    bags=.75*shells*.5*1.10                                              # laid from the ground line up over the top: three quarters of the shell, 10% waste [CL]
    B[nm]={"mound_m3":round(m),"half_buried_m3":round(max(m2,0)+max(0,d2-m2) if d2>m2 else m2),"half_buried_dig_m3":round(d2),"bags_m3":round(bags),"shell_m2":round(shells)}
    for k in("mound","half_buried","bags"): v=B[nm][k+"_m3"]; B[nm][k+"_t"]=round(v*rho); B[nm][k+"_days_with_4_diggers"]=round(v*rho/(4*dig_t))
out["B"]=B
# ---- C first fills
Rg=8.314; T=293.15
def gas(V,p,o2): n=p*1e3*V/(Rg*T); return {"O2_kg":round(n*o2*.032),"N2_kg":round(n*(1-o2)*.028)}
vol={"phase 1":2*GR["vol"]+CM["vol"]+SP["vol"]*17.4/26.1,"whole base":4*GR["vol"]+CM["vol"]+SP["vol"]}
lit={"phase 1":88.40+91.31,"whole base":355.3}; loops={"phase 1":4*106,"whole base":4*106+4*164}
out["C"]={k:{"volume_m3":round(vol[k]),"A_56.5kPa_34pct":gas(vol[k],56.5,.34),"B_66.2kPa_28.5pct":gas(vol[k],66.2,.285),"water_t":{"crop tanks and panels, 50 L per lit m2 (D-400)":round(.05*lit[k],1),"coolant half loops (D-321)":round(loops[k]/1000,2),"reserve tank (D-301)":.56,"crop CO2 store kg (D-610)":114 if k=="phase 1" else 300}} for k in vol}
for k in out["C"]: w=out["C"][k]["water_t"]; out["C"][k]["water_total_t"]=round(sum(v for q,v in w.items() if "CO2" not in q),1)
# ---- D schedule. (id, name, needs, resource, low, mid, high days, how shown)
cov=B["phase 1"]["bags_days_with_4_diggers"]
N=lambda i,n,d,r,a,b,c,s:dict(id=i,name=n,needs=d,res=r,low=a,mid=b,high=c,shown=s)
TK=[N("K1","Site kit lands: crane, carriers, diggers, seed power; checked out",[], "team",5,10,20,"partly"),
N("K2","Survey and mark; find buried rock",["K1"],"team",5,10,20,"yes"),
N("K3","Grade and pack the beds for rooms and corridor",["K2"],"dig",20,40,80,"partly"),
N("P1","Two reactors: off the lander, 3 km out, set, radiators out",["K2"],"crane",10,20,40,"study"),
N("P2","Lay two cables and set the converter station",["P1"],"team",6,12,24,"partly"),
N("P3","Cable tests, then reactor start and a load test",["P2"],"team",7,14,28,"partly"),
N("S1","Corridor pieces: off the lander, 2 km, set on the bed",["K3"],"crane",4,8,16,"study"),
N("S2","Join the corridor pieces; leak check each joint",["S1"],"team",5,10,20,"no")]
last="S2"
for m in("C1","G1","G2"):
    TK+= [N(m+"a",f"{m}: first half off the lander, laid down, 2 km, set",["K3",last if m=="C1" else "S2"],"crane",4,8,16,"study"),N(m+"b",f"{m}: second half the same, brought up to the first",[m+"a"],"crane",4,8,16,"study"),
          N(m+"c",f"{m}: bolt and seal the 24 m joint; leak check",[m+"b"],"team",5,10,30,"no"),N(m+"d",f"{m}: join to the corridor neck; leak check",[m+"c","S2"],"team",3,6,18,"no"),N(m+"e",f"{m}: connect power, pipes, ducts, data across the neck",[m+"d"],"team",5,10,30,"no")]
TK+=[N("X1","Crossover C1 to G2, with its two hatches; leak check",["C1d","G2d"],"team",3,6,18,"no"),N("H1","Second connector and far end",["S2"],"crane",4,8,16,"no"),
N("T1","Insulation over every shell",["C1c","G1c","G2c","X1"],"team",8,15,30,"no"),N("T2","Emergency radiator out and joined",["S2"],"team",4,8,16,"partly"),
N("T3","Soil cover, 0.5 m, in bags",["T1"],"dig",cov*.7,cov,cov*2,"partly"),
N("U1","Relief valves and structure: pressure test with Mars air",["C1e","G1e","G2e","X1","H1"],"start",3,6,12,"partly"),
N("U2","Power to the boards; safety system SIS-01 proved, every trip tried",["U1","P3"],"start",5,10,20,"partly"),
N("U3","Leak hold at full pressure",["U2"],"start",7,14,28,"yes"),
N("U4","Heat on; rooms warmed and held",["U2","T1"],"start",3,7,14,"yes"),
N("U5","First air: nitrogen, then oxygen, in steps",["U3","U4"],"start",4,8,16,"yes"),
N("U6","First water: loops, tanks, panels; quality check",["U5"],"start",4,8,16,"yes"),
N("U7","Lights, fans and pumps at full load, room by room",["U6","T2"],"start",4,8,16,"yes"),
N("U8","Whole base runs empty for 14 days, one planned fault each day",["U7"],"start",14,14,28,"no")]
def sched(TK,key,teams=2,mult=1.0,fix=()):
    D={t["id"]:t for t in TK}; end={}; free={"team":[0.]*teams,"crane":[0.],"dig":[0.],"start":[0.]}; todo=[t["id"] for t in TK]; 
    seen={}
    def tail(i,st=()):   # longest work still behind a step, to order the queue; finds loops
        if i in st: raise ValueError("loop at "+i)
        if i not in seen: seen[i]=D[i][key]+max([tail(t["id"],st+(i,)) for t in TK if i in t["needs"]] or [0])
        return seen[i]
    for i in todo: tail(i)
    rows=[]
    while todo:
        ready=[i for i in todo if all(n in end for n in D[i]["needs"])]; assert ready,"stuck"
        # earliest possible start, then longest tail
        c=min(ready,key=lambda i:(max([end[n] for n in D[i]["needs"]]+[min(free[D[i]["res"]])]),-seen[i])); t=D[c]; k=int(np.argmin(free[t["res"]])); s=max([end[n] for n in t["needs"]]+[free[t["res"]][k]]); e=s+t[key]*mult; free[t["res"]][k]=e; end[c]=e; todo.remove(c); rows.append((c,round(s),round(e)))
    return max(end.values()),rows
lim=505*.70; Dn={}
for nm,a in(("low",("low",2,1)),("middle",("mid",2,1)),("high",("high",2,1)),("middle, all twice as long",("mid",2,2)),("middle, one team lost",("mid",1,1)),("high, one team lost",("high",1,1))): e,rows=sched(TK,a[0],a[1],a[2]); Dn[nm]={"days":round(e),"within_505_with_30pct":e<=lim,"within_505":e<=505}; 
out["D"]=Dn; e,rows=sched(TK,"mid"); out["D_rows_middle"]=rows; out["D_limit_days"]=lim
# with the mound in place of bags
m=[dict(t) for t in TK]; [t.update(mid=B["phase 1"]["mound_days_with_4_diggers"]) for t in m if t["id"]=="T3"]; out["D_mound_middle_days"]=round(sched(m,"mid")[0])
# ---- E who
out["E_not_shown"]=[(t["id"],t["name"]) for t in TK if t["shown"]=="no"]; out["E_count"]={k:sum(t["shown"]==k for t in TK) for k in("yes","partly","study","no")}
steady=52.5; build=round(sched(TK,"mid")[0]); out["E_first_crew_builds"]={"grown_share_if_planted_on_arrival_pct":42.35,"grown_share_if_planted_after_the_build_pct":round(42.35-steady*build/500,1),"build_days":build}
# ---- F order rules
F=[("relief before pressure","U1",["U3","U5"]),("leak check before oxygen","U3",["U5"]),("safety system before heat, air, light","U2",["U4","U5","U7"]),("heat before water","U4",["U6"]),("water before light","U6",["U7"]),("power tested before the boards","P3",["U2"])]
def anc(TK,i): 
    D={t["id"]:t for t in TK}; s=set(); st=list(D[i]["needs"])
    while st: 
        x=st.pop()
        if x not in s: s.add(x); st+=D[x]["needs"]
    return s
def order(TK): return [f"{n}: {a} not before {x}" for n,a,xs in F for x in xs if a not in anc(TK,x)]
out["F_faults"]=order(TK)
def edit(i,needs): return [dict(t,needs=needs) if t["id"]==i else dict(t) for t in TK]
dec={"water before heat":bool(order(edit("U6",["U2"]))),"oxygen before leak check":bool(order(edit("U5",["U4"])))}
try: sched(edit("K2",["U8"]),"mid"); dec["loop"]=False
except ValueError: dec["loop"]=True
dec["7.7 m half through a 4 m door"]=not GR["D"]+.3<=4.0; out["decoys_caught"]=dec
json.dump(dict(out,tasks=TK),open("results_E484.json","w"),indent=1); print(json.dumps(out,indent=1))
