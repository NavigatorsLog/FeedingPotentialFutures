"""E-394: size the Earth twin ac-to-dc conversion (OI-527, DR-129). Usage: python3 run_E394.py"""
import json
I = json.load(open("inputs_E394.json")); C = {k: v for k, v in json.load(open("../E389/results_E389.json"))["cases"].items() if k.startswith("insulated")}
def split(c):
    ac = c["chiller_kW"] + c["dry_cooler_fans_kW"] + c["plant_pumps_kW"]; return ac, c["total_kW"] - ac
R = {}
one_out = (I["pcs_channels"] - 1) * I["pcs_channel_kW"]
R["R1_pcs_one_out_kW"] = one_out; R["R1_pass"] = one_out >= I["connected_dc_kW"]; R["R1_margin_kW"] = round(one_out - I["connected_dc_kW"], 1)
R["pcs_out_A_all"] = round(I["pcs_channels"] * I["pcs_channel_kW"] * 1e3 / I["bus_V"]); R["pcs_ac_in_kW_at_design"] = round(I["connected_dc_kW"] / I["rect_eff"], 1)
dc_worst = max(split(c)[1] for c in C.values()); R["dc_survival_worst_kW"] = round(dc_worst, 2)
R["R2_sb_one_channel_kW"] = I["sb_channel_kW"]; R["R2_pass"] = I["sb_channel_kW"] >= dc_worst; R["R2_margin_kW"] = round(I["sb_channel_kW"] - dc_worst, 1)
R["sb_out_A_worst"] = round(dc_worst * 1e3 / I["bus_V"])
gen = {k: round(split(c)[0] + split(c)[1] / I["rect_eff"], 1) for k, c in C.items()}
R["gen_running_kW"] = gen; R["R3_worst_kW"] = max(gen.values()); R["R3_pass"] = max(gen.values()) <= I["max_running_frac"] * I["gen_kW"]
# controls: C1 E-392's generator worst (rectifier 95%) reproduced; C2 the ac/dc split adds back to E-389's totals
R["C1_ok"] = abs(max(split(c)[0] + split(c)[1] / I["e392_rect_eff"] for c in C.values()) - 65.4) < 0.05
R["C2_ok"] = all(abs(sum(split(c)) - c["total_kW"]) < 1e-9 for c in C.values())
R["controls_ok"] = R["C1_ok"] and R["C2_ok"]
json.dump(R, open("results_E394.json", "w"), indent=1); print(json.dumps(R, indent=1))
