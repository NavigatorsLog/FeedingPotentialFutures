"""E-340 S2: per-room peaks by E-058's rule (lights in a crop's area all on at once; BVAD photoperiods). Unrounded."""
import json, sys
R = "/home/claude/m2t_research"
PP = json.load(open(R + "/E071/peaks_e058.json"))["photoperiod_h"]
E5 = json.load(open(R + "/E032/e005_inputs_frozen.json")); C = dict(E5["from_E004"]["from_E003"]["from_E002"]["crops"]); C.update(E5["new_crops"])
LT = E5["from_E004"]["from_E003"]["from_E002"]["lighting"]; VR = json.load(open(R + "/E049/inputs_frozen.json"))["volume_rule"]
def peaks(e49):
    out = {}
    for m in e49["rules"]["R2"]["modules"]:
        pl = 0.0
        for c, f in m["crops"].items():                       # f is growth floor; lit area = floor x (1 - aisle) x levels (E-049 R1, inverted)
            dli = 28 if c == "kale" else C[c]["dli_mol_m2_d"]
            kw_m2 = dli / (LT["led_efficacy_umol_per_J"] * 1e-6 * LT["delivery_fraction"]) / 3.6e6 / 24
            pl += f * (1 - VR["aisle_frac"]) * VR["levels"][c] * kw_m2 * 24 / PP[c]
        out[m["name"]] = dict(peak_light=pl, peak_design=pl + m["design_kW"] - m["lighting_kW"])
    return out
if __name__ == "__main__":
    json.dump({"photoperiod_h": PP, "peaks": peaks(json.load(open(sys.argv[1])))}, open(sys.argv[2], "w"), indent=1)
