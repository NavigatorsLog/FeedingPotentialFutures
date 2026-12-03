import json, math
R=8.314; P=56500.0; O2=0.34; T_cab=295.0; T_gas=275.0; MN2=0.028; mmHg=133.322
kg_half=0.32; halves=2; V_room=251.4
PB=P/mmHg
def pio2(f,pb=PB): return (pb-47.0)*f
def mix(V, kg, T=T_cab, f0=O2):
    n_air=P*V/(R*T_cab); add=kg/MN2
    return f0*n_air/(n_air+add)
f_room=mix(V_room,kg_half*halves)
r1=dict(o2_pct=100*f_room, pio2=pio2(f_room), pio2_nominal=pio2(O2))
R1=r1["pio2"]>=122.0
# R2: lowest starting O2 that still gives >=122 after release
k=f_room/O2
f0_min=122.0/((PB-47.0)*k)
# R3: vent puff, one half loop, N2 volume at cabin pressure and 275 K, mixed into V of air
Vn=kg_half/MN2*R*T_gas/P
def radius(th):
    # fraction in puff: f = O2*Va/(Va+Vn) >= th/(PB-47) -> Va = Vn*x/(1-x), x=th/((PB-47)*O2)
    x=th/((PB-47.0)*O2)
    Va=Vn*x/(1-x); Vt=Va+Vn
    return dict(air_m3=Va, total_m3=Vt, hemisphere_radius_m=(3*Vt/(2*math.pi))**(1/3))
r3={str(t):radius(t) for t in (127.0,122.0,79.0)}
def eq_alt_m(p):  # air-equivalent altitude for an inspired PO2 (standard atmosphere)
    pb=(p/0.2095+47.0)*mmHg
    return 44330.8*(1-(pb/101325)**(1/5.25588))
alt={k_:eq_alt_m(v) for k_,v in (("cabin",r1["pio2_nominal"]),("room_after",r1["pio2"]),("127",127.0),("122",122.0),("79",79.0))}
R4="Marginal" if r3["79.0"]["hemisphere_radius_m"]<0.1 else "Critical"
if not R1: R4="Catastrophic"
c1=pio2(mix(1.0,kg_half*halves))<122.0
e239=33.866
c2_val=100*O2*(P*V_room/(R*T_cab))/((P*V_room/(R*T_cab))+0.64/MN2)
c2=abs(c2_val-e239)<=0.001
c3_val=(760-47)*0.2095; c3=149.4<=c3_val<=149.8
out=dict(R1=r1,R1_pass=R1,R2_min_start_O2_pct=100*f0_min,R3_N2_volume_m3_half_loop=Vn,R3=r3,R4_class=R4,
         equivalent_altitude_m=alt,C1_decoy_fails=c1,C2_value=c2_val,C2_pass=c2,C3_value=c3_val,C3_pass=c3)
out["verdict"]="VOID" if not (c1 and c2 and c3) else ("PASS" if R1 else "FAIL")
json.dump(out,open("results_E242.json","w"),indent=1)
print(json.dumps(out,indent=1))
