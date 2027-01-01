import sys,json; sys.argv=["x","inputs_E563_A8.json","o"]; exec(open("reach563_A10.py").read().split("def main")[0]); R=json.load(open("results_E563_A8.json"))
for g,r in R["rooms"].items():
    T=cKDTree(cloud(g)[0])
    for x in r["things"]:
        if x["id"]=="air valves, plug, on the drives": o={b:x[b]["at"] for b in B}; x.update(best(T,x["at_"])); print(g,x["at_"],o,"->",{b:x[b] and (x[b]["way"],x[b]["h"],x[b]["at"]) for b in B})
json.dump(R,open("results_E563_A10.json","w"),indent=1)
