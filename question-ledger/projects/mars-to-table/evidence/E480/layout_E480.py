"""E-480 A3 and A4: door flush with the corridor wall, or set back in the neck; hinge offset. AI safety gate not yet passed; human review required (DR-25)."""
import json,math
d=json.load(open("results_E480.json"))["design"]; (W,H),(LW,LH)=d["opening_m"],d["leaf_m"]; T=.061; SILL=.03; LAND=.03; LEV=.075; LEVY=(.45,1.80)
FL=-1.08; RFL=-1.275; CORR=1.20; RACK=4.35; bot=FL+SILL-LAND+.005; top=bot+LH
HEAD=1.925; R=3.85; CYL=10.58-13.667/2
cap=lambda r: CYL-HEAD*math.sqrt(1-(r/R)**2)
def place(x,z,off,a):   # a point of the closed leaf (x across, z out from the seat) after the door turns by a about a pin at the jamb plus off, on the corridor face
    px,pz=LW/2+off,T; dx,dz=x-px,z-pz; return px+dx*math.cos(a)+dz*math.sin(a), pz-dx*math.sin(a)+dz*math.cos(a)
def gap(rn,off):
    g=9
    for i in range(0,91):
        a=math.radians(i)
        for j in range(61):
            x=LW/2-LW*j/60
            for z in (0,T):
                X,_=place(x,z,off,a)
                for y in (bot,0,top): g=min(g,rn-math.hypot(X,y))
            X,_=place(x,T+LEV,off,a)
            for y in (FL+LEVY[0],FL+LEVY[1]): g=min(g,rn-math.hypot(X,y))
    return g
def clear(off):   # doorway left between the far jamb and the open leaf with its lever
    X=min(place(LW/2-LW*j/60,-LEV,off,math.pi/2)[0] for j in range(61)); return min(W/2,X)+W/2
offs=[0,.05,.08,.11,.13]; rs=[1.22,1.25,1.27,1.28,1.30,1.32,1.35,1.40]
tab={f"neck {r}, pin {o}":{"least_gap_m":gap(r,o),"clear_m":clear(o),"pass":gap(r,o)>=.010 and clear(o)>=1.016} for r in rs for o in offs}
ok=[(r,o) for r in rs for o in offs if tab[f"neck {r}, pin {o}"]["pass"]]; rn,off=min(ok); plane=cap(rn)
tip=max(place(LW/2-LW*j/60,z,off,math.pi/2)[1] for j in range(61) for z in (0,T)); zt=plane-tip
B={"way_past_m":CORR+min(zt,CORR),"between_facing_m":2*zt}; A={"way_past_m":CORR+1.21-LW}
rise=FL-RFL; start=plane+.05; run=rise*8
out={"table":tab,"neck_radius_m":rn,"pin_offset_m":off,"door_plane_m":plane,"clear_when_open_m":clear(off),"leaf_reaches_into_corridor_from_door_m":tip,"set_back":B,"flush":A,"ramp":{"rise_m":rise,"length_m":run,"starts_at_m":start,"ends_at_m":start+run,"flat_left_before_racks_m":RACK-start-run,"hold_a_60kg_cart_N":{k:60*g*math.sin(math.atan(1/8)) for k,g in (("Moon",1.62),("Mars",3.71),("Earth twin",9.81))}},"floor_half_width_in_neck_m":math.sqrt(rn**2-FL**2)}
out["N1"]=tab[f"neck {rn}, pin {off}"]["least_gap_m"]>=.010; out["N2"]=B["way_past_m"]>=.813 and B["between_facing_m"]>=.813; out["N3"]=start+run<RACK; out["N4"]=B["way_past_m"]>A["way_past_m"]; out["N5"]=clear(off)>=1.016; out["control_no_offset_fails_N5"]=clear(0)<1.016; out["control_small_neck_fails"]=not any(tab[f"neck 1.22, pin {o}"]["pass"] for o in offs)
json.dump(out,open("results_layout_E480.json","w"),indent=1); print(json.dumps({k:v for k,v in out.items() if k!="table"},indent=1)); print({k:(round(v["least_gap_m"],3),round(v["clear_m"],3),v["pass"]) for k,v in tab.items() if "1.2" in k or "1.3," in k})
