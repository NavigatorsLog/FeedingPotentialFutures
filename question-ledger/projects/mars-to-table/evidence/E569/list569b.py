"""E-569: the list again with what below.json draws. python3 list569b.py OUT.json [without TAG ...]   AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,re,io,contextlib
out=sys.argv[1]; wo=sys.argv[3:]; D=json.load(open("/home/claude/e502_walk/src/below.json"))["G1"]; tags={x[0] for k in("tubes","boxes","cyls") for x in D[k]}
sys.argv=["x","/tmp/list_x.json"]; 
with contextlib.redirect_stdout(io.StringIO()): exec(open("list569.py").read())
new=set()
for t in tags:
    t=re.sub(r"-Gn-B(\d?)$",lambda m:"-Gn-A"+m[1],t) if t not in C else t
    if t in C: new.add(t)
new|={"CMB-Gn","PCV-CW-Gn-A","CYL-N2-Gn-A","VO-DB-Gn-A","TK-DB-Gn-A","FPV-CW-Gn-A1","FPV-CW-Gn-A2"}; told={"HX-Gn-E","BDD-Gn-A","BDD-Gn-B","HTT-Gn","TSL-Gn-340"}
for t in new: T.setdefault(t,"placed in E-569")
for t in told: T[t]="D-430 says where: inside the cooler or on the pipes"
for t in wo: T.pop(t,None)
g1="RP-Gn TK-HL-Gn HW-Gn-01 HW-Gn-02 HW-Gn-03 HS-Gn-353 TSL-Gn-350 CMB-Gn TK-DB-Gn-A CYL-N2-Gn-A PCV-CW-Gn-A FPV-CW-Gn-A1 FPV-CW-Gn-A2 VO-DB-Gn-A FPV-NS-Gn FPV-CD-Gn VB-CD-Gn TK-CW-Gn-A TK-CW-Gn-B PSV-Gn-306 PSV-Gn-316 TK-CT-Gn CW-Gn-23 CW-Gn-24 LS-Gn-305 LS-Gn-315 FS-Gn-307 FS-Gn-317 TS-Gn-308 TS-Gn-318 TCV-Gn-321 AT-Gn-109 AT-Gn-144 AT-Gn-154 AT-Gn-362 FS-Gn-135 TSH-Gn-134 TSH-Gn-136 FL-WM-Gn FS-WM-Gn HV-PSV-Gn-02 HV-PSV-Gn-03 HS-Gn-361 KIT-CO2-Gn V-CO2-Gn XV-CO2-Gn FCV-Gn-106 RO-CO2-Gn CV-CO2-Gn HX-Gn-E HTR-Gn BDD-Gn-A BDD-Gn-B HTT-Gn TSL-Gn-340".split()
assert all(t in C for t in g1),[t for t in g1 if t not in C]
k=("machine","line","valve","sensor","handle"); inn=[t for t,v in C.items() if v["cls"] in k]; miss=[t for t in inn if t not in T]; r=dict(things=len(inn),there=len(inn)-len(miss),missing=miss,group1=len(g1),group1_left=[t for t in g1 if t not in T],outside_left=[t for t,v in C.items() if v["cls"]=="outside" and t not in T],by_class={c:[sum(C[t]["cls"]==c for t in inn),sum(C[t]["cls"]==c for t in miss)] for c in k})
json.dump(r,open(out,"w"),indent=1); print({a:(b if not isinstance(b,list) else (len(b),b)) for a,b in r.items()})
