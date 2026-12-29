"""E-484: the A1 item 4 case 'soil after start-up instead of beside it', named in A1 but left out of its script. Run after A4, eight diggers.
AI safety gate not yet passed; human review required (DR-25)."""
import json
s=open("run_E484_A4.py").read(); exec(compile(s.split("json.dump(A4,open(")[0],"run_E484_A4.py","exec")); A5={}
for nm,n in (("soil waits for the leak hold",["T1","U3"]),("soil waits for the whole start-up",["T1","U8"])):
    T=setn(T8,{"T3":{"needs":n}}); A5[nm]={k:fits(round(sched(T,k)[0])) for k in("low","mid","high")}; A5[nm]["order_faults"]=order(T)
json.dump(A5,open("results_E484_A5.json","w"),indent=1); print(json.dumps(A5,indent=1))
