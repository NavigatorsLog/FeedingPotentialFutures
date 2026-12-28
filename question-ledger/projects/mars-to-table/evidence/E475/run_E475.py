"""E-475 run: escape times at the drawn room sizes. Reads inputs_E475.json; instrument e299_blowdown.py unchanged.
AI safety gate not yet passed; human review required (DR-25)."""
import json,math,io,contextlib,importlib.util
I=json.load(open("inputs_E475.json"))
s=importlib.util.spec_from_file_location("b","e299_blowdown.py"); b=importlib.util.module_from_spec(s)
with contextlib.redirect_stdout(io.StringIO()): s.loader.exec_module(b)
import os; os.path.exists("e299_results.json") and os.remove("e299_results.json")
o2=I["floor"]["o2_fraction"]; Pf=b.floor_P(I["floor"]["pio2_mmHg"],o2); Pal=b.P0-I["alarm_fall_kPa"]["value"]*1e3
def rnd(x): return round(x,1) if x<10 else int(round(x)) if x<100 else int(round(x,-1))
def fam(P,d,V): return [f(P,c,d,V) for c in (0.6,1.0) for f in (b.t_iso,b.t_adi)]
def cell(d,lo,hi):
    a=min(fam(Pf,d,lo)); z=max(fam(Pf,d,hi)); return {"lo":a,"hi":z,"text":f"{rnd(a):,} to {rnd(z):,}"}
def readback(printed,want): return sorted(k for k in want if printed.get(k)!=want[k])
D=I["drawn_volumes_m3"]; f0=I["free_air_fraction"]["lo"]; f1=I["free_air_fraction"]["hi"]; seg=D["spine_total"]/D["spine_segments"]
H=I["holes_mm"]["list"]; out={"floor_kPa":Pf/1e3,"segment_m3":seg}
# C1
O=I["old_volumes_m3"]; sheet={"10mm_module":"170 to 390","10mm_system":"840 to 1,930","10mm_seg":"13 to 30","25mm_module":"27 to 62","25mm_system":"130 to 310","25mm_seg":"2.1 to 4.8","100mm_module":"1.7 to 3.9","100mm_system":"8.4 to 19","100mm_seg":"0.1 to 0.3"}
old={f"{d}mm_{n}":cell(d,V,V)["text"] for d in H for n,V in (("module",O["module"]),("system",O["system"]),("seg",O["spine_segment"]))}
out["C1"]={"bad":readback(old,sheet)}; out["C1"]["pass"]=not out["C1"]["bad"]
# new table
new={}
for d in H:
    for n in ("growth_room","commons","system"): new[f"{d}mm_{n}"]=cell(d,D[n]*f0,D[n]*f1)
    new[f"{d}mm_segment"]=cell(d,seg,seg)
out["times"]=new; T={k:v["text"] for k,v in new.items()}
# also the two ends separately, so nobody has to guess which end is which
out["empty_vessel"]={f"{d}mm":cell(d,D["growth_room"],D["growth_room"])["text"] for d in H}; out["with_equipment"]={f"{d}mm":cell(d,D["growth_room"]*f0,D["growth_room"]*f0)["text"] for d in H}
# C3 second method: march, mixed-gas constants
def march(d,V,Cd,adi):
    Rg=8.314462/0.02937; T0=295.15; P=b.P0; m=P*V/(Rg*T0); r0=m/V; k=1.4; A=math.pi*(d/2000)**2; T_=T0; t=0
    dt=(V/(Cd*A*200))/4000
    while P>Pf:
        m-=Cd*A*P*math.sqrt(k/(Rg*T_))*(2/(k+1))**((k+1)/(2*(k-1)))*dt; t+=dt; r=m/V
        if adi: P=b.P0*(r/r0)**k; T_=P/(r*Rg)
        else: P=r*Rg*T_
    return t/60
dif=[]
for d in H:
    for V in (D["growth_room"]*f0,D["growth_room"],seg):
        for Cd in (0.6,1.0):
            for adi,f in ((0,b.t_iso),(1,b.t_adi)): dif.append(abs(march(d,V,Cd,adi)/f(Pf,Cd,d,V)-1))
out["C3"]={"max_diff":max(dif),"pass":max(dif)<0.03}
# C4 decoy
pl=dict(T); pl["100mm_growth_room"]="1.7 to 3.9"; out["C4"]={"caught":readback(pl,T),"clean_flags":readback(dict(T),T)}; out["C4"]["pass"]=out["C4"]["caught"]==["100mm_growth_room"] and not out["C4"]["clean_flags"]
# corridor: segment feeds the holed room through the hatch valve
C=I["corridor_model"]
def corridor(Vm,Vs,Plim,bore,Cdh,T=295.15,Rg=8.314462/0.02937,k=1.4,dt=0.01):
    Ah=math.pi*0.05**2; G=(2/(k+1))**((k+1)/(2*(k-1))); mm=b.P0*Vm/(Rg*T); ms=b.P0*Vs/(Rg*T); t=0
    while True:
        Pm=mm*Rg*T/Vm; Ps=ms*Rg*T/Vs
        if Ps<=Plim: return t/60, (Ps-Pm)/1e3
        leak=Cdh*Ah*Pm*math.sqrt(k/(Rg*T))*G; q=0.0
        if Ps>Pm:
            r=max(Pm/Ps,0.528); q=C["valve_Cd"]*math.pi*bore**2/4*Ps*math.sqrt(2*k/((k-1)*Rg*T)*(r**(2/k)-r**((k+1)/k)))
        mm+=(q-leak)*dt; ms-=q*dt; t+=dt
Pold=C["old_floor_kPa"]/0.34*1e3
c2=[corridor(C["old_room_m3"],C["old_segment_m3"],Pold,C["valve_bore_old_m"],1.0)[0],corridor(C["dr46_room_m3"],C["dr46_segment_m3"],Pold,C["valve_bore_old_m"],1.0)[0]]
out["C2"]={"got":c2,"want":[C["old_answer_min"],C["dr46_answer_min"]],"pass":all(abs(a-w)<=0.05 for a,w in zip(c2,(C["old_answer_min"],C["dr46_answer_min"])))}
co=[corridor(V,seg,Pf,C["valve_bore_drawn_m"],Cd) for V in (D["growth_room"]*f0,D["growth_room"]) for Cd in (0.6,1.0)]
lump=cell(100,D["growth_room"]*f0+seg,D["growth_room"]*f1+seg)
out["R4_corridor"]={"two_volume_min":[min(x[0] for x in co),max(x[0] for x in co)],"valve_dP_kPa_max":max(x[1] for x in co),"lumped":lump}
lo=min(lump["lo"],min(x[0] for x in co)); hi=max(lump["hi"],max(x[0] for x in co)); out["R4_corridor"]["text"]=f"{rnd(lo)} to {rnd(hi)}"
# R1 leaving one room or one segment
L=I["leave_one_room"]
def leave(d,V,path,case):
    al=max(fam(Pal,d,V)) if case=="conservative" else min(fam(Pal,d,V)); half=0.5 if case=="nominal" else 1.0
    return al+L[f"react_s_{case}"]/60+half*path*L["routing_factor"]/L[f"speed_{case}_m_s"]/60+L[f"hatch_s_{case}"]/60, al
out["R1"]={}
for d in H:
    for n,V,p in (("growth_room",D["growth_room"],L["path_m"]),("commons",D["commons"],L["path_m"]),("segment",seg,L["segment_path_m"])):
        v0=V*(f0 if n!="segment" else 1.0); c,al=leave(d,v0,p,"conservative"); nn,_=leave(d,v0,p,"nominal"); sh=new[f"{d}mm_{n}"]["lo"]
        out["R1"][f"{d}mm_{n}"]={"leave_nominal":nn,"leave_conservative":c,"of_which_alarm":al,"shortest_time":sh,"clears":c<=sh,"nominal_clears":nn<=sh}
# R2, R3
w=I["old_rule_leave_min"]["value"]; out["R2"]={k:{"need":w+v["leave_conservative"]-v["of_which_alarm"],"have":v["shortest_time"]} for k,v in out["R1"].items()}
out["R2_stays"]=all(x["need"]<=x["have"] for x in out["R2"].values())
rt=I["route_to_habitat_min"]["value"]; out["R3"]={k:v["lo"]>=rt for k,v in new.items()}
# sensitivity: volume inside the liner; R5 openings
Rl=(7.70/2-I["liner_side_m"]["value"]); Rs=7.70/2-0.03; Vl=D["growth_room"]*(Rl/Rs)**2; out["S_liner"]={"m3":Vl,"100mm":cell(100,Vl*f0,Vl)["text"],"25mm":cell(25,Vl*f0,Vl)["text"]}
o=I["openings"]; box=o["room_box_m2"]*o["cylinder_m"]; rho=b.P0/(b.R*b.T0); Q=1.0*math.pi*0.05**2*b.K*b.c0
share=(D["growth_room"]-box)/D["growth_room"]; A=Q*share/(o["Cd"]*math.sqrt(2*o["max_floor_load_kPa"]*1e3/rho))
out["R5"]={"room_box_m3":box,"flow_out_m3_s":Q,"share_from_outside_box":share,"opening_m2":A,"if_sealed_100mm":cell(100,box*f0,box)["text"],"if_sealed_25mm":cell(25,box*f0,box)["text"]}
json.dump(out,open("results_E475.json","w"),indent=1)
if __name__=="__main__": print(json.dumps(out,indent=1))
