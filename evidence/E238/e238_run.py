import json
R="/home/claude/m2t_research"; I=json.load(open(f"{R}/E233/inputs_E233.json")); E=json.load(open(f"{R}/E233/results_E233.json"))["run"]
L=I["lines"]; PK=I["power_kg_per_kWe"]; n=I["rooms"]
def run(tank_lo,tank_hi,bot_lo,bot_hi,drain_lo,drain_hi,dry_lo,dry_hi,body):
    lo=hi=0.0; rows={}
    def add(k,l,h):
        nonlocal lo,hi; rows[k]=[round(l,1),round(h,1)]; lo+=l; hi+=h
    tl,th=I["factor_lowP_tank_kg_per_L"]; pm=I["pump_kg"]; ml,mh=I["pump_mult"]
    x=L["M-08"]; add("M-08",x["tank_L"]*tl+x["pumps"]*pm*ml+x["instr_kg"][0]+x["piping_kg"][0],x["tank_L"]*th+x["pumps"]*pm*mh+x["instr_kg"][1]+x["piping_kg"][1])
    x=L["M-09"]; add("M-09",n*(x["media_kg_per_room"][0]+x["fan_housing_kg_per_room"][0])+x["mill_hw_kg"][0]+(n*x["W_per_room"][0]/1000+x["mill_kW"])*PK[body],
                           n*(x["media_kg_per_room"][1]+x["fan_housing_kg_per_room"][1])+x["mill_hw_kg"][1]+(n*x["W_per_room"][1]/1000+x["mill_kW"])*PK[body])
    x=L["M-10"]; add("M-10",tank_lo+x["initial_charge_kg"][0],tank_hi+x["initial_charge_kg"][1])
    add("M-11",*L["M-11"]["added_kg"])
    x=L["M-13"]; d=sum(x["drain_L"])
    add("M-13",x["bottles"]*(x["bottle_L"]*bot_lo+x["n2_kg_each"])+d*drain_lo+x["bottles"]*x["valves_kg_each"][0],x["bottles"]*(x["bottle_L"]*bot_hi+x["n2_kg_each"])+d*drain_hi+x["bottles"]*x["valves_kg_each"][1])
    x=L["M-14"]; add("M-14",x["pumps"]*(pm*ml+x["valve_kg_each"][0]),x["pumps"]*(pm*mh+x["valve_kg_each"][1]))
    x=L["M-15"]; add("M-15",dry_lo+x["design_kW_charged"][0]*PK[body],dry_hi+x["design_kW_charged"][1]*PK[body])
    add("M-19",*L["M-19"]["kg"])
    return rows,[round(lo/1000,4),round(hi/1000,4)]
V=json.load(open("vendor_data_E238.json"))
co2=287; s=V["SRC-163"]["values"]
r_hi=max(s["40L_empty_kg"][1]/s["40L_CO2_kg"], s["67L_empty_kg"][1]/s["67L_CO2_kg"][0]); r_lo=min(s["40L_empty_kg"][0]/s["40L_CO2_kg"], s["67L_empty_kg"][0]/s["67L_CO2_kg"][1])
tank=(co2*r_lo*V["SRC-166"]["values"]["composite_to_steel"][0], co2*r_hi)
bot=(0.5, max(V["SRC-164"]["values"]["3L_300bar_shell_kg"],V["SRC-165"]["values"]["3L_300bar_kg"])/3)
drain=(V["SRC-168"]["values"]["200L_kg"]/200, V["SRC-169"]["values"]["200L_3bar_kg"]/200)
dryer=(0.3*V["SRC-170"]["values"]["empty_kg"], 1.0*V["SRC-171"]["values"]["kg"])
out={"brackets":{"co2_tank_kg":[round(t,1) for t in tank],"bottle_kg_per_L":[round(b,3) for b in bot],"drain_kg_per_L":list(drain),"dryer_kg":[round(d,1) for d in dryer],"co2_ratio_steel":[round(r_lo,3),round(r_hi,3)]}}
tb,th_=I["factor_HP_bottle_kg_per_L"]; tl,th=I["factor_lowP_tank_kg_per_L"]
for b in ("moon","mars"):
    c1_rows,c1=run(L["M-10"]["tank_kg"][0],L["M-10"]["tank_kg"][1],tb,th_,tl,th,L["M-15"]["hw_kg"][0],L["M-15"]["hw_kg"][1],b)
    rows,new=run(tank[0],tank[1],bot[0],bot[1],drain[0],drain[1],dryer[0],dryer[1],b)
    base={"moon":[204.76,204.76],"mars":[213.45,213.45]}[b]
    m07=0.0196
    out[b]=dict(C1=c1,C1_E233=E[b]["added_t"],C1_pass=abs(c1[0]-E[b]["added_t"][0])<=0.001 and abs(c1[1]-E[b]["added_t"][1])<=0.001,
        rows_kg=rows,added_t=new,shift_t=[round(new[0]-E[b]["added_t"][0],3),round(new[1]-E[b]["added_t"][1],3)],
        R2_update=abs(new[0]-E[b]["added_t"][0])>0.5 or abs(new[1]-E[b]["added_t"][1])>0.5,
        new_total_t=[round(base[0]+m07+new[0],2),round(base[1]+m07+new[1],2)])
print(json.dumps(out,indent=1))
