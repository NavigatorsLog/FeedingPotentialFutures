"""E-566: every rule in one place, with the planted faults. python3 judge566.py DUMP OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,subprocess,re,numpy as np
DL,OUT=sys.argv[1:3]; O={}; SV="/home/claude/e502_walk/src/services.json"
def lst(dl,sv=SV): subprocess.run(["python3","list566.py",dl,sv,"/tmp/l566.json"],capture_output=True); R=json.load(open("/tmp/l566.json")); return sorted(k for k,v in R.items() if not v["there"]),R
miss,R=lst(DL); known=["CS-C1","WT-C1","PL-C1","MX-C1","DH-C1","HW-C1","CO-C1","HOB-C1","PC-C1-1","VP-C1","HD-C1","SAN-C1","DW-C1","HWS-C1","BIN-R-C1","INV-GAL-C1","MUSH-C1","BR-C1","TOX-C1","NIT-C1","ML-C1","DC-C1","RS-C1","TH-C1"]; B={k for k,v in json.load(open("list_before.json")).items() if v["there"]}
O["1 complete"]=dict(asked=len(R),missing=miss,control_24_known=all(k in B for k in known),passes=not miss and all(k in B for k in known))
# the valves really are where the list says: triangles of the small valves round each place
A=np.load(f"{DL}/C1.npy"); J=json.load(open(f"{DL}/C1.json")); part=np.repeat([m["part"] for m in J["meshes"]],[m["n"] for m in J["meshes"]]); V=A[np.isin(part,["VLV-C1","VENT-C1"])].reshape(-1,3); D=json.load(open("drawn_E566.json")); C=json.load(open("classes_E566.json"))["tags"]; far={k:round(float(np.linalg.norm(V-np.array(p),axis=1).min()),3) for k,p in D.items() if C.get(k,{}).get("cls")=="valve" and k!="DMP-C1-02"}; O["1 valves drawn where listed"]=dict(n=len(far),worst_m=max(far.values()),passes=max(far.values())<.08)
K=json.load(open("classes_E566.json"))["tags"]; sheets=set()
import glob
for f in glob.glob('/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/D-*.json'):
    if 'D-450' in f or 'D-428' in f: continue
    for t in json.load(open(f))['texts']: sheets|=set(re.findall(r'\b[A-Z][A-Z0-9]*(?:-[A-Z0-9]+)*-C1(?:-[0-9A-Z]+)*\b',t['text']))
O["planted: one tag dropped from the list"]=dict(caught=sorted(sheets-(set(K)-{"SCR-C1"}))[:3],passes="SCR-C1" in sheets-(set(K)-{"SCR-C1"}))
P=json.load(open("place_E566.json")); O["3 floor"]=dict(places=P["chosen"],passes=all(P["chosen"].values())); O["3 as it was"]=P["as today"]; O["planted: nitrifier before the burner"]=dict(result=P["planted: nitrifier before the burner door"],passes=not P["planted: nitrifier before the burner door"]["TOX-C1"])
r=json.load(open("reach_4.json")); O["3 reach"]=dict(places=len(r["R"]),fails=r["fails"],highest_step={w:max([v[w]["step_m"] for v in r["R"].values() if v[w]["step_m"]!="kneels"]) for w in("short woman","tall man")},kneels=[k for k,v in r["R"].items() if v["short woman"]["step_m"]=="kneels"],passes=not r["fails"]); O["3 reach, first try"]=json.load(open("reach_1.json"))["fails"]
v=json.load(open("vents_e566w.json")); w=json.load(open("vents_e565w.json")); heads=lambda q:{s:{n:[round(h["above_m"],2) for h in l] for n,l in x.items()} for s,x in q.items()}; O["6 vents"]=dict(now=heads(v),before=heads(w),passes=all(len(x["C1"])==5 and min(h["above_m"] for l in x.values() for h in l)>0 for x in v.values())); q=json.loads(json.dumps(v)); q["mars"]["C1"].pop(); O["planted: a relief that ends in the room"]=dict(passes=not all(len(x["C1"])==5 for x in q.values()))
c=json.load(open("check_E566.json")); O["4 air"]=c["air"]; O["5 arrestor"]=c["arrestor"]; O["7 food"]=c["food"]; f=json.load(open("floor_E566.json")); O["8 floor"]=dict(f["four posts, at most 100 mm high"],passes=not f["four posts, at most 100 mm high"]["fails"]); O["8 what E-537 left out"]=f["E-537 with the nitrifier it left out"]; O["9 weight"]=c["weight"]
F=json.load(open("floats.json"))["apart"]; B0=json.load(open("floats_before.json"))["apart"]; O["2 nothing new floats"]=dict(now=len(F),before=len(B0),passes=len(F)<=len(B0))
OK=json.load(open("touch_allowed_E566.json")); bad=[(t["item"],t["other"],t["mm"]) for t in json.load(open("fit_4.json")) if t["part"]!=t["other"] and "|".join(sorted((t["part"],t["other"]))) not in OK]; O["2 fits"]=dict(shapes=267,touches_that_are_not_joints=bad,passes=not bad)
json.dump(O,open(OUT,"w"),indent=1,default=float)
for k,x in O.items():
    if isinstance(x,dict) and ("passes" in x or "pass" in x): print("PASS" if x.get("passes",x.get("pass")) else "FAIL",k)
