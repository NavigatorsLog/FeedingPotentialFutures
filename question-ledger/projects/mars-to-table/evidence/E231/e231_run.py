"""E-231: corrected P10 restatement of the mass totals (replaces E-230 after blind review P079).
Starts from the latest P9 chain (E-181, Rev CX: Moon 201.2 t, Mars 209.1 t) and adds only the P10 differences, with the
DR-61 power-share removal scaled to P10 design power like the losses. Usage: python3 e231_run.py results_E231.json"""
import json, sys
R = "/home/claude/m2t_research"
E213 = json.load(open(f"{R}/E213/results_E213.json"))["options"]; E214 = json.load(open(f"{R}/E214/results_E214.json"))
S = json.load(open(f"{R}/E071/sizing_dr46.json"))["volume"]; E156 = json.load(open(f"{R}/E156/results_E156.json"))
E181 = json.load(open(f"{R}/E181/results_DR70.json")); E230 = json.load(open(f"{R}/E230/results_E230.json"))
KEY = {"moon": "design|U|moon_fission", "mars": "design|U|mars"}
def delta(body, opt, lengthen_t, scale_share=True):
    o = E213[opt]; p9 = E213["O0_current"]
    a = o["area_m2"] / p9["area_m2"]; k = o["design_kW"] / p9["design_kW"]; b2 = E156[f"{body}|B2"]
    parts = {
        "base_P10_minus_P9": o["total_esm_t"][KEY[body]] - p9["total_esm_t"][KEY[body]],
        "volume_credit_scaled": -S["baseline_volume_charge_t"] * (a - 1),
        "room_lengthening_E214": lengthen_t,
        "habitat_and_thermal_losses_scaled": (b2["losses"]["total_t"] - b2["losses"]["power_t"]) * (k - 1),
        "power_share_removed_scaled": (-E156["R5"]["charge_t"][body] * (k - 1)) if scale_share else 0.0}
    return {kk: round(v, 3) for kk, v in parts.items()}, sum(parts.values())
out = {}
start = {"moon": E181["moon_raw"], "mars": E181["mars_raw"]}
out["C1_start_matches_E181_published"] = {"moon": round(start["moon"], 1), "mars": round(start["mars"], 1), "pass": (round(start["moon"], 1), round(start["mars"], 1)) == (201.2, 209.1)}
# C2: the same deltas on E-230's old start (E-157, 201.0 / 208.6) without share scaling reproduce E-230
c2 = {b: round({"moon": 201.0, "mars": 208.6}[b] + delta(b, "O1_restore_52_5_with_EVA", E214["A_lengthen"]["d_esm_t"], scale_share=False)[1], 1) for b in KEY}
out["C2_reproduce_E230"] = {"ours": c2, "E230": {b: E230["P10"][b]["total_t"] for b in KEY}}
out["C2_pass"] = all(abs(c2[b] - E230["P10"][b]["total_t"]) <= 0.1 for b in KEY)
P = {}
for b in KEY:
    parts, d = delta(b, "O1_restore_52_5_with_EVA", E214["A_lengthen"]["d_esm_t"])
    P[b] = {"start_E181": round(start[b], 2), "lines": parts, "change_t": round(d, 2), "total_t": round(start[b] + d, 1), "change_pct": round(100 * d / start[b], 1)}
out["P10"] = P
out["DECOY_K2_50pct"] = {b: round(start[b] + delta(b, "K2_decoy_50_of_base", 0.0)[1], 1) for b in KEY}
out["DECOY_pass"] = all(out["DECOY_K2_50pct"][b] < start[b] for b in KEY)
out["vs_E230_t"] = {b: round(P[b]["total_t"] - E230["P10"][b]["total_t"], 1) for b in KEY}
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
