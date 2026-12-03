import json, os, sys, hashlib
SC="/tmp/m2tc"; R="/home/claude/m2t_research"; HERE=os.path.dirname(os.path.abspath(__file__))
MENU=json.load(open(f"{R}/E047/E047_results.json"))["demand_kcal_pp"]; BASE=3020.0
OPTS={"P9":0.525,"P10":0.525*MENU/BASE,"K2":0.50}
src0=open(f"{SC}/E045/explore_e045_f55.py").read()
old='L["FLOORS_"].update(FLOORS); L["I"]["design_rules_both"]["fiber_max_g"] = 55; P9 = L["solve"]("Jy", 0.525)'
assert old in src0
res={}
for name,s in OPTS.items():
    new=old+f'\nL["FLOORS_"]["lettuce"] = 25.7; P9 = L["solve"]("Jy", {s!r})'
    src=src0.replace(old,new).replace('open("E045_exploratory_f55.json", "w")','open(OUTP, "w")')
    src=src.replace("out = dict(script_hash=H(__file__),","out = dict(parts={k: t9[k]['parts'] for k in t9}, phys={k: v for k, v in ph9.items() if not isinstance(v, dict)}, script_hash='e236',")
    tmp=os.path.join(HERE,f"_run_{name}.json"); os.chdir(f"{SC}/E045")
    exec(compile(src,"explore_e045_f55.py","exec"),{"OUTP":tmp,"__file__":"explore_e045_f55.py"}); os.chdir(HERE)
    r=json.load(open(tmp)); res[name]=dict(parts=r["parts"],phys=r["phys"])
F=json.load(open(f"{R}/E034/inputs_frozen.json"))["e029"]["growth_esm"]
site={"moon":"moon_fission","mars":"mars"}
E231=json.load(open(f"{R}/E231/results_E231.json"))["P10"]; E235=json.load(open(f"{R}/E235/independent_split.json"))
def gsplit(ph,body):
    f=F["factors"][site[body]]
    return {"crop growth hardware":ph["area"]*F["mass_kg_per_m2"]/1000,"lighting":F["led_fixture_kg_per_kW"]*ph["lighting"]/1000,
            "structure and volume":ph["volume"]*F["unshielded_vol_kg_m3"]/1000,"power generation":ph["design_kW"]*f["power_kg_kwe"]["nominal"]/1000,
            "thermal":ph["design_kW"]*f["thermal_kg_kwth"]["nominal"]/1000}
MAP={"kitchen_stores_hw":"kitchen and food stores","automation":"automation and robots","biomass_loop":"biomass loop","o2_backup":"air (O2 backup)","spares":"spares (OGA and oxidizer only)","fertilizer":"consumables (fertilizer)","crew":"crew time"}
out={"controls":{}}
for body in ("moon","mars"):
    k=f"design|U|{site[body]}"; p9=res["P9"]["parts"][k]; p10=res["P10"]["parts"][k]
    g9=gsplit(res["P9"]["phys"],body); g10=gsplit(res["P10"]["phys"],body)
    r2=max(abs(sum(g9.values())-p9["growth_hw"]),abs(sum(g10.values())-p10["growth_hw"]))
    m02={s:g10[s]-g9[s] for s in g9}
    for a,b in MAP.items(): m02[b]=m02.get(b,0)+p10[a]-p9[a]
    L=E231[body]["lines"]
    others={"structure and volume":L["volume_credit_scaled"]+L["room_lengthening_E214"],"thermal":L["habitat_and_thermal_losses_scaled"],"power generation":L["power_share_removed_scaled"]}
    p10_lines={s:m02.get(s,0)+others.get(s,0) for s in set(m02)|set(others)}
    base=E235[body]; total={s:base.get(s,0)+p10_lines.get(s,0) for s in set(base)|set(p10_lines)}
    out[body]=dict(M02_parts={s:round(v,4) for s,v in sorted(m02.items(),key=lambda z:-abs(z[1]))},M02_sum=round(sum(m02.values()),4),M02_E231=L["base_P10_minus_P9"],
        R1=abs(sum(m02.values())-L["base_P10_minus_P9"])<=0.01,R2_diff=round(r2,6),R2=r2<=0.001,
        P10_lines_by_subsystem={s:round(v,3) for s,v in sorted(p10_lines.items(),key=lambda z:-abs(z[1]))},P10_lines_sum=round(sum(p10_lines.values()),3),
        totals_with_base_t={s:round(v,3) for s,v in sorted(total.items(),key=lambda z:-z[1])},grand_t=round(sum(total.values()),3))
    out["controls"][f"C1_{body}"]=round(sum(p9.values()),4); out["controls"][f"C2_{body}"]=round(sum(p10.values()),4)
    out["controls"][f"C3_{body}_K2_M02"]=round(sum(res["K2"]["parts"][k].values())-sum(p9.values()),3)
c=out["controls"]
c["C1_pass"]=abs(c["C1_moon"]-117.1188)<=0.001 and abs(c["C1_mars"]-126.4959)<=0.001
c["C2_pass"]=abs(c["C2_moon"]-121.9434)<=0.001 and abs(c["C2_mars"]-132.2108)<=0.001
c["C3_pass"]=c["C3_moon_K2_M02"]<0 and c["C3_mars_K2_M02"]<0
ok=c["C1_pass"] and c["C2_pass"] and c["C3_pass"]
out["verdict"]="VOID" if not ok else ("PASS" if all(out[b]["R1"] and out[b]["R2"] for b in ("moon","mars")) else "FAIL")
json.dump(out,open(os.path.join(HERE,"results_E236.json"),"w"),indent=1)
print(json.dumps(out,indent=1))
