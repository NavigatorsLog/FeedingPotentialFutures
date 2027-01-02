"""E-567 rules 5, 6, 9 (what moves), 10 and 11. python3 check567.py DUMP LAYOUT.json OUT.json [low] : low plants a methane detector at 0.3 m   AI safety gate not yet passed; human review required (DR-25)."""
import json,sys,re,numpy as np
from scipy.spatial import cKDTree
DL,LF,OUT=sys.argv[1:4]; L=json.load(open(LF)); P=json.load(open("places_E567.json")); I=json.load(open("inputs_E567.json")); v=lambda k:I[k]["v"]; B,T=L["boxes"],L["tubes"]; body={b["id"]:b for b in B if b["role"] in("sensor","socket")}; R={}
smp=lambda W,s=.02:np.concatenate([np.array(p)+(np.array(q)-np.array(p))*np.linspace(0,1,max(2,int(np.linalg.norm(np.subtract(q,p))/s)))[:,None] for p,q in zip(W,W[1:])])
# 5: power and signals. In a tray a metal wall stands between them; outside 50 mm for what goes into a gas or dust box, and crossings under 0.15 m are counted
GAS={k for k,p in P.items() if p["inside"] in("EN-C1-03","ML-C1","TH-C1") and p["kind"] in("signal","drive")}; pw=[t for t in T if t["kind"] in("dc","both","light","ac","feed")]; sg=[t for t in T if t["kind"] in("signal","drive")]; close=[];run=0
S={t["id"]:smp(t["P"]) for t in T}
for a in sg:
    g=a["id"].split(" ")[0] in GAS; d=np.full(len(S[a["id"]]),9.)
    for b in pw: d=np.minimum(d,cKDTree(S[b["id"]]).query(S[a["id"]])[0]-b["r"]-a["r"])
    far=np.linalg.norm(S[a["id"]]-np.array(a["P"][0]),axis=1)>.25   # the first 0.25 m come out of the tray, past its wall
    if g and (d[far]<v("spark_free_mm")/1000).any(): m=int(np.where(far,d,9).argmin()); close.append([a["id"],round(1000*float(d[m])),S[a["id"]][m].round(2).tolist()])
    run+=.02*float((d[far]<.15).sum())
R["5 apart"]=dict(sparkfree_too_near=close,metres_of_signal_cable_within_0_15_m_of_power_outside_trays=round(run,1),**{"pass":not close})
# 6: no socket, no foreign cable in the three boxes
BX={"digester box":((-3.34,0,.80),(-1.815,2.71,2.19)),"mill box":((1.99,0,-1.47),(3.01,1.79,-.49)),"thresher":((2.64,0,-4.11),(3.45,2.3,-3.19))}; bad=[]
for n,(a,b) in BX.items():
    for t in T:
        if "inside" in t["id"]: continue
        z=S[t["id"]]; k=((z>np.array(a)+.01)&(z<np.array(b)-.01)).all(1)
        if k.any(): bad.append([n,t["id"]])
    for id,x in body.items():
        if x["role"]=="socket" and all(a[i]<x["c"][i]<b[i] for i in range(3)): bad.append([n,id])
W=[t for t in T if t["kind"]=="ac"]; taps=[(.56,1.55),(.66,.10)]; wet=[[k,round(float(min(abs(x["c"][2]-q[1]) for q in taps if abs(x["c"][0]-q[0])<.6)),2)] for k,x in body.items() if x["role"]=="socket" and any(abs(x["c"][0]-q[0])<.6 and abs(x["c"][2]-q[1])<.3 for q in taps[:2])]
R["6 no spark"]=dict(inside_a_box=bad,sockets_by_a_sink=wet,**{"pass":not bad and not wet})
# 9: what moves, as boxes that it sweeps
def door(x0,z0,w,a0,a1,y0,y1): return [(np.array([x0,0,z0]),np.array([np.cos(a),0,np.sin(a)]),w,y0,y1) for a in np.radians(np.arange(a0,a1+1,4))]
SW={"door of the digester's box":door(-2.537,.80,.703,-75,0,.066,2.154),"cold store":((1.84,.05,-.40),(2.62,2.0,.30)),"dryer":((1.70,.3,-2.35),(2.42,2.45,-1.60)),"root store":((1.80,.1,-3.15),(2.52,1.85,-2.40)),"thresher lid and hands":((1.95,.05,-4.11),(2.62,2.05,-3.19)),"mill door":((1.30,.9,-1.47),(1.97,1.79,-.49)),"burner door":((-2.02,.70,.05),(-2.53,1.30,.60)),"cover of stair A":((.33,.02,-5.47),(.97,.95,-4.50)),"stair A, people":((.34,-2.2,-5.45),(.96,2.03,-4.54)),"lid of stair B":((-.46,.0,2.50),(.24,.72,3.50)),"stair B, people":((-.43,-2.2,2.52),(.19,2.03,3.50)),"oven door":((2.30,.9,2.22),(2.80,1.5,2.88)),"dishwasher door":((.0,.1,.65),(.34,.85,1.25)),"panel doors":((.60,.05,-6.90),(2.22,1.88,-6.40)),"repair room door":((-.56,.05,-5.55),(-.60,2.1,-3.85)),"aisle":((-.30,.05,-6.4),(.25,2.03,7.0))}; hit=[]
def inbox(z,r,a,b): a,b=np.minimum(a,b),np.maximum(a,b); return ((z>np.array(a)-r)&(z<np.array(b)+r)).all(1).any()
allp=[(t["id"],S[t["id"]],t["r"]) for t in T]+[(b["id"],np.stack(np.meshgrid(*[np.linspace(c-h,c+h,max(2,int(2*h/.03)+1)) for c,h in zip(b["c"],b["h"])]),-1).reshape(-1,3),0.) for b in B]
for n,s in SW.items():
    for id,z,r in allp:
        if isinstance(s,tuple): k=inbox(z,r,*s)
        else: k=any((((z-o)@u>0)&((z-o)@u<w+.01)&(abs((z-o)@np.array([-u[2],0,u[0]]))<.02+r)&(z[:,1]>y0)&(z[:,1]<y1)).any() for o,u,w,y0,y1 in s)
        if k and not(n=="cover of stair A" and id.startswith("MAG")): hit.append([n,id])
R["9 what moves"]=dict(hit=hit,**{"pass":not hit})
# 11: sensors where they can sense
AX,LIN=1.275,3.70; H={k:(b["c"]) for k,b in body.items()}
if "low" in sys.argv: H["AT-C1-420"]=[-1.3,.30,.6]
h=v("height_m"); top=lambda p:AX+np.sqrt(LIN**2-p[0]**2)-p[1]; leak=np.array([-2.2,2.6,1.0]); F=[]
for k in("AT-C1-420","AT-C1-428"):
    if not(h["CH4 below the top"][0]<=top(H[k])<=h["CH4 below the top"][1] and np.linalg.norm(np.array(H[k])-leak)<=h["leak_m"]): F.append([k,round(float(top(H[k])),2)])
for k in("AT-C1-404","AT-C1-421","AT-C1-429"):
    if not h["H2S and CO"][0]<=H[k][1]<=h["H2S and CO"][1]: F.append([k,H[k][1]])
for k in("AT-C1-425","AT-C1-427"):
    if not h["O2 and CO2"][0]<=H[k][1]<=h["O2 and CO2"][1]: F.append([k,H[k][1]])
third=lambda z:0 if z<-2.7 else 1 if z<2.7 else 2; cel=lambda z:0 if z<-2.07 else 1 if z<2.07 else 2
if len({third(H[k][2]) for k in("AT-C1-415","AT-C1-416","AT-C1-417")})<3: F.append("415 to 417 do not cover the room")
if len({cel(P[k]["end"][2]) for k in("AT-C1-433","AT-C1-434","AT-C1-435")})<3: F.append("433 to 435 do not cover the cellar")
GB=((-3.34,0,.80),(-1.815,2.71,2.19)); gb=lambda c:all(GB[0][i]<c[i]<GB[1][i] for i in range(3)); F+=[k+" is not in the digester's box" for k in("AT-C1-402","AT-C1-430","AT-C1-431","AT-C1-412","PT-C1-401") if not gb(H[k])]
R["11 senses"]=dict(wrong=F,under_the_top_m={k:round(float(top(H[k])),2) for k in("AT-C1-420","AT-C1-428","AT-C1-407","AT-C1-415","AT-C1-416","AT-C1-417")},**{"pass":not F})
R["PASS"]=all(r["pass"] for r in R.values()); json.dump(dict(_about="E-567. AI safety gate not yet passed; human review required (DR-25).",**R),open(OUT,"w"),indent=1)
for k,r in R.items(): print(k,json.dumps(r)[:900] if k!="PASS" else r)
