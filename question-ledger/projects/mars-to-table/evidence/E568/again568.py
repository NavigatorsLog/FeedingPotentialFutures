"""E-568: places of E-563 that the second judge refused are looked for again, 3 cm further from everything, with the rule that a person must get there. python3 again568.py IN OUT   AI safety gate not yet passed; human review required (DR-25)."""
import sys,json,os
os.environ.update(CLOUDS="/home/claude/e568w/clouds_new",DUMP="/tmp/dl_568",JOINRULE="1"); F,O=map(os.path.abspath,sys.argv[1:3]); os.chdir("/home/claude/e563w"); sys.path.insert(0,"/home/claude/e563w"); sys.argv=["x","inputs_E568.json","o"]; exec(open("reach563_A8.py").read().split("def main")[0]); exec(open("/home/claude/e568w/joinrule.py").read()); R=json.load(open(F)); CL+=.03
for g,r in R["rooms"].items():
    T=cKDTree(cloud(g)[0]); JOIN(g)
    for x in r["things"]:
        if x["id"] in("air valves, plug, on the drives","wall lamps, top plug, hatch side"):
            o={b:x[b] and x[b]["at"] for b in B}; x.update(best(T,x["at_"])); print(g,x["id"],x["at_"],o,"->",{b:x[b] and (x[b]["way"],x[b]["h"],x[b]["at"]) for b in B})
json.dump(R,open(O,"w"),indent=1)
