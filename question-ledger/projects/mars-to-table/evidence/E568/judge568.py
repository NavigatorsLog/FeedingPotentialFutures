"""E-568 (A2): the room test of E-561 on the new layout: 10 mm free of everything, room for robot, lifts, doors and people; new here: the way behind the end racks is a way for people. python3 judge568.py DUMP layout OUT [plant] [G1,..]   AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,numpy as np
sys.path.insert(0,"/home/claude/e561w"); sys.path.insert(0,"/home/claude/e544w"); import judge561 as J
J.DL=sys.argv[1]; L=json.load(open(sys.argv[2])); OUT=sys.argv[3]; old=J.moving
J.moving=lambda s: old(s)+[("way behind the end rack, right",(2.72,.03,6.85),(3.20,2.03,7.50)),("way behind the end rack, left",(-3.20,.03,6.85),(-2.72,2.03,7.50))]
f=lambda b:dict(b,c=np.array(b["c"]),h=np.array(b["h"]),ax=None if b["ax"] is None else np.array(b["ax"]))
B=[f(b) for b in L["boxes"]]; T=[dict(t,P=np.array(t["P"])) for t in L["tubes"]]
if "plant" in sys.argv: B.append(f(dict(id="PLANTED clip in the new way",c=[2.95,1.5,7.2],h=[.2,.006,.006],ax=None,role="hold",touch=[])))
o={"_about":"E-568 rule 2. AI safety gate not yet passed; human review required (DR-25)."}; ok=True; OWN=["CBL-Gn","CBT-Gn","PNL-HV-Gn"]   # the old cables and trays of the dump are not judged against the new ones
for x in B+T: x["touch"]=list(x.get("touch",[]))+OWN
def own(B,T):
    bad=J.own([b for b in B if b["role"]!="hold"],T)   # cables with cables and trays, as before
    for b in B:
        if b["role"]!="hold": continue
        for t in T:
            if b["id"] in(t["id"]+" clip",f"channel {t['id']}"): continue
            W=t["P"]; z=np.concatenate([p+(q-p)*np.linspace(0,1,max(2,int(np.linalg.norm(q-p)/.008)))[:,None] for p,q in zip(W,W[1:])]); d=J.sd(b["c"],b["h"],b["ax"],z); m=int(d.argmin())
            if d[m]-t["r"]<.001: bad.append([t["id"],b["id"],round(1000*float(d[m]-t["r"]),1),z[m].round(2).tolist()])
    return bad
for s in (sys.argv[-1].split(",") if sys.argv[-1].startswith("G") else ("G1","G2","G3","G4")):
    k=1<<(int(s[1])-1); b=[x for x in B if x.get("rooms",15)&k]; t=[x for x in T if x.get("only",15)&k]; w=own(b,t); o[s]=J.room(s,b,t); o[s]["among themselves"]=w; print(s,o[s]["pieces"],"nearest",o[s]["nearest_mm"],"bad",len(o[s]["bad"]),"own",len(w),flush=True); [print("   ",x) for x in o[s]["bad"][:30]+w[:20]]; ok&=not o[s]["bad"] and not w
if "before" in sys.argv:   # the same test on the old layout: what it finds there was there before and is named in the amendment
    O=json.load(open(sys.argv[sys.argv.index("before")+1])); key=lambda x:(x[0],x[1]); ok=True
    for s in("G1","G2","G3","G4"):
        if s in o: n=[x for k in("bad","among themselves") for x in o[s][k] if key(x) not in {key(y) for z in("bad","among themselves") for y in O[s][z]}]; o[s]["new"]=n; ok&=not n; print(s,"new faults:",len(n),n[:10])
o["pass"]=ok; json.dump(o,open(OUT,"w"),indent=1,default=str); print("PASS" if ok else "FAIL")
