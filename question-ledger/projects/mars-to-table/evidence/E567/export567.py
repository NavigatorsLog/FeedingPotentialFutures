"""E-567: the judged pieces as one short list for the 3D model. python3 export567.py LAYOUT.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
L=json.load(open(sys.argv[1])); Q=json.load(open("size_E567.json"))["options"]["S2O"]["fill"]; mm=lambda v:[round(1000*float(x),1) for x in v]; RO=dict(tray=0,hold=3,sensor=4,socket=5,lamp=6); B=[];T=[]
for b in L["boxes"]:
    if b["role"]!="tray": B.append([mm(b["c"]),mm(b["h"]),RO[b["role"]],("clip" if " clip" in b["id"] else "BL-C1" if b["id"]=="FCU-C1 plug" else b["id"].split(" ")[0].split("#")[0])]); continue
    k=b["id"].split("#")[0]; c,h=np.array(b["c"]),np.array(b["h"]); a=int(np.argmax(h)); w=int(np.argmax([0 if i==a else h[i] for i in range(3)])); t=3-a-w; f=Q[k]
    if k=="K": B.append([mm(c),mm(h),0,k]); continue   # closed steel channel behind the cooking line
    for s in(-1,1): q=c.copy(); q[w]+=s*(h[w]-.0015); g=h.copy(); g[w]=.0015; B.append([mm(q),mm(g),0,k])   # a tray: two sides and a floor, the cables in it, a wall between power and signals
    q=c.copy(); q[t]-=h[t]-.0015; g=h.copy(); g[t]=.0015; B.append([mm(q),mm(g),0,k]); tot=max(f["power_cm2"]+f["signal_cm2"],1e-6); inn=h[w]-.003; x=-inn
    for role,n in((1,f["power_cm2"]),(2,f["signal_cm2"])):
        if n<=0: continue
        wd=2*inn*n/tot; q=c.copy(); q[w]+=x+wd/2; q[t]-=h[t]*.35; g=h.copy(); g[w]=wd/2-.002; g[t]=h[t]*.45; B.append([mm(q),mm(g),role,k]); x+=wd
    if f["power_cm2"] and f["signal_cm2"]: q=c.copy(); q[w]+=-inn+2*inn*f["power_cm2"]/tot; g=h.copy(); g[w]=.0008; B.append([mm(q),mm(g),0,k])
seen=set()
for t in L["tubes"]:
    if t.get("hole"): x,z=t["hole"]; B.append([mm((x,-.035,z)),mm((.022,.045,.022)),7,t["id"]])
    T.append([t["id"].split(" ")[0],[mm(p) for p in t["P"]],round(1000*t["r"],1),{"signal":1,"drive":1,"ac":2,"feed":2}.get(t["kind"],0) if not(t["id"]=="E-GAL-C1 link") else 2])
json.dump(dict(_about="E-567, D-429. AI safety gate not yet passed; human review required (DR-25).",boxes=B,tubes=T),open(sys.argv[2],"w"),separators=(",",":")); print(len(B),"boxes",len(T),"tubes")
