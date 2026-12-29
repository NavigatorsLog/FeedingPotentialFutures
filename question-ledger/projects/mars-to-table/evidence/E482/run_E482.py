"""E-482: crop plan against rack places. AI safety gate not yet passed; human review required (DR-25)."""
import json,math
P=json.load(open("E049_results_P10.json"))["rules"]["R2"]["modules"]; S=json.load(open("room_solids.json"))
LEV={"lettuce":4,"pepper":1}; NOA=1-.465; DEP=.575; BAY=4.867/8; CELL=DEP*BAY
lv=lambda c: LEV.get(c,2); lit={m["name"]:{c:f*lv(c)*NOA for c,f in m["crops"].items()} for m in P}
tot=sum(sum(v.values()) for v in lit.values()); foot=sum(a/lv(c) for m in lit.values() for c,a in m.items()); old=sum(sum(m["crops"].values()) for m in P)
out={"C0":{"lit_m2":tot,"footprint_m2":foot,"column_used_in_E478":old,"pass":abs(tot/355.3065-1)<.001 and abs(foot/179.10-1)<.001 and abs(old/355.3065-1)>.001}}
# a place is one shelf of one bay on a 2-level rack. pepper takes a whole bay for one tray (2 places), lettuce needs 1 bay for 4 trays
def places(c,a): return math.ceil(a/CELL/lv(c)*2-1e-9) if c not in LEV else 2*math.ceil(a/CELL/lv(c)-1e-9)
need={g:{c:places(c,a) for c,a in v.items()} for g,v in lit.items()}; out["need"]={g:dict(v,total=sum(v.values())) for g,v in need.items()}; N=sum(sum(v.values()) for v in need.values())
drawn={g:256 for g in need}; lost={"G1":4,"G2":8,"G3":4,"G4":4}; out["drawn_total"]=1024; out["need_total"]=N; out["old_short_by_room"]={g:sum(need[g].values())-256 for g in need}
# far-end bays
L2=13.667/2; RL=3.699; HD=1.825; AX=1.275; RACKEND=3.8+4.867/2; COIL=1.35
def inside(x,y,z,m=.020):
    dz=max(0,z-L2); r=RL*math.sqrt(max(0,1-(dz/HD)**2)); return math.hypot(x,y-AX)<=r-m
def floor_ok(x,z): dz=max(0,z-L2); return abs(x)<=3.4725*math.sqrt(max(0,1-(dz/1.80)**2))+1e-9
def far(aisle):
    z0=RACKEND+aisle; z1=z0+DEP; n=0; x=COIL+.05
    while all(inside(x+BAY,y,z) for y in (.02,2.25) for z in (z0,z1)) and all(floor_ok(x+BAY,z) for z in (z0,z1)): n+=1; x+=BAY
    return n,z0,z1,x
n,z0,z1,x1=far(.70); hit={g:[s[0] for s in S[g] if s[0] not in("TK-TM",) and abs(s[1])+s[4]/2>COIL+.05 and abs(s[1])-s[4]/2<x1 and s[3]+s[6]/2>z0 and s[3]-s[6]/2<z1 and s[2]-s[5]/2<2.25 and s[2]+s[5]/2>.02] for g in need}
# the coil drawn is 2.4 wide, inside the 2.7 reserved
out["C3"]={"bays_each_side":n,"front_m":z0,"back_m":z1,"x_from_to":[COIL+.05,x1],"touches":hit,"pass":n>=1 and not any(hit.values())}; add=2*n*2
def fit(cap):   # move trays only to rooms that already grow the crop; returns what is left over
    use={g:dict(v) for g,v in need.items()}; mv=[]
    for _ in range(400):
        ov={g:sum(use[g].values())-cap[g] for g in use}; src=[g for g in ov if ov[g]>0]
        if not src: break
        done=False
        for g in sorted(src,key=lambda q:-ov[q]):
            for h in sorted(use,key=lambda q:ov[q]):
                if ov[h]>=0: continue
                for c in use[g]:
                    if c in use[h] and c not in LEV and use[g][c]>0: use[g][c]-=1; use[h][c]+=1; mv.append((c,g,h)); done=True; break
                if done: break
            if done: break
        if not done:   # one step through a room that shares two crops
            for g in src:
                for h in use:
                    for c in use[g]:
                        if h!=g and c in use[h] and c not in LEV:
                            for k in use:
                                if ov[k]<0:
                                    for e in use[h]:
                                        if e in use[k] and e not in LEV and not done: use[g][c]-=1; use[h][c]+=1; use[h][e]-=1; use[k][e]+=1; mv+= [(c,g,h),(e,h,k)]; done=True
            if not done: break
    left=sum(max(0,sum(use[g].values())-cap[g]) for g in use); m={}
    for t in mv: m[" ".join((t[0],t[1],"to",t[2]))]=m.get(" ".join((t[0],t[1],"to",t[2])),0)+1
    return left,use,m
base={g:256-lost[g] for g in need}; T=355.3065; O={}
def opt(name,cap,kg,**k): l,u,m=fit(cap); O[name]=dict(places=sum(cap.values()),left_over=l,moves=m,added_kg=kg,C1=l==0,**k); return u
pepB=math.ceil(lit["G1"]["pepper"]/CELL-1e-9); opt("as drawn, tunnels blocked",drawn,0,C2=True,C4=True,C5=True,C6=True)
opt("tunnels moved, nothing else",base,0,C2=True,C4=True,C5=True,C6=True)
sh=fit(base)[0]; O["trim the plan"]=dict(places=sum(base.values()),left_over=0,added_kg=0,C1=True,C2=False,C4=True,C5=True,C6=True,note=f"cuts {sh/1024*100:.1f}% of the crop area; the harvest margin falls from 4.8% to about {4.8-sh/1024*100:.1f}%")
opt("two rooms longer by one bay in one half",{"G1":base["G1"]+16,"G2":base["G2"]+16,"G3":base["G3"],"G4":base["G4"]},round(2*BAY*640),C2=True,C4=True,C5=True,C6=False,note="0.64 t a metre (E-214); changes two vessels")
opt("pepper on two levels",dict(base,G1=base["G1"]+pepB),0,C2=True,C4=True,C5=True,C6=False,note="needs a compact pepper with the same yield; NASA's dwarf peppers are about 20 cm tall but their yield per m2 is not checked")
opt("sweet potato on three levels in G2",dict(base,G2=base["G2"]+20),0,C2=True,C4=True,C5=True,C6=False,note="20 bays; needs vines under about 0.47 m and lifts 20 kg trays to 1.6 m")
opt("shelf kept over each emergency hatch",{g:base[g]+lost[g]//2 for g in base},0,C2=True,C4=True,C5=True,C6=False,note="head height at the exit 1.4 m, breaks the 2.0 m rule of E-481")
u=opt("four more bays at the far end of each room",{g:base[g]+add for g in base},round(16*CELL*45),C2=True,C3=out["C3"]["pass"],C4=True,C5=True,C6=True,note="45 kg per m2 of rack footprint, a guess")
for v in O.values(): v["pass"]=all(v.get(k,True) for k in("C1","C2","C3","C4","C5","C6"))
out["options"]=O; ok=[(v["added_kg"],k) for k,v in O.items() if v["pass"] and "drawn" not in k and "nothing" not in k]; out["winner"]=min(ok)[1] if ok else None
out["final_places"]={g:{"holds":base[g]+add,"uses":sum(u[g].values()),"crops":u[g]} for g in base}; out["spare"]=sum(base[g]+add-sum(u[g].values()) for g in base)
json.dump(out,open("results_E482.json","w"),indent=1); print(json.dumps(out,indent=1))
