"""E-481: search for crossover places. AI safety gate not yet passed; human review required (DR-25)."""
import json,math
S=json.load(open("room_solids.json")); V={"C1":(4.35,-10.08,12.67),"G2":(13.05,-10.58,13.667),"G4":(21.75,-10.58,13.667),"G1":(4.35,10.58,13.667),"G3":(13.05,10.58,13.667)}
PAIR={"XO-01":("C1","G2",-11.624),"XO-02":("G2","G4",-12.244),"XO-03":("G1","G3",12.244)}; BOX=(1.2,1.0,2.0); BAY=4.867/8; START=3.8-4.867/2; WALL=3.60; HATCH=-8.65; MOVE=.30; BORE_R=.80
sg=lambda n: 1 if V[n][1]>0 else -1
loc=lambda n,z: sg(n)*(z-V[n][1])
def hits(n,side,zw,moved={},gone=()):   # solids inside the box at the wall that faces world side (+1 or -1)
    s=sg(n); xs=side*s; z0=loc(n,zw); out=[]
    for name,x,y,z,w,h,d in S[n]:
        z+=moved.get(name,0)
        if xs*x<0 or name.startswith("TK-") : continue   # tanks under the floor are not in the way of a doorway
        a=abs(x); 
        if a+w/2<=WALL-BOX[1] or y-h/2>=BOX[2] or y+h/2<=.02: continue
        lo,hi=z-d/2,z+d/2
        if name.startswith("RK") :   # a rack is only in the way where bays are left
            free=[(START+k*BAY,START+(k+1)*BAY) for k in range(8)]; sgn=1 if z>0 else -1
            left=[b for i,b in enumerate(free) if not((sgn,i) in gone)]
            if any((sgn*b[0] if sgn>0 else -b[1])<z0+BOX[0]/2-1e-6 and (b[1] if sgn>0 else -b[0])>z0-BOX[0]/2+1e-6 for b in left): out.append(name)
            continue
        if lo<z0+BOX[0]/2-1e-6 and hi>z0-BOX[0]/2+1e-6: out.append(name)
    return sorted(set(out))
def bays(n,zw):   # bays of the outer row that the box touches
    z0=loc(n,zw); r=[]
    for sgn in (1,-1):
        for i in range(8):
            a,b=START+i*BAY,START+(i+1)*BAY; lo,hi=(a,b) if sgn>0 else (-b,-a)
            if lo<z0+BOX[0]/2-1e-6 and hi>z0-BOX[0]/2+1e-6: r.append((sgn,i))
    return tuple(r)
out={"X0":{}}
for k,(a,b,z) in PAIR.items(): out["X0"][k]={a:hits(a,1,z),b:hits(b,-1,z)}
out["X0_ends_blocked"]=sum(bool(v) for d in out["X0"].values() for v in d.values())
def shifts():   # commons items on the left wall may slide up to 0.30 m, without running into each other (amendment A1: all of them)
    import itertools
    g=[0,-.05,-.10,-.15,-.20,-.25,-.30]
    for n,t,m,br in itertools.product(g,g,g,(0,-.05,-.10)):
        for d in (0,.05,.10,.15,.20,.25,.30): yield {"NIT-C1":n,"TOX-C1":t,"MUSH-C1":m,"BR-C1":br,"DINING":d}
names=sorted({s[0] for s in S["C1"] if s[1]<0}); out["C1_left_wall_items"]=names
# dining tables are not in the solids list; add the one on this side: bench to bench (E-478 commons.js)
S["C1"].append(["DINING",-1.92,.45,6.10,2.5,.9,1.74])
def overlap(m):
    L=[(n,z+m.get(n,0)-d/2,z+m.get(n,0)+d/2,x-w/2,x+w/2) for n,x,y,z,w,h,d in S["C1"] if x<0 and n in("MUSH-C1","DINING","BR-C1","NIT-C1","TOX-C1")]
    return any(p[1]<q[2]-1e-6 and q[1]<p[2]-1e-6 and p[3]<q[4]-1e-6 and q[3]<p[4]-1e-6 for i,p in enumerate(L) for q in L[i+1:])
diag=lambda n: math.hypot(V[n][2]+2*1.925,6.945)
best={}
for k,(a,b,_) in PAIR.items():
    c=[]; s=sg(a); zs=[V[b][1]+s*sgn*(START+(i+1)*BAY) for sgn in (1,-1) for i in range(7)]   # box centred on a line between two bays of the growth room
    for zw in zs:
        ok1=all(.30+BORE_R<=abs(loc(n,zw))<=V[n][2]/2-.30-BORE_R for n in (a,b)); far=min(loc(n,zw)-(-V[n][2]/2-1.8) for n in (a,b)); ok3=all(loc(n,zw)+V[n][2]/2+1.8>=diag(n)/2 for n in (a,b))
        if not(ok1 and ok3): continue
        gb=bays(b,zw); ga=bays(a,zw) if a!="C1" else (); opts=[{}] if a!="C1" else sorted(shifts(),key=lambda m:sum(abs(v) for v in m.values()))
        for m in opts:
            if a=="C1" and overlap(m): continue
            if not hits(a,1,zw,m,ga) and not hits(b,-1,zw,{},gb):
                c.append({"z_world":round(zw,3),"local":{a:round(loc(a,zw),2),b:round(loc(b,zw),2)},"bays":{a:len(ga),b:len(gb)},"trays_lost":2*(len(ga)+len(gb)),"moved_m":{q:round(v,2) for q,v in m.items() if v},"from_main_hatch_m":round(far,1)}); break
    c.sort(key=lambda r:(r["trays_lost"],sum(abs(v) for v in r["moved_m"].values())>0,-r["from_main_hatch_m"])); best[k]={"passes":len(c),"best":c[0] if c else None,"others":c[1:4]}
out["X1_X2_X3"]=best; out["half_diagonal_m"]={n:round(diag(n)/2,1) for n in V}
sz=[("type I",.61,1.22),("type C",.762,1.219),("type B",.813,1.829)]; ok=[s for s in sz if .65+.05<=s[1]]; out["X4"]={"chosen":ok[0],"decoy_type_I_fails":not .65+.05<=.61}
lost=sum(v["best"]["trays_lost"] for v in best.values() if v["best"]); out["X5"]={"trays_lost":lost,"of":1024,"share":lost/1024,"places_left":1024-lost,"plan_needs":1007+6,"short":1007+6-(1024-lost)}
extra=max(2*abs(v["best"]["z_world"]-PAIR[k][2]) for k,v in best.items() if v["best"]); out["X6"]={"extra_walk_m":extra,"extra_min":extra/.5/60,"route_min":23.7+extra/.5/60,"pass":23.7+extra/.5/60<=30}
json.dump(out,open("results_E481.json","w"),indent=1); print(json.dumps(out,indent=1))
