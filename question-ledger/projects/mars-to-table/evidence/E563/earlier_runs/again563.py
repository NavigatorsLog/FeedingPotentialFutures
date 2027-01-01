"""E-563 A1: only the refused places, searched again with more room round the arm"""
import sys,json; rf,jf,out=sys.argv[1:4]; sys.argv=["x","inputs_E563.json","o"]; exec(open("reach563.py").read().split("def main")[0]); ARM=.05
R=json.load(open(rf)); J=json.load(open(jf)); STD=dict(ST)
for g,r in J["rooms"].items():
    P,N=cloud(g); T=cKDTree(P)
    for i,t,b,w,o in r["refused_list"]:
        for x in R["rooms"][g]["things"]:
            if x["id"]==i and x["at_"]==t: old=x[b]; x[b]=best(T,t)[b]; print(g,i,t,b,(old["way"],old["h"],old["at"]),"->",x[b] and (x[b]["way"],x[b]["h"],x[b]["at"]))
json.dump(R,open(out,"w"),indent=1)
