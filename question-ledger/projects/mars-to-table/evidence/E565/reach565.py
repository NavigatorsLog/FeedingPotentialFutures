"""E-565: the escape lamps at their new places, reached as in E-563 (run from e563w). AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, os, re
os.environ["CLOUDS"] = "/home/claude/e565w/clouds"; sys.argv = ["x", "inputs_E563_A8.json", "o"]; exec(open("reach563_A10.py").read().split("def main")[0]); R = json.load(open("/home/claude/e564w/reach_E563_on_GV_again.json")); CL += .01
L = json.loads(re.search(r"LAMPS = (\[\[.*?\]\]);", open("/home/claude/e565w/lampspots_final.js").read(), re.S)[1]); n = 0
for g, r in R["rooms"].items():
    T = cKDTree(cloud(g)[0]); new = []
    for l in L:
        if l[0] != g: continue
        t = [round(l[1], 2), round(l[2] - .02, 2), round(l[3] - (.075 * (1 if l[3] > 0 else -1) if l[4] == "end" else 0), 2)]; new.append(dict(id="escape lamps", at_=t, new=0, **best(T, t))); n += 1
    r["things"] = [x for x in r["things"] if x["id"] != "escape lamps"] + new; bad = [(x["at_"], b) for x in new for b in B if not x[b]]; import collections; print(g, len(new), "lamps; not reached", bad, collections.Counter((b, x[b]["way"]) for x in new for b in B if x[b]), flush=True)
json.dump(R, open("/home/claude/e565w/reach_E563_on_GW.json", "w"), indent=1); print(n)
