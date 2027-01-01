"""E-564: the places of E-563 that the second judge refused on the new model are looked for again, 3 cm further from everything. AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, os
os.environ["CLOUDS"] = "/home/claude/e564w/clouds"; sys.argv = ["x", "inputs_E563_A8.json", "o"]; exec(open("reach563_A10.py").read().split("def main")[0]); F = "/home/claude/e564w/reach_E563_on_GV.json"; R = json.load(open(F)); CL += .03
for g, r in R["rooms"].items():
    T = cKDTree(cloud(g)[0])
    for x in r["things"]:
        if x["id"] in ("air valves, plug, on the drives", "wall lamps, top plug, hatch side"):
            o = {b: x[b] and x[b]["at"] for b in B}; x.update(best(T, x["at_"])); print(g, x["id"], x["at_"], o, "->", {b: x[b] and (x[b]["way"], x[b]["h"], x[b]["at"]) for b in B})
json.dump(R, open("/home/claude/e564w/reach_E563_on_GV_again.json", "w"), indent=1)
