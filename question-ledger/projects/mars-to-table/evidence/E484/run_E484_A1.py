"""E-484 A1. AI safety gate not yet passed; human review required (DR-25)."""
import json, re
src=open("run_E484.py").read(); src=src.split("json.dump(dict(out,tasks=TK)")[0]
exec(compile(src,"run_E484.py","exec"))
R={}
def setn(TK,ch): return [dict(t,**ch.get(t["id"],{})) for t in TK]
T2=setn(TK,{"U4":{"needs":["U2","T1"]},"U3":{"needs":["U4"]},"U5":{"needs":["U3"]}})
F.append(("heat before the leak hold","U4",["U3"])); F.append(("air before water","U5",["U6"]))
R["order_faults_new"]=order(T2); R["order_faults_old_order_shows"]=order(TK)
R["decoys"]={"leak hold before heat":bool(order(setn(T2,{"U3":{"needs":["U2"]}}))),"water before heat":bool(order(setn(T2,{"U6":{"needs":["U2"]}}))),"oxygen before leak check":bool(order(setn(T2,{"U5":{"needs":["U4"]}})))}
R["days_new_order"]={k:round(sched(T2,k)[0]) for k in("low","mid","high")}
# leak hold
err=(0.0010**2+(0.2/293.15)**2)**.5; m=lambda V:75e3*V/(Rg*T)*.028; leak=.5*.4536
rooms={"growth room":GR["vol"],"commons":CM["vol"],"corridor":SP["vol"]*17.4/26.1}
R["reading_error_pct"]=round(100*err,3); R["leak_kg_d"]=round(leak,3)
R["hold_days_needed"]={k:round(3*err*m(V)/leak,1) for k,V in rooms.items()}
R["leak_seen_in_14_days_kg_d"]={k:round(3*err*m(V)/14,2) for k,V in rooms.items()}
tot=2*GR["vol"]+CM["vol"]+rooms["corridor"]; R["N2_all_at_once_kg"]=round(m(tot)); R["N2_one_room_at_a_time_kg"]=round(m(GR["vol"])); R["N2_operating_fill_kg"]=[out["C"]["phase 1"]["A_56.5kPa_34pct"]["N2_kg"],out["C"]["phase 1"]["B_66.2kPa_28.5pct"]["N2_kg"]]
# levers
t3=B["phase 1"]["bags_t"]
def run(key,diggers=4,rate=1.35,cranes=1,T=T2,multi=1):
    d=t3/(diggers*rate); q={"low":.7*d,"mid":d,"high":2*d}; TT=setn(T,{"T3":q}); D={t["id"]:t for t in TT}
    import types
    g=dict(sched.__globals__); 
    code=open("run_E484.py").read(); fn=code[code.index("def sched("):code.index("lim=505")].replace('"crane":[0.]',f'"crane":[0.]*{cranes}'); exec(fn,g); return round(g["sched"](TT,key)[0])
L={}
for nm,a in(("as planned",{}),("8 diggers",dict(diggers=8)),("12 diggers",dict(diggers=12)),("2 cranes",dict(cranes=2)),("8 diggers and 2 cranes",dict(diggers=8,cranes=2)),("slower diggers, 10 t in 14 days",dict(rate=10/14)),("slower diggers, 8 of them",dict(rate=10/14,diggers=8))): L[nm]={k:run(k,**a) for k in("mid","high")}
R["levers_days"]=L; R["deadlines"]={"crew launch":505,"with 30% spare":353.5,"planting begins":648}
R["start_up_done_day_without_waiting_for_soil"]={k:max(e for i,s,e in sched(T2,k)[1] if i.startswith("U")) for k in("mid","high")}
R["bags"]={"count_at_1_cubic_foot":round(B["phase 1"]["bags_m3"]/.0283168),"days_to_fill_at_120_an_hour_8_h":round(B["phase 1"]["bags_m3"]/.0283168/960,1)}
S_=json.load(open("start_checks_E484.json"))["steps"]; R["checks"]={"steps":len(S_),"with_number":sum(s["record"] is not None for s in S_),"without":[s["id"] for s in S_ if s["record"] is None]}
json.dump(R,open("results_E484_A1.json","w"),indent=1); print(json.dumps(R,indent=1))
