"""E-563 A2: the two air valves of each room at their near face"""
import sys,json; rf,out=sys.argv[1:3]; sys.argv=["x","inputs_E563.json","o"]; exec(open("reach563.py").read().split("def main")[0]); ARM=.05; R=json.load(open(rf))
for g,r in R["rooms"].items():
    T=cKDTree(cloud(g)[0])
    for x in r["things"]:
        if x["id"]=="air valves, the valve itself":
            s=1 if x["at_"][0]>0 else -1; t=[s*.59,2.10,-8.29] if x["at_"][2]>-8.35 else [s*.64,1.78,-8.41]; x["at_"]=t; x.update(best(T,t)); print(g,t,{b:x[b] and (x[b]["way"],x[b]["h"],x[b]["at"]) for b in B})
json.dump(R,open(out,"w"),indent=1)
