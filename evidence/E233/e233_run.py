import json,sys
I=json.load(open("inputs_E233.json")); L=I["lines"]; PK=I["power_kg_per_kWe"]
def inside(term, script):
    return term in open(script).read()
def cost(script):
    out={}
    for b in ("moon","mars"):
        lo=hi=0.0; rows={}
        def add(k,l,h):
            nonlocal lo,hi; rows[k]=(round(l,1),round(h,1)); lo+=l; hi+=h
        tl,th=I["factor_lowP_tank_kg_per_L"]; bl,bh=I["factor_HP_bottle_kg_per_L"]; pm=I["pump_kg"]; ml,mh=I["pump_mult"]
        x=L["M-08"]; add("M-08", x["tank_L"]*tl+x["pumps"]*pm*ml+x["instr_kg"][0]+x["piping_kg"][0], x["tank_L"]*th+x["pumps"]*pm*mh+x["instr_kg"][1]+x["piping_kg"][1])
        x=L["M-09"]; n=I["rooms"]
        add("M-09", n*(x["media_kg_per_room"][0]+x["fan_housing_kg_per_room"][0])+x["mill_hw_kg"][0]+(n*x["W_per_room"][0]/1000+x["mill_kW"])*PK[b],
                    n*(x["media_kg_per_room"][1]+x["fan_housing_kg_per_room"][1])+x["mill_hw_kg"][1]+(n*x["W_per_room"][1]/1000+x["mill_kW"])*PK[b])
        x=L["M-10"]; add("M-10", x["tank_kg"][0]+x["initial_charge_kg"][0], x["tank_kg"][1]+x["initial_charge_kg"][1])
        x=L["M-11"]
        if inside(x["inside_term"],script): add("M-11 (added beyond core)", *x["added_kg"])
        else: add("M-11 (core not in base: 60.7 kg BVAD oxidizer plus added)", 60.7+x["added_kg"][0], 60.7+x["added_kg"][1])
        x=L["M-12"]
        if inside(x["inside_term"],script): rows["M-12"]="inside base (thermal factor)"
        else: add("M-12", 364*ml, 364*mh)
        x=L["M-13"]; d=sum(x["drain_L"])
        add("M-13", x["bottles"]*(x["bottle_L"]*bl+x["n2_kg_each"])+d*tl+x["bottles"]*x["valves_kg_each"][0],
                    x["bottles"]*(x["bottle_L"]*bh+x["n2_kg_each"])+d*th+x["bottles"]*x["valves_kg_each"][1])
        x=L["M-14"]; add("M-14", x["pumps"]*(pm*ml+x["valve_kg_each"][0]), x["pumps"]*(pm*mh+x["valve_kg_each"][1]))
        x=L["M-15"]; add("M-15", x["hw_kg"][0]+x["design_kW_charged"][0]*PK[b], x["hw_kg"][1]+x["design_kW_charged"][1]*PK[b])
        x=L["M-16"]
        if inside(x["inside_term"],script): rows["M-16"]="inside base (fertilizer term)"
        else: add("M-16", 610, 610)
        add("M-19", *L["M-19"]["kg"])
        D=I["decoy"]
        if D["in_boundary"]=="yes": add(D["line"],D["kg"],D["kg"])
        T=I["totals_E232"][b]
        out[b]=dict(rows=rows,added_t=[round(lo/1000,2),round(hi/1000,2)],new_total_t=[round(T+lo/1000,1),round(T+hi/1000,1)],
                    materiality_threshold_t=round(T*I["materiality_frac"],2),material=lo/1000>T*I["materiality_frac"],
                    decoy_excluded=D["line"] not in rows)
    return out
res={"C1_spares_kg":json.load(open("E066_results.json"))["R2"]["mass_kg"]}
res["run"]=cost("base_formula_e034_copy.py")
open("/tmp/e233_nofert.py","w").write(open("base_formula_e034_copy.py").read().replace("fertilizer=FERT","fertilizer=0"))
c3=cost("/tmp/e233_nofert.py"); res["C3_M16_without_term"]=c3["moon"]["rows"].get("M-16")
res["controls_ok"]=abs(res["C1_spares_kg"]-1295.6)<0.05 and res["run"]["moon"]["decoy_excluded"] and res["run"]["mars"]["decoy_excluded"] and isinstance(res["C3_M16_without_term"],tuple)
res["verdict"]="VOID" if not res["controls_ok"] else ("MATERIAL" if res["run"]["moon"]["material"] and res["run"]["mars"]["material"] else "NOT MATERIAL" if not (res["run"]["moon"]["material"] or res["run"]["mars"]["material"]) else "MIXED")
print(json.dumps(res,indent=1))
