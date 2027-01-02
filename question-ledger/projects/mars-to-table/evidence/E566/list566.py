"""E-566 rule 1: which machines, lines and valves of the commons are in the 3D model? python3 list566.py DUMP SERVICES.json OUT.json [without TAG]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,re,collections
DL,SV,OUT=sys.argv[1:4]; K=json.load(open("classes_E566.json")); J=json.load(open(f"{DL}/C1.json")); parts={(m["part"] or "") for m in J["meshes"]}; L=json.load(open(SV)); ids={e[0] for k in("C1","sp") for e in L[k]}|{x["id"] for x in J.get("lines",[]) if x.get("id")}
try: ids|=set(json.load(open("drawn_E566.json")))   # tags that the new model draws inside a bigger part, with their place
except FileNotFoundError: pass
R={}
for k,v in K["tags"].items():
    a=K["alias"].get(k,k)
    if v["cls"] in("body","line","valve"): R[k]=dict(cls=v["cls"],there=(a in parts or k in parts or k in ids),sheets=v["sheets"])
c=collections.Counter((r["cls"],r["there"]) for r in R.values()); print({f"{a} {'there' if b else 'MISSING'}":n for (a,b),n in sorted(c.items())})
for cl in("body","line","valve"): print(cl,"missing:"," ".join(k for k,r in R.items() if r["cls"]==cl and not r["there"]))
json.dump(R,open(OUT,"w"),indent=1)
