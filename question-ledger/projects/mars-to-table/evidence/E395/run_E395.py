"""E-395: close E-394's open Earth power checks (DR-130). Usage: python3 run_E395.py"""
import json
I = json.load(open("inputs_E395.json")); R = {}
T = [x["text"] for x in json.load(open(I["d205_manifest"]))["texts"]]
val = lambda k: float(T[T.index(I["d205_keys"][k]) + 1].replace(",", ""))
pk, pA, fA = val("peak_kW"), val("peak_A"), val("frame_A"); R["D205"] = dict(peak_kW=pk, peak_A=pA, frame_A=fA)
def pcs(n, kw): return dict(channels=n, channel_kW=kw, all_A=round(n * kw * 1e3 / I["bus_V"]), one_out_kW=(n - 1) * kw)
cur = pcs(I["pcs_channels"], I["pcs_channel_kW"])
R["R1a_all_A_le_frame"] = cur["all_A"] <= fA; R["R1b_one_out_ge_peak"] = cur["one_out_kW"] >= pk; R["R1_current"] = cur
pick = cur if R["R1b_one_out_ge_peak"] else next((pcs(n, kw) for n, kw in I["pcs_resize_options"] if (n - 1) * kw >= pk and n * kw * 1e3 / I["bus_V"] <= fA), None)
R["R1_design"] = pick
E = json.load(open(I["e394_results"])); dc = E["dc_survival_worst_kW"]; gen_worst = E["R3_worst_kW"]
head_gen = I["max_running_frac"] * I["gen_kW"] - gen_worst; rech_dc = head_gen * I["rect_eff"]
R["R2_recharge_limit_dc_kW"] = round(rech_dc, 1); need = dc + rech_dc; R["R2_need_one_channel_kW"] = round(need, 1)
R["R2_current_pass"] = I["sb_channel_kW"] >= need
kw = I["sb_channel_kW"]
while kw < need: kw += I["sb_resize_step_kW"]
R["R2_design_channel_kW"] = kw
b = I["battery"]; E_use = b["units"] * b["kWh_nameplate_per_unit"] * b["usable_frac"]
R["R2_full_recharge_h_on_standby"] = round(E_use / I["charge_eff"] / rech_dc, 1)
R["R2_gen_with_recharge_kW"] = round(gen_worst + rech_dc / I["rect_eff"], 1)
# controls: C1 D-205 values read back as published (357.0 kW, 2,349 A, 4,000 A); C2 E-394 figures reproduced
R["C1_ok"] = (pk, pA, fA) == (357.0, 2349.0, 4000.0)
R["C2_ok"] = cur["one_out_kW"] == E["R1_pcs_one_out_kW"] and cur["all_A"] == E["pcs_out_A_all"]
R["controls_ok"] = R["C1_ok"] and R["C2_ok"]
json.dump(R, open("results_E395.json", "w"), indent=1); print(json.dumps(R, indent=1))
