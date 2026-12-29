"""E-484 A4. AI safety gate not yet passed; human review required (DR-25)."""
import json
s=open("run_E484_A3.py").read(); exec(compile(s.split("json.dump(A3,open(")[0],"run_E484_A3.py","exec")); A4={}
q=math.pi*.25/4; edges=2*(2*3.85+math.pi*(3.85+4*.5/(3*math.pi)))*q   # two flat ends: two upright edges and the half-circle top edge, quarter-round 0.5 m
A4["control_grid_over_hand_with_edges"]=round(c/(hand+edges),3); A4["control"]="PASS" if abs(c/(hand+edges)-1)<=.03 else "FAIL"
d=t3/(8*dig_t); T8=setn(T3,{"T3":{"low":.7*d,"mid":d,"high":2*d}})
A4["eight_diggers"]={nm:fits(round(sched(T8,k,t,m)[0])) for nm,(k,t,m) in {"low":("low",2,1),"middle":("mid",2,1),"high":("high",2,1),"middle, all twice as long":("mid",2,2),"middle, one team lost":("mid",1,1),"high, one team lost":("high",1,1)}.items()}
A4["rows_middle"]=sched(T8,"mid")[1]; A4["order_faults"]=order(T8); A4["digger_mass_kg"]=8*66
A4["share_covered_day_229"]=round((229-151)/d,2)
json.dump(A4,open("results_E484_A4.json","w"),indent=1); print(json.dumps({k:v for k,v in A4.items() if k!="rows_middle"},indent=1)); print(A4["rows_middle"][-9:])
