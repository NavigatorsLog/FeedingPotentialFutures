"""E-480 run: hatch opening, forces, jack, closer, bolts. Reads inputs_E480.json only. AI safety gate not yet passed; human review required (DR-25)."""
import json,math
A1=[50,60,70,80,90,100,110,120]   # amendment A1: longer strokes, crank from dead centre, same limits
I=json.load(open("inputs_E480.json")); Rg=8.314462/0.02937; T=295.15; k=1.4; P0=I["pressure"]["cabin_kPa"]*1e3
G=(2/(k+1))**((k+1)/(2*(k-1))); L=I["leak"]; lim=I["limits"]; C=I["corridor"]; out={}
def choked(P,A,Cd): return Cd*A*P*math.sqrt(k/(Rg*T))*G
def orifice(Pu,Pd,A,Cd):
    if Pu<=Pd or A<=0: return 0.0
    r=max(Pd/Pu,0.528); return Cd*A*Pu*math.sqrt(2*k/((k-1)*Rg*T)*(r**(2/k)-r**((k+1)/k)))
def dP(A_open,hole=L["hole_mm"],Pu=P0):   # steady difference across the door: leaking side behind openings of area A_open (Cd 0.6)
    Ah=math.pi*(hole/2000)**2; lo,hi=1.0,Pu*(1-1e-12)
    f=lambda Pd: orifice(Pu,Pd,A_open,L["valve_Cd"])-choked(Pd,Ah,L["hole_Cd"])
    if A_open<=0: return Pu
    for _ in range(200):
        m=(lo+hi)/2
        if f(m)>0: lo=m
        else: hi=m
    return Pu-lo
bore=lambda d: math.pi*d*d/4
a20,a25=dP(bore(.20))/1e3,dP(bore(.25))/1e3; c=I["control"]; tol=c["tol"]
out["H0"]={"dP_0.20m":a20,"dP_0.25m":a25,"pass":c["dP_kPa_at_0.20m"][0]*(1-tol)<=a20<=c["dP_kPa_at_0.20m"][1]*(1+tol) and abs(a25/c["dP_kPa_at_0.25m"]-1)<=tol}
# H1 opening
top_wall=lambda z: C["floor_below_axis_m"]+math.sqrt(C["liner_radius_m"]**2-z*z)
def turn(a,b,w):   # longest straight load of width w that turns from a passage of width a into a corridor of width b
    return min((a*math.sin(t)+b*math.cos(t)-w)/(math.sin(t)*math.cos(t)) for t in [i*math.pi/2/2000 for i in range(20,1980)])
def size(w,h):
    M=I["must_pass"]; bad=[]
    for it in M["items"]:
        cl=0 if it.get("bare") else M["clearance_m"]
        if it["w"]+cl>w+1e-9 or it["h"]>h+1e-9: bad.append(it["name"])
        elif it.get("length") and turn(w,2*C["floor_half_width_m"],it["w"])<it["length"]: bad.append(it["name"]+" (turning into the corridor)")
    need=C["sill_m"]+h+C["frame_top_m"]; have=top_wall(C["door_plane_m"])
    return {"fails":bad,"needs_height":need,"wall_height":have,"fits_wall":need<=have,"pass":not bad and need<=have,"stretcher_turn_m":turn(w,2*C["floor_half_width_m"],0.65)}
tab={f"{w:.2f} x {h:.3f}":size(w,h) for w,h in I["openings_m"]["candidates"]}
ok=[(w*h,w,h) for w,h in I["openings_m"]["candidates"] if size(w,h)["pass"]]; W,H=min(ok)[1:] if ok else (None,None)
d=I["openings_m"]["decoy_too_tall"]; out["H1"]={"table":tab,"chosen":[W,H],"decoy_fits":size(*d)["fits_wall"],"pass":bool(ok) and not size(*d)["fits_wall"]}
ld=C["land_m"]; LW,LH=W+2*ld,H+2*ld; A=LW*LH; edge=LW   # leaf size; handle at 0.93 of leaf width from the hinge
out["leaf_m"]=[LW,LH]; hnd=0.93*LW
# H2 way past
way=2*C["floor_half_width_m"]-(LW+ (C["door_plane_m"]-C["floor_half_width_m"])*-1); cl={}
def hits(x,side):
    hx=x+side*(W/2+ld); bad=[]   # rooms on +z hinge at the far (+x) jamb, rooms on -z at the near (-x) jamb
    for n,x0,x1,z0,z1 in C["cabinets"]:
        for i in range(0,96):
            a=math.radians(i); 
            for r in [j*LW/40 for j in range(41)]:
                px=hx-side*r*math.cos(a); pz=side*C["door_plane_m"]-side*r*math.sin(a)
                if x0-.02<px<x1+.02 and z0-.02<pz<z1+.02: bad.append((n,i)); break
            else: continue
            break
    return sorted({b[0] for b in bad})
cl={n:hits(x,s) for n,(x,s) in C["doors"].items()}
tipz=C["door_plane_m"]-LW; between=math.hypot(W+2*ld,2*tipz); same=2*tipz
out["H2"]={"way_past_one_door_m":C["floor_half_width_m"]+tipz,"cabinet_hits":cl,"between_facing_doors_m":between,"control_same_side_hinges_m":same,"top_of_leaf_m":C["sill_m"]+H+ld,"clear_of_overhead":C["sill_m"]+H+ld<C["lowest_overhead_m"]}
out["H2"]["pass"]=out["H2"]["way_past_one_door_m"]>=C["min_way_past_m"] and between>=C["min_way_past_m"] and not any(cl.values()) and out["H2"]["clear_of_overhead"]
# H5 closer
Q=I["leaf"]; mass=A*2*Q["skin_mm"]/1e3*Q["Al_density"]+Q["edge_and_ribs_kg"]+Q["mechanism_kg"]+Q["window_kg"]; J=mass*LW**2/3; cz=I["closer"]
def closer(tq,g):
    net=tq-cz["friction_Nm"]-mass*g*math.sin(math.radians(cz["tilt_deg"]))*LW/2
    if net<=0: return None
    wmax=cz["edge_speed_max_m_s"]/LW; th=math.radians(95); al=net/J; ta=wmax/al; sa=.5*al*ta*ta
    return math.sqrt(2*th/al) if sa>th else ta+(th-sa)/wmax
cs={tq:{n:closer(tq,g) for n,g in I["gravity"].items()} for tq in cz["torque_Nm"]}
good=[tq for tq in cz["torque_Nm"] if all(v and v<=cz["close_s_max"] for v in cs[tq].values())]; tq=min(good) if good else None
out["H5"]={"leaf_kg":mass,"inertia":J,"table":cs,"spring_Nm":tq,"pass":tq is not None,"finger_energy_J":.5*J*(cz["edge_speed_max_m_s"]/LW)**2}
def swing(g): return (tq+cz["friction_Nm"]+mass*g*math.sin(math.radians(cz["tilt_deg"]))*LW/2)/hnd
# H3 jack
V=bore(L["valve_bore_m"]); gapA=lambda x: x*(LH+LW)   # latch edge open by x, tapering to nothing at the hinge
def handle(x,valve=V): return dP(valve+gapA(x))*A/2/0.93   # force at the handle to hold the leaf at that gap
v=I["lever"]; v["length_m"]=0.65   # amendment A2
arc=lambda deg: v["length_m"]*math.radians(deg)
def jackwork(s,valve=V):
    n=200; return sum(dP(valve+gapA((i+.5)*s/n))*A/2*s/n for i in range(n))   # at the latch edge, joules
base=max(swing(g) for g in I["gravity"].values()); base_moon=swing(1.62); J3={}
def crank(s,valve=V):   # lever force at every angle: pin of radius r pushes the latch edge by r(1-cos a); a runs over the jack stage
    r=(s/1e3)/(1-math.cos(math.radians(v["jack_deg"]))); m=0
    for i in range(1,v["jack_deg"]+1):
        a=math.radians(i); m=max(m,dP(valve+gapA(r*(1-math.cos(a))))*A/2*r*math.sin(a)/v["length_m"]/v["efficiency"])
    return m
for s in v["strokes_mm"]+A1:
    x=s/1e3; lev=crank(s) if s else 0; after=handle(x)+base_moon
    J3[s]={"gap_area_m2":gapA(x),"dP_after_Pa":dP(V+gapA(x)),"work_J":jackwork(x) if x else 0,"lever_N":lev,"handle_after_N":after,"pass":s>0 and lev<=lim["pull_N"] and after<=lim["free_hand_N"]}
def at(s,P,eff):   # lever and handle force at another cabin pressure and linkage efficiency
    r=(s/1e3)/(1-math.cos(math.radians(v["jack_deg"]))); f=lambda g: dP(V+gapA(g),Pu=P)*A/2
    lev=max(f(r*(1-math.cos(math.radians(i))))*r*math.sin(math.radians(i))/v["length_m"]/eff for i in range(1,v["jack_deg"]+1)); return {"lever_N":lev,"handle_N":f(s/1e3)/.93+base_moon}
Phi=I["pressure"]["cabin_high_kPa"]*1e3
for s in J3:
    if s: h=at(s,Phi,v["efficiency"]); J3[s]["at_66.2_kPa"]=h; J3[s]["pass"]=J3[s]["pass"] and h["lever_N"]<=lim["pull_N"] and h["handle_N"]<=lim["free_hand_N"]
st=[s for s in v["strokes_mm"]+A1 if J3[s]["pass"]]; stroke=min(st) if st else None
out["H3"]={"force_on_door_N":a25*1e3*A,"force_at_handle_no_jack_N":handle(0),"table":J3,"stroke_mm":stroke,"no_jack_fails":not J3[0]["pass"],"pass":stroke is not None and not J3[0]["pass"]}
out["H3"]["sensitivity"]={f"{P/1e3} kPa, efficiency {e}":at(stroke,P,e) for P in (P0,Phi) for e in (.5,.6,.7)} if stroke else None
V2=bore(L["old_valve_bore_m"]); out["H3"]["old_valve"]={"force_on_door_N":a20*1e3*A,"lever_N":crank(stroke,V2) if stroke else None}
# smaller leaks: how long the valve must be held before the difference is under 1 kPa, starting when a slow walker reaches the door
def two(hole,t_open,Vm):
    Ah=math.pi*(hole/2000)**2; mm=P0*Vm/(Rg*T); ms=P0*I["volumes_m3"]["segment"]/(Rg*T); t=0; dt=.02; r=None
    while t<t_open+600:
        Pm=mm*Rg*T/Vm; Ps=ms*Rg*T/I["volumes_m3"]["segment"]; q=orifice(Ps,Pm,V,L["valve_Cd"]) if t>=t_open else 0
        if t>=t_open:
            if r is None: r={"dP_at_door_kPa":(Ps-Pm)/1e3}
            if Ps-Pm<=1000: r["hold_s"]=t-t_open; r["corridor_kPa_then"]=Ps/1e3; return r
        mm+=(q-choked(Pm,Ah,L["hole_Cd"]))*dt; ms-=q*dt; t+=dt
    return r
out["H3"]["valve_hold"]={f"{h} mm, at the door after {t} s":two(h,t,I["volumes_m3"]["room_free_low"]) for h in L["holes_mm"] for t in (60,120,240)}
# H4 everyday
b=I["bolts"]; wb=b["latch_side"]*b["spring_N"]*b["throw_m"]; lu=wb/arc(v["unlatch_deg"])/v["efficiency"]*v["peak_over_mean"]
out["H4"]={"lever_unlatch_N":lu,"door_at_handle_N":{n:swing(g) for n,g in I["gravity"].items()}}; out["H4"]["pass"]=lu<=lim["pull_N"] and base<=lim["free_hand_N"]
# H6 shut against a corridor leak, from inside the room
def shut(valve,s):
    x=s/1e3; far=handle(x,valve)-tq/hnd   # the closer helps
    return {"pull_at_jack_gap_N":far,"lever_N":crank(s,valve)}
sX=stroke or max(v["strokes_mm"]); o=shut(V,sX); n=shut(1e-9,sX); out["H6"]={"valve_open":o,"valve_shut":n}; out["H6"]["pass"]=o["pull_at_jack_gap_N"]<=lim["pull_N"] and o["lever_N"]<=lim["pull_N"] and not(n["pull_at_jack_gap_N"]<=lim["pull_N"] and n["lever_N"]<=lim["pull_N"])
# slam: air drives the door shut on a leaking room
n=4000; slam=sum(dP(gapA((i+.5)*.3/n))*A/2*.3/n for i in range(n)); out["slam_J_last_0.3m_valve_shut"]=slam; out["slam_J_valve_open"]=sum(dP(V+gapA((i+.5)*.3/n))*A/2*.3/n for i in range(n))
# H7 reverse load
Pr=I["pressure"]["relief_lift_kPa"]*1e3; F=Pr*A; sk,co=Q["skin_mm"]/1e3,Q["core_mm"]/1e3; Mb=Pr*LW**2/8; sig=Mb/(sk*(co+sk)); per=F/2/b["latch_side"]; tau=per/(math.pi*(b["pin_mm"]/2000)**2)
out["H7"]={"load_kN":F/1e3,"skin_stress_MPa":sig/1e6,"limit_MPa":Q["yield_MPa"]/Q["safety_factor"],"per_bolt_kN":per/1e3,"bolt_shear_MPa":tau/1e6,"flat_plate_mm":1e3*math.sqrt(6*Mb/(Q["yield_MPa"]/Q["safety_factor"]*1e6)),"flat_plate_kg":math.sqrt(6*Mb/(Q["yield_MPa"]/Q["safety_factor"]*1e6))*A*2700}
out["H7"]["pass"]=sig/1e6<=out["H7"]["limit_MPa"] and tau/1e6<=b["shear_allow_MPa"]
# H8 time
S=I["steps_s"]; day=4+4+4+5+10; hold=max((x.get("hold_s") or 1e9) for x in out["H3"]["valve_hold"].values()); out["H8"]={"ordinary_s":day,"valve_hold_worst_s":hold,"leak_s":day+hold+S["extra in a leak: jack stage of the lever"],"through_and_out_in_leak_s":4+hold+4+5+4+5}
out["H8"]["pass"]=day<=lim["op_time_s"] and out["H8"]["leak_s"]<=lim["op_time_s"]
# H9 rivals
pocket=[4.35+W/2+.06,4.35+W/2+.06+LW]; esb=C["cabinets"][1]
out["H9"]={"hand_hinged":{"works_with_no_power":True},"powered_slider":{"works_with_no_power":False,"pocket_needed_x":pocket,"hits_ESB-01":pocket[1]>esb[1],"pressure_seats_it":False,"bolts_must_carry_kN_both_ways":F/1e3},"motor_hinged":{"works_with_no_power":"only by the same lever and jack, so the motor adds parts and removes none"}}
out["H9"]["pass"]=True
out["design"]={"opening_m":[W,H],"leaf_m":[LW,LH],"stroke_mm":stroke,"crank_radius_mm":stroke/(1-math.cos(math.radians(v["jack_deg"]))),"lever_m":v["length_m"],"spring_Nm":tq,"leaf_kg":mass}
json.dump(out,open("results_E480.json","w"),indent=1); print(json.dumps(out,indent=1))
