"""E-563 A3: what the jaws and the shelf edge have to carry. AI safety gate not yet passed; human review required (DR-25)."""
import json,sys
I=json.load(open("inputs_E563.json")); R=json.load(open("results_E563.json")); fy=I["alloy"]["v"]["fy_MPa"]; sho=I["bodies_in"]["v"]["tall man"][1]*.0254; a=.030; t=.0015; Z=(a**4-(a-2*t)**4)/12/(a/2); L=.608; o={"_about":"E-563 A3. AI safety gate not yet passed; human review required (DR-25)."}
for n,H in (("two treads",.6),("four treads",1.2),("high step",2.45)):
    lo,up=.11,(2.24 if n=="high step" and "A4" in sys.argv else 1.25); r={}
    for w,F,h in (("300 N at the shoulder",300,H+sho),("890 N at the post",890,H+.95)):
        u=F*(h-lo)/(up-lo); b=u-F; r[w]=dict(upper_jaw_N=round(u),lower_jaw_N=round(b),shelf_edge_MPa=round(u*L/4/Z/1e6))
    r["ok"]=r["300 N at the shoulder"]["shelf_edge_MPa"]<fy/1.5 and r["890 N at the post"]["shelf_edge_MPa"]<fy; r["kg_with_jaws"]=round(R["steps"][n]["kg"]-.6+1.6,1); r["loose_step_tips_at_N"]=R["steps"][n]["tips_free_N"]; o[n]=r
json.dump(o,open("jaws_E563_A4.json" if "A4" in sys.argv else "jaws_E563.json","w"),indent=1); print({k:(v["ok"],v["890 N at the post"],v["300 N at the shoulder"]) for k,v in o.items() if k!="_about"})
