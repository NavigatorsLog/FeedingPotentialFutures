import json
P=json.load(open("p9_parts_extract.json")); S=json.load(open("sizing_dr46.json"))["volume"]; E6=json.load(open("results_E156.json"))
F=json.load(open("e034_inputs_frozen.json"))["e029"]["growth_esm"]; C=json.load(open("chain_steps_E234.json"))
site={"moon":"moon_fission","mars":"mars"}; ph=P["P9_phys"]
def split(body, decoy=False):
    pt=P["P9_parts"][f"design|U|{site[body]}"]; f=F["factors"][site[body]]
    L=[]
    def add(i,what,sub,t): L.append(dict(id=i,what=what,subsystem=sub,t=t))
    g=dict(area=ph["area"]*F["mass_kg_per_m2"]/1000, led=F["led_fixture_kg_per_kW"]*ph["lighting"]/1000, vol=ph["volume"]*F["unshielded_vol_kg_m3"]/1000,
           power=ph["design_kW"]*f["power_kg_kwe"]["nominal"]/1000, heat=ph["design_kW"]*f["thermal_kg_kwth"]["nominal"]/1000)
    r4=abs(sum(g.values())-pt["growth_hw"])
    add("B-area","Crop growth hardware (BVAD 70.2 kg/m2 x growing area)","crop growth hardware",g["area"])
    add("B-led","LED fixtures (kg per kW of lighting)","lighting",g["led"])
    add("B-vol","Base volume charge (P9 rooms at 9.16 kg/m3)","structure and volume",g["vol"])
    add("B-pow","Base power charge (design kW x power factor)","power generation",g["power"])
    add("B-heat","Base heat-rejection charge (design kW x thermal factor)","thermal",g["heat"])
    for k,sub in (("kitchen_stores_hw","kitchen and food stores"),("automation","automation and robots"),("biomass_loop","biomass loop"),("o2_backup","air (O2 backup)"),("spares","spares (OGA and oxidizer only)"),("fertilizer","consumables (fertilizer)"),("crew","crew time")):
        add("B-"+k,k.replace("_"," "),sub,pt[k])
    add("DR-44","Pressure vessels at 13.4 kg/m3 (vessel charge minus the base volume charge)","structure and volume",S["added_t_dr44"])
    add("DR-46","Tier","structure and volume",S["tier_t"])
    b2=E6[f"{body}|B2"]; it=E6["items_kg"]
    for k,v in it.items():
        sub="power storage" if "batter" in k else "power distribution"
        add("E-156 "+k,k.replace("_"," "),sub,v["kg"]/1000)
    add("E-156 loss-power","Electrical losses, power charge","power generation",b2["losses"]["power_t"])
    add("E-156 loss-heat","Electrical losses, heat-rejection charge","thermal",b2["losses"]["thermal_t"])
    chain=sum(x["t"] for x in L)
    if not decoy: add("DR-61 share","Remove the power-factor charge for the base (replaced by the fleet)","power generation",-E6["R5"]["charge_t"][body])
    add("DR-61 fleet","Reactor fleet, four units at 11 t (DR-61)","power generation",E6["R5"]["fleet_t"])
    if not decoy: add("DR-61 loss","Remove the loss power charge (fleet covers it)","power generation",-b2["losses"]["power_t"])
    after61=sum(x["t"] for x in L)
    for s in C["steps"]: add(s["id"],s["what"],s["subsystem"],s[body+"_t"])
    tot=sum(x["t"] for x in L); m=C["m01"][body]; resid=m-tot
    return dict(lines=L,base=sum(pt.values()),r4_diff=r4,after_DR61=after61,total=tot,m01=m,residual=resid)
out={}
for b in ("moon","mars"):
    s=split(b); d=split(b,decoy=True)
    subs={}
    for x in s["lines"]: subs[x["subsystem"]]=subs.get(x["subsystem"],0)+x["t"]
    subs["rounding in published chain steps"]=s["residual"]
    out[b]=dict(R1_residual_t=round(s["residual"],4),R1=abs(s["residual"])<=0.10,R2=all(x["subsystem"] for x in s["lines"]),
        R4_diff_t=round(s["r4_diff"],6),R4=s["r4_diff"]<=0.001,
        subsystems_t={k:round(v,3) for k,v in sorted(subs.items(),key=lambda z:-z[1])},
        shares_pct={k:round(100*v/s["m01"],1) for k,v in sorted(subs.items(),key=lambda z:-z[1])},
        C1_base_t=round(s["base"],4),C2_after_DR61_t=round(s["after_DR61"],3),C3_decoy_miss_t=round(d["m01"]-d["total"],2),
        lines=[dict(x,t=round(x["t"],4)) for x in s["lines"]])
out["controls"]=dict(C1=abs(out["moon"]["C1_base_t"]-117.1188)<=0.001 and abs(out["mars"]["C1_base_t"]-126.4959)<=0.001,
    C2=round(out["moon"]["C2_after_DR61_t"],1)==200.9 and round(out["mars"]["C2_after_DR61_t"],1)==208.6,
    C3=abs(out["moon"]["C3_decoy_miss_t"])>10 and abs(out["mars"]["C3_decoy_miss_t"])>10)
ok=all(out["controls"].values())
out["verdict"]="VOID" if not ok else ("PASS" if all(out[b][r] for b in ("moon","mars") for r in ("R1","R2","R4")) else "FAIL")
json.dump(out,open("results_E234.json","w"),indent=1)
print(json.dumps({k:(v if k in ("controls","verdict") else {kk:vv for kk,vv in v.items() if kk!="lines"}) for k,v in out.items()},indent=1))
