"""E-563: what the new pieces weigh. Lengths from the 3D model's lists, weights a metre by guess where marked [CL]. AI safety gate not yet passed; human review required (DR-25)."""
import json,math
J=json.load(open("jaws_E563_A4.json")); D=json.load(open("results_E563_A10.json"))["drivers"]; C=json.load(open("/home/claude/e502_walk/src/cables.json")); O=json.load(open("/home/claude/e502_walk/src_before_E563/cables.json"))
L=lambda P:sum(math.dist(a,b) for a,b in zip(P,P[1:]))/1000
def metres(c,bit): return {r:sum(L(t[1]) for t in c["tubes"] if t[3]==r and (len(t)<5 or t[4]&bit)) for r in (1,2)}
alu=2700; tube=lambda d,t:math.pi*(d-t)*t*alu
o={"_about":"E-563. AI safety gate not yet passed; human review required (DR-25).","rooms":{}}
for i,g in enumerate(("G1","G2","G3","G4")):
    a,b=metres(C,1<<i),metres(O,1<<i); r={}
    r["step of two treads"]=J["two treads"]["kg_with_jaws"]; r["step of four treads"]=J["four treads"]["kg_with_jaws"]; r["pole and head [CL]"]=3.5; r["five rails"]=round(5*(1.37*tube(.028,.002)+.3),1); r["runners of the top lamps, angle 30 x 20 x 1.5"]=round(16*4.83*.0485*.0015*alu,1); r["56 joints with plug between lamp pieces [CL]"]=5.6
    r["frames for the drivers, 0.15 kg a place [CL]"]=round(.15*(36 if D[g]["units"]<=36 else 72),1); r["twist bases, rods, posts, plug bars [CL]"]=4.5; r["more cable"]=round((a[1]-b[1])*.35+(a[2]-b[2])*.06,1); r["_cable_m_more"]=[round(a[1]-b[1],1),round(a[2]-b[2],1)]; r["total"]=round(sum(v for k,v in r.items() if not k.startswith("_")),1); o["rooms"][g]=r
o["high step, one for the base"]=J["high step"]["kg_with_jaws"]; t=sum(r["total"] for r in o["rooms"].values())+o["high step, one for the base"]; o["total_t"]=[round(t/1000,2),round(1.6*t/1000,2)]; o["lamp drivers, not new: in the lamp weights of C-131"]={g:D[g]["kg"] for g in D}
json.dump(o,open("mass_E563.json","w"),indent=1,ensure_ascii=False); print(json.dumps(o["rooms"]["G4"],indent=0),o["total_t"])
