"""E-484 A2. AI safety gate not yet passed; human review required (DR-25)."""
import json
s=open("run_E484_A1.py").read(); exec(compile(s.split("json.dump(R,open(")[0],"run_E484_A1.py","exec"))
T3=setn(T2,{"U3":{"needs":["U4"],"low":22,"mid":22,"high":28}}); Z={"order_faults":order(T3)}
Z["days"]={}
for nm,(k,t,m) in {"low":("low",2,1),"middle":("mid",2,1),"high":("high",2,1),"middle, all twice as long":("mid",2,2),"middle, one team lost":("mid",1,1),"high, one team lost":("high",1,1)}.items(): e,_=sched(T3,k,t,m); Z["days"][nm]={"days":round(e),"within_30pct":e<=353.5,"within_505":e<=505,"within_648":e<=648}
Z["rows_middle"]=sched(T3,"mid")[1]; Z["levers"]={nm:{k:run(k,T=T3,**a) for k in("mid","high")} for nm,a in(("as planned",{}),("8 diggers",dict(diggers=8)),("12 diggers",dict(diggers=12)),("8 diggers and 2 cranes",dict(diggers=8,cranes=2)),("slower diggers",dict(rate=10/14)))}
json.dump(Z,open("results_E484_A2.json","w"),indent=1); print(json.dumps({k:v for k,v in Z.items() if k!="rows_middle"},indent=1)); print(Z["rows_middle"][-10:])
