"""E-568 (A2): clips of the four rooms in one list, each with the rooms it goes for; writes layout568_held.json and the walkthrough's src/cables.json. python3 merge568.py [write]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys
L=json.load(open("layout568.json")); R=["tray","power","signal","hold","panel"]; K={}
for n,g in enumerate(("G1","G2","G3","G4")):
    o=json.load(open("clips.json" if g=="G1" else f"clips_{g}.json"))[g]
    for h in o: k=(h["id"],tuple(round(x,3) for x in h["c"]),tuple(round(x,3) for x in h["h"])); K.setdefault(k,dict(h,rooms=0)); K[k]["rooms"]|=1<<n
H=list(K.values()); L["boxes"]+=[{k:v for k,v in h.items() if k!="l"} for h in H]; json.dump(L,open("layout568_held.json","w"))
alu=2700.; W={}
for n,g in enumerate(("G1","G2","G3","G4")):
    kg=0.; c=0; B=[]
    for h in H:
        if not h["rooms"]&1<<n: continue
        a,b,d=sorted(h["h"]); v=8*a*b*d
        if not h.get("ch") and abs(a-.010)<1e-6: v*=(.02**2-.016**2)/.02**2   # a 20 mm tube, 2 mm wall
        kg+=v*alu; B+=[] if h.get("ch") else [h]
    bent=sum(a["id"]==b["id"] and all(abs(x-y)<=p+q+.004 for x,y,p,q in zip(a["c"],b["c"],a["h"],b["h"])) for a,b in zip(B,B[1:])); c=len(B)-bent   # an angled bar is two pieces that meet, and carries one clip
    W[g]=dict(clips=c,bent_bars=bent,bars_and_channels_kg=round(kg,1),clips_kg=round(.015*c,1))
W["fan channels, every room, kg"]=round(sum(8*b["h"][0]*b["h"][1]*b["h"][2]*alu for b in L["boxes"] if b["id"].startswith("channel fan")),1); print(W); json.dump(W,open("weight568.json","w"),indent=1); print(len(H),"pieces;",sum(h["rooms"]==15 for h in H),"the same in all four rooms")
if "write" in sys.argv:
    S=json.load(open("src_before/cables.json")); i=lambda v:[int(x) if x==int(x) else x for x in v]; r=lambda v,k=1:i([round(1000*x,k) for x in v]); B=S["boxes"][:]
    for b in L["boxes"][len(B):]: B.append([r(b["c"]),r(b["h"]),None,R.index(b["role"])]+([b["rooms"]] if b.get("rooms",15)!=15 else []))
    T=[[t["id"],[r(p,0) for p in t["P"]],round(1000*t["r"],1),R.index(t["role"])]+([t["only"]] if "only" in t else []) for t in L["tubes"]]; A=S["_about"].split(" AI safety")[0]+" E-568: the cables of the end lamps go over the heads, the carbon monoxide alarm of the outside heater hangs at breathing height, and every cable has clips or a channel."
    json.dump({"_about":A+" AI safety gate not yet passed; human review required (DR-25).","boxes":B,"tubes":T},open("/home/claude/e502_walk/src/cables.json","w"),separators=(",",":")); import os; print(os.path.getsize("/home/claude/e502_walk/src/cables.json"))
