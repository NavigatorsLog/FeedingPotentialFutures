"""E-301 commons O2 through meals (frozen)."""
import json,math
V=553.0; P=56.5e3; T=296.15; n=P/(8.314*T)   # mol/m3
mmHg=133.322; Pm=P/mmHg
crew=17.5/15; mush=3.6e3/44.01/24        # mol/h O2 (RQ 1 for mushrooms)
X127=127/(Pm-47)
def run(Q,people,xh,meal_min=137,trim=0.0,pre_people=2,dt=1.0):
    S0=pre_people*crew+mush
    x=xh-S0/(Q*n)                        # steady pre-meal
    xmin=x; t=0.0; tend=meal_min*60
    S=people*crew+mush-trim
    while t<tend:
        x+= (Q*n*(xh-x)-S)/(V*n)/3600*dt; t+=dt; xmin=min(xmin,x)
    return {"x_min_pct":round(xmin*100,3),"pio2_min_mmHg":round((Pm-47)*xmin,2)}
out={"X127_pct":round(X127*100,3),"mush_mol_h":round(mush,2)}
# control
dip=17.5/(300*n); out["control"]={"dip_point":round(dip*100,4),"target":0.254,"pass":abs(dip*100-0.254)/0.254<0.01}
cases={"design":(10,0.338),"stress_15":(15,0.338)}
res={}
for cn,(ppl,xh) in cases.items():
    r={"O1_300":run(300,ppl,xh)}
    Q=300
    while run(Q,ppl,xh)["pio2_min_mmHg"]<127.0 and Q<3000: Q+=10
    r["O2_Q_m3h"]=Q; r["O2_result"]=run(Q,ppl,xh); r["O2_duct_total"]=Q+167; r["O2_fits_20pct"]=Q+167<=931
    lo,hi=0.0,50.0
    for _ in range(60):
        mid=(lo+hi)/2
        if run(300,ppl,xh,trim=mid)["pio2_min_mmHg"]>=127.0: hi=mid
        else: lo=mid
    r["O3_trim_mol_h"]=round(hi,2); r["O3_kg_per_meal"]=round(hi*32e-3*137/60,3)
    k=0
    while run(300,k+1,xh)["pio2_min_mmHg"]>=127.0 and k<30: k+=1
    r["O4_max_people_at_300"]=k
    res[cn]=r
out["cases"]=res
d=res["design"]
out["decision"]= "O1 passes: premise out of date" if d["O1_300"]["pio2_min_mmHg"]>=127.0 else ("O2" if d["O2_fits_20pct"] else ("O4" if d["O4_max_people_at_300"]>=6 else "O3"))
json.dump(out,open("e301_results.json","w"),indent=1); print(json.dumps(out,indent=1))
