"""E-567 rule 9, second look (A4): how far is any cable and any tray from something that carries it, measured on the finished layout and not by the program that set the clips? python3 held567.py LAYOUT OUT [plant]   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,numpy as np
L=json.load(open(sys.argv[1])); B=L["boxes"]; 
if "plant" in sys.argv: B=[b for b in B if not(b["role"]=="hold" and b["id"].startswith("LT-C1-07 clip"))]; t=next(t for t in L["tubes"] if t["id"]=="NIT-C1" or t["id"]=="AT-C1-425"); B=[b for b in B if not b["id"].startswith(t["id"]+" clip")]; print("planted: clips of",t["id"])
C=np.array([b["c"] for b in B]); H=np.array([b["h"] for b in B]); role=np.array([b["role"] for b in B]); ids=[b["id"] for b in B]
def d(p,k): return np.linalg.norm(np.maximum(0,abs(p-C[k])-H[k]),axis=1)
def walk(P,st=.02):
    o=[];
    for a,b in zip(P,P[1:]): a,b=np.array(a,float),np.array(b,float); n=max(1,int(np.ceil(np.linalg.norm(b-a)/st))); o+=[a+(b-a)*i/n for i in range(n)]
    return o+[np.array(P[-1],float)]
def longest(s,held):   # the longest stretch between two held points, ends count as held
    at=[0.]+[x for x,h in zip(s,held) if h]+[s[-1]]; return max(b-a for a,b in zip(at,at[1:]))
def where(w,s,held):
    at=[(0.,w[0])]+[(x,p) for x,p,h in zip(s,w,held) if h]+[(s[-1],w[-1])]; i=int(np.argmax([b[0]-a[0] for a,b in zip(at,at[1:])])); return at[i][1].round(2).tolist(),at[i+1][1].round(2).tolist()
R={}; WH={}
for t in L["tubes"]:
    w=walk(t["P"]); s=np.r_[0,np.cumsum([np.linalg.norm(b-a) for a,b in zip(w,w[1:])])]; k=np.array([r in("tray","lamp","sensor","socket") or r=="hold" for r in role]); held=[bool((d(p,k)<t["r"]+.012).any()) or bool(t.get("hole")) and abs(p[0]-t["hole"][0])<.06 and abs(p[2]-t["hole"][1])<.06 and abs(p[1]+.03)<.05 for p in w]; R[t["id"]]=round(float(longest(s,held)),2); WH[t["id"]]=where(w,s,held)
T={}
for n,t in L["trays"].items():
    w=walk(t["way"]); s=np.r_[0,np.cumsum([np.linalg.norm(b-a) for a,b in zip(w,w[1:])])]; own=np.array([i.split("#")[0]==n and r=="tray" for i,r in zip(ids,role)]); k=np.array([(r=="hold" or r=="tray" and not o) for r,o in zip(role,own)]); rr=max(t["w"]/2,t["h"])+.03; held=[bool((d(p,k)<rr).any()) for p in w]; WH[n]=where(w,s,held); T[n]=dict(longest=round(float(longest(s,held)),2),length=round(float(s[-1]),2),held_points=int(sum(held)))
bad=[(k,v) for k,v in R.items() if v>1.15]+[(k,v["longest"]) for k,v in T.items() if v["longest"]>2.5]
json.dump(dict(_about="E-567 rule 9, second look. AI safety gate not yet passed; human review required (DR-25).",cables_longest_m=max(R.values()),trays=T,too_far=bad,cables=R),open(sys.argv[2],"w"),indent=0); print("longest free stretch of a cable",sorted(((v,k) for k,v in R.items()),reverse=True)[:6]); print("trays",{k:v["longest"] for k,v in T.items()}); [print("  ",b,WH[b[0]]) for b in bad]; print("too far:",len(bad),"PASS" if not bad else "FAIL")
