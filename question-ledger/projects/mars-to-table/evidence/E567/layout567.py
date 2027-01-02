"""E-567: from ways on the grid to pieces with exact places: trays with a wall in them, cables, sensor bodies, lamps, hangers and clips. python3 layout567.py ROUTES.json SIZES.json OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,math,numpy as np
from scipy.spatial import cKDTree
R=json.load(open(sys.argv[1])); Q=json.load(open(sys.argv[2]))["options"]["S2O"]; P=json.load(open("places_E567.json")); LM=json.load(open("lamps_E567.json")); CC=.03; AX,LIN=1.275,3.70
def snap(w,end,start=None):   # the grid is 3 cm wide: pull the runs next to the two ends onto the true places
    w=[list(map(float,p)) for p in w]
    for E,seq in((end,range(len(w)-1,-1,-1)),(start,range(len(w)))):
        if E is None: continue
        for a in range(3):
            ref=w[seq[0]][a]
            if abs(ref-E[a])>.5*CC+.02: continue
            for i in seq:
                if abs(w[i][a]-ref)>1e-6: break
                w[i][a]=E[a]
    o=[w[0]]
    for p in w[1:]:
        if np.linalg.norm(np.subtract(p,o[-1]))>.004: o.append(p)
    k=1
    while k<len(o)-1:   # no points in the middle of a straight run
        a,b,c=map(np.array,o[k-1:k+2]); u,v=(b-a)/np.linalg.norm(b-a),(c-b)/np.linalg.norm(c-b)
        if u@v>.9995: o.pop(k)
        else: k+=1
    return [[round(float(x),4) for x in p] for p in o]
TOUCH={"HS-C1-361":["PNL-C1"]}   # lies on the panel, held by a clip
B,T=[],[]; box=lambda id,c,h,role,touch=(),ax=None: B.append(dict(id=id,c=[round(float(x),4) for x in c],h=[round(float(x),4) for x in h],ax=ax,role=role,touch=list(touch)))
W={k:f["width_mm"]/1000 for k,f in Q["fill"].items()}; TY={}
for k,t in R["trays"].items():
    if t.get("of"): W[k]=t["w"]
    w=snap(t["way"],t["way"][-1]) if k in("W","U","UK") else t["way"]; w=[np.array(p,float) for p in w]; b=max(W[k],.05); h=.025 if k[0] in"RL" else .015; TY[k]=dict(w=b,h=h,way=[p.tolist() for p in w])
    for n,(p,q) in enumerate(zip(w,w[1:])):
        d=q-p; a=int(np.argmax(abs(d))); L=abs(d[a]); c=(p+q)/2; H=np.zeros(3); H[a]=L/2+h
        if k=="K": H[[i for i in(0,1,2) if i!=a]]=(.02,.04) if a==2 else .025
        elif a==1: H[0],H[2]=b/2,h
        elif a==2: H[0],H[1]=b/2,h
        else: H[2],H[1]=b/2,h
        box(f"{k}#{n}",c,H,"tray",["PNL-C1"] if n==0 and k in "RL" else ["PNL-GAL-C1","WT-C1"] if k=="K" else [])
box("R-inverter post",(3.03,1.927,-6.60),(.03,.167,.03),"hold",["INV-GAL-C1"])   # the inverter's own post goes up and carries the channel
def near(k,p): 
    w=[np.array(q) for q in TY[k]["way"]]; best=None
    for a,b in zip(w,w[1:]): t=np.clip((p-a)@(b-a)/((b-a)@(b-a)),0,1); q=a+t*(b-a); d=np.linalg.norm(p-q); best=min(best,(d,q.tolist())) if best else (d,q.tolist())
    return best[1]
S=Q["cables"]; import re; HO=eval(re.search(r"HOLES=(\{.*?\})",open("route567.py").read())[1])
for id,c in R["cables"].items():
    p=P[id]; w=snap(c["way"],p["end"]); w[0]=[round(x,4) for x in near(c["leaves"],np.array(w[0]))]; w=snap(w,p["end"],w[0]); q=S.get(id) or S["E-GAL-C1 400 V"]; r=q["od_mm"]/2000
    if id=="XV-C1-35": w=[w[0]]+[[q[0]+.006,q[1],q[2]] for q in w[1:-2]]+w[-2:]   # beside its neighbour in the same channel, not in the same place
    T.append(dict(id=id,P=w,r=r,end_r=.07 if r<.008 else .11,touch=TOUCH.get(id,[]),tray=c["leaves"],kind=p["kind"],on=p["on"],hole=HO.get(id)))
    if c.get("inner"): i=snap(c["inner"],c["inner"][-1],p["end"]); T.append(dict(id=id+" inside",P=i,r=.0025,end_r=.05,touch=["EN-C1-03"],tray=p["tray"],kind=p["kind"],on="SV-OG"))
for id,c in R["link"].items():
    w=snap(c["way"],c["way"][-1],c["way"][0]); q=S["INV-GAL-C1 dc link" if id[0]=="I" else "E-GAL-C1 400 V"]; T.append(dict(id=id+" link",P=w,r=q["od_mm"]/2000,end_r=.11,touch=["PNL-C1"] if id[0]=="I" else [],ends_in=["R-inverter#2"] if id[0]=="E" else [],tray=None,kind="dc",on="INV-GAL-C1"))
box("FCU-C1 plug",(2.496,2.72,-2.02),(.015,.045,.03),"socket",[])
for id,p in P.items():
    if p["body"]: box(id,p["body"],np.array(p["size"])/2,"socket" if p["kind"]=="ac" else "sensor",([p["on"]] if p["on"] else [])+list(p.get("touch") or []))
for k,l in LM.items():
    if l["new"]: a,b=np.array(l["from"]),np.array(l["to"]); x=0 if abs(a[0]-b[0])>abs(a[2]-b[2]) else 2; L=abs(a[x]-b[x])+.10; H=np.array([.08,.0175,.08]); H[x]=L/2; c=(a+b)/2+[0,.02,0]; H=H if a[1]!=1.88 else H*[.6,.7,1]; c=c if a[1]!=1.88 else np.array([c[0],1.911,c[2]]); box(k,c,H,"lamp",["HD-C1"] if a[1]==1.88 else [])
# the cords of the machines themselves, from the socket in the cupboard up through the worktop
for k,x in {"VP-C1":3.28,"PC-C1-2":3.20,"PC-C1-1":3.20,"HOB-C1":3.10,"CO-C1":3.12,"HW-C1":3.15,"DH-C1":3.15,"MX-C1":3.12,"PL-C1":3.10}.items(): z=P[k]["body"][2]; T.append(dict(id=k+" cord",P=[[2.905,.755,z],[2.905,.66,z],[x,.66,z],[x,.895,z]],r=.005,end_r=.06,touch=["WT-C1"],tray=None,kind="ac",on=k if k[:2]!="PC" else "PC-C1"))
for id,p in P.items():   # a plug where a hand gets to it, and a lead from there
    if p.get("lead"): T.append(dict(id=id+" lead",P=p["lead"],r=.0025 if p["kind"]=="drive" else .00375,end_r=.07,touch=["DINING"] if id[:2]=="LT" else [],tray=None,kind=p["kind"],on="BR-C1" if id=="BR-C1" else "P-WW-C1" if id[0]=="P" else p["on"]))
box("LT-C1-18 hold",(-1.65,2.2525,5.605),(.012,.003,.140),"hold",["DINING"]); box("LT-C1-19 hold",(1.095,2.2525,6.10),(.110,.003,.012),"hold",["DINING"])
json.dump(dict(_about="E-567. AI safety gate not yet passed; human review required (DR-25).",trays=TY,boxes=B,tubes=T),open(sys.argv[3],"w"),indent=0); print(len(B),"boxes",len(T),"tubes",sum(len(t["P"])-1 for t in T),"straight runs; length",round(sum(math.dist(a,b) for t in T for a,b in zip(t["P"],t["P"][1:])),1))
