import json
R="/home/claude/m2t_research"
E239=json.load(open(f"{R}/E239/results_E239.json")); E237=json.load(open(f"{R}/E237/results_E237_A.json"))["A"]
S=json.load(open(f"{R}/E071/sizing_dr46.json"))["volume"]; E156=json.load(open(f"{R}/E156/results_E156.json"))
PK={"moon":76,"mars":87}; k=283.44270161563605/267.7814115566467
base={"moon":204.76,"mars":213.45}; m07=0.0196
base_vol_E046=1225.52*9.16/1000
def restate(b,sign1=1,zero=False):
    c1=sign1*(S["baseline_volume_charge_t"]-base_vol_E046)
    c2=[0.0,1.65*PK[b]/1000]
    c3=-{"moon":0.051,"mars":0.058}[b]
    pw=E237[b]["by_subsystem_kg"]["power generation (flagged per-kW charge)"]; c4=[-pw[0]/1000,-pw[1]/1000]
    c5=(E156["R5"]["charge_t"][b]-267.7814115566467*PK[b]/1000)*(k-1)
    if zero: c1=c3=c5=0.0; c2=[0.0,0.0]; c4=[0.0,0.0]
    post=E239[b]["added_t"]
    lo=base[b]+m07+post[0]+c1+c2[0]+c3+c4[0]+c5; hi=base[b]+m07+post[1]+c1+c2[1]+c3+c4[1]+c5
    return dict(c1=round(c1,4),c2=[round(x,4) for x in c2],c3=c3,c4=[round(x,4) for x in c4],c5=round(c5,4),net=[round(c1+c2[0]+c3+c4[1]+c5,3),round(c1+c2[1]+c3+c4[0]+c5,3)],range_t=[round(lo,3),round(hi,3)])
out={}
for b in ("moon","mars"):
    r=restate(b); z=restate(b,zero=True); d=restate(b,sign1=-1)
    out[b]=dict(restated=r,C1=z["range_t"],C1_pass=abs(z["range_t"][0]-{"moon":206.73,"mars":215.42}[b])<=0.01 and abs(z["range_t"][1]-{"moon":208.37,"mars":217.08}[b])<=0.01,
                C2_shift=round(d["range_t"][0]-r["range_t"][0],3),C2_pass=(r["range_t"][0]-d["range_t"][0])>0.8)
out["verdict"]="VOID" if not all(out[b]["C1_pass"] and out[b]["C2_pass"] for b in ("moon","mars")) else "PASS"
print(json.dumps(out,indent=1))
