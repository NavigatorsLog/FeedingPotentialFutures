"""E-548, reported only: how long a pump needs to take back nine tenths of the lock's air, and where the new loads belong. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
V = json.load(open("results_E547.json"))["E-548 lock"]["volume_m3"]; p = 66.2e3; r = .1; eff = .30; kW = 1.5   # efficiency and power [CL]
W = p * V * (math.log(1 / r) - (1 - r)); t = W / eff / (kW * 1e3) / 60; Wh = json.load(open("results_E547.json"))["D light"]["battery_Wh"]
o = dict(ideal_work_MJ=round(W / 1e6, 2), pump_kW=kW, efficiency=eff, minutes=round(t), energy_kWh=round(W / eff / 3.6e6, 2), lamps_charging_W=round(Wh / .85 / 24), filter_fan_W=45)
json.dump(o, open("results_pump.json", "w"), indent=1); print(o)
