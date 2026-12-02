"""E-230: P10 restatement of the Moon and Mars mass totals (OI-270 step 1). Usage: python3 e230_run.py results_E230.json
Same chain as E-157 (base U design + DR-44 vessels + tier + E-156 power hardware and losses + DR-61 reactor fleet),
with the P10 base (E-213 option O1), the P10 vessel lengthening (E-214 A), and loads scaled to P10 design power [CL]."""
import json, sys
R = "/home/claude/m2t_research"
E213 = json.load(open(f"{R}/E213/results_E213.json"))["options"]; E214 = json.load(open(f"{R}/E214/results_E214.json"))
S = json.load(open(f"{R}/E071/sizing_dr46.json"))["volume"]; E156 = json.load(open(f"{R}/E156/results_E156.json"))
KEY = {"moon": "design|U|moon_fission", "mars": "design|U|mars"}
def chain(body, opt, lengthen_t=0.0):
    o = E213[opt]; p9 = E213["O0_current"]
    a_ratio = o["area_m2"] / p9["area_m2"]; kw_ratio = o["design_kW"] / p9["design_kW"]
    base = o["total_esm_t"][KEY[body]]
    dr44 = S["vessel_charge_t_dr44"] + lengthen_t - S["baseline_volume_charge_t"] * a_ratio      # vessels replace the area-scaled volume charge [CL]
    b2 = E156[f"{body}|B2"]
    e156 = b2["hardware_kg"] / 1000 + b2["losses"]["total_t"] * kw_ratio                         # losses scale with design power [CL]
    share = E156["R5"]["charge_t"][body]; fleet = E156["R5"]["fleet_t"]
    total = base + dr44 + S["tier_t"] + e156 - share + fleet - b2["losses"]["power_t"] * kw_ratio
    return dict(base=round(base, 2), dr44_added=round(dr44, 2), tier=S["tier_t"], e156=round(e156, 2), reactor_share_removed=share, fleet=fleet,
                power_losses_removed=round(b2["losses"]["power_t"] * kw_ratio, 2), total_t=round(total, 1), area_ratio=round(a_ratio, 4), kW_ratio=round(kw_ratio, 4))
out = {}
out["C1_P9_reproduces_E157"] = {b: chain(b, "O0_current")["total_t"] for b in KEY}
out["C1_pass"] = out["C1_P9_reproduces_E157"] == {"moon": 201.0, "mars": 208.6}
L = E214["A_lengthen"]["d_esm_t"]
out["P10"] = {b: chain(b, "O1_restore_52_5_with_EVA", L) for b in KEY}
out["DECOY_K2_50pct"] = {b: chain(b, "K2_decoy_50_of_base")["total_t"] for b in KEY}
out["DECOY_pass"] = all(out["DECOY_K2_50pct"][b] < 201.0 + (7.6 if b == "mars" else 0) for b in KEY)
out["change_vs_P9_t"] = {b: round(out["P10"][b]["total_t"] - out["C1_P9_reproduces_E157"][b], 1) for b in KEY}
out["change_vs_P9_pct"] = {b: round(100 * out["change_vs_P9_t"][b] / out["C1_P9_reproduces_E157"][b], 1) for b in KEY}
out["unscaled_losses_moon"] = round(out["P10"]["moon"]["total_t"] - (out["P10"]["moon"]["e156"] - E156["moon|B2"]["hardware_kg"] / 1000 - E156["moon|B2"]["losses"]["total_t"]) + (out["P10"]["moon"]["power_losses_removed"] - E156["moon|B2"]["losses"]["power_t"]), 1)
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
