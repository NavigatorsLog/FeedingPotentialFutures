import json,sys,copy
R="/home/claude/m2t_research"
E233=json.load(open(f"{R}/E233/results_E233.json"))["run"]; E236=json.load(open("e236_results_frozen.json"))
MAP={"M-08":[("kitchen and food stores",1.0)],"M-10":[("crop growth hardware",1.0)],"M-11 (added beyond core)":[("biomass loop",1.0)],
     "M-13":[("thermal",1.0)],"M-14":[("thermal",1.0)],"M-19":[("spares (growth rooms and commons, E-066)",1.0)]}
I=json.load(open(f"{R}/E233/inputs_E233.json")); PK=I["power_kg_per_kWe"]; L=I["lines"]; n=I["rooms"]
out={"A":{}}
for b in ("moon","mars"):
    rows=E233[b]["rows"]; lo={}; hi={}
    def add(s,l,h): lo[s]=lo.get(s,0)+l; hi[s]=hi.get(s,0)+h
    for k,m in MAP.items():
        for s,f in m: add(s,rows[k][0]*f,rows[k][1]*f)
    x=L["M-09"]; pw_l=(n*x["W_per_room"][0]/1000+x["mill_kW"])*PK[b]; pw_h=(n*x["W_per_room"][1]/1000+x["mill_kW"])*PK[b]
    add("crop growth hardware",n*(x["media_kg_per_room"][0]+x["fan_housing_kg_per_room"][0]),n*(x["media_kg_per_room"][1]+x["fan_housing_kg_per_room"][1]))
    add("kitchen and food stores",x["mill_hw_kg"][0],x["mill_hw_kg"][1]); add("power generation (flagged per-kW charge)",pw_l,pw_h)
    x=L["M-15"]; add("biomass loop",x["hw_kg"][0],x["hw_kg"][1]); add("power generation (flagged per-kW charge)",x["design_kW_charged"][0]*PK[b],x["design_kW_charged"][1]*PK[b])
    add("power distribution",19.6,19.6)
    s_lo=sum(lo.values())-19.6; s_hi=sum(hi.values())-19.6
    A1=abs(s_lo/1000-E233[b]["added_t"][0])<=0.006 and abs(s_hi/1000-E233[b]["added_t"][1])<=0.006
    exact_lo=sum(v[0] for k,v in rows.items() if isinstance(v,list))/1000; exact_hi=sum(v[1] for k,v in rows.items() if isinstance(v,list))/1000
    A1x=abs(s_lo/1000-exact_lo)<=0.001 and abs(s_hi/1000-exact_hi)<=0.001
    base=E236[b]["totals_with_base_t"]; tot={}
    for s in set(base)|set(lo): tot[s]=[round(base.get(s,0)+lo.get(s,0)/1000,3),round(base.get(s,0)+hi.get(s,0)/1000,3)]
    out["A"][b]=dict(by_subsystem_kg={s:[round(lo[s],1),round(hi[s],1)] for s in sorted(lo,key=lambda z:-hi[z])},A1_exact=A1x,
        sum_t=[round(s_lo/1000,4),round(s_hi/1000,4)],E233_exact_t=[round(exact_lo,4),round(exact_hi,4)],
        P10_totals_range_t={s:tot[s] for s in sorted(tot,key=lambda z:-tot[z][1])},grand_t=[round(sum(v[0] for v in tot.values()),2),round(sum(v[1] for v in tot.values()),2)])
if len(sys.argv)>1:
    B=json.load(open(sys.argv[1])); res={}
    def cmp(a,bb):
        ok=True; d={}
        for body in ("moon","mars"):
            sa=a[body]["P10_lines_by_subsystem"]; sb=bb[body]; ks=set(sa)|set(sb)
            d[body]={k:round(sb.get(k,0)-sa.get(k,0),3) for k in ks}; ok=ok and all(abs(v)<=0.10 for v in d[body].values())
        return ok,d
    res["B1"]={b:round(sum(B[b].values())-{"moon":3.588,"mars":4.375}[b],4) for b in ("moon","mars")}; res["B1_pass"]=all(abs(v)<=0.01 for v in res["B1"].values())
    ok,res["B2_diff"]=cmp(E236,B); res["B2_agree"]=ok
    D=copy.deepcopy(E236)
    for body,v in (("moon",1.212),("mars",1.393)): D[body]["P10_lines_by_subsystem"]["power generation"]+=v
    dok,_=cmp(D,B); res["B3_decoy_disagrees"]=not dok
    res["verdict"]="VOID" if not res["B3_decoy_disagrees"] else ("AGREE" if res["B1_pass"] and ok else "DISAGREE")
    out["B"]=res
print(json.dumps(out,indent=1))
