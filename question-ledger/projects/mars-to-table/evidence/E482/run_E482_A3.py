"""E-482 amendment A3: L2 with the limit as written. AI safety gate not yet passed; human review required (DR-25)."""
import json
r=json.load(open("results_E482_A2.json")); n=r["new"]; ALW={"G1":22.4,"G2":20.6,"G3":55.3,"G4":58.1}; DUCT0={"G1":.71,"G2":.82,"G3":1.77,"G4":1.84}
asrun={g:.20<=v["canopy_m_s"]<=.70 for g,v in n.items()}; fix={}
for g,v in n.items():
    k=max(1,.204/v["canopy_m_s"]); fan=v["fan_kW"]*k**3; run=v["running_kW"]+2*(fan-v["fan_kW"]); allow=min(ALW[g],v["nonlight_kW"])
    fix[g]=dict(air_m3_s=round(v["air_m3_s"]*k,2),canopy_m_s=round(v["canopy_m_s"]*k,3),fan_kW=round(fan,2),running_kW=round(run,1),allowance_kW=round(allow,1),duct_pct=round(21.0*DUCT0[g]/1.84,1),ok=.20<=v["canopy_m_s"]*k<=.70 and run<=allow and DUCT0[g]<=1.84)
out=dict(L2_as_frozen_after_A2=asrun,L2_after_fix={g:v["ok"] for g,v in fix.items()},rooms=fix,L2=all(v["ok"] for v in fix.values()))
json.dump(out,open("results_E482_A3.json","w"),indent=1); print(json.dumps(out,indent=1))
