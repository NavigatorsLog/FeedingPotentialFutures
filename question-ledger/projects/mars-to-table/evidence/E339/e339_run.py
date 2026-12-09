"""E-339 instrument (prereg_E339.md). Reuses E-049's inputs and rules, E-058's peak rule and E-138's cooling code unchanged."""
import json, math, sys, hashlib
R = "/home/claude/m2t_research/"
E5 = json.load(open(R + "E032/e005_inputs_frozen.json")); C = dict(E5["from_E004"]["from_E003"]["from_E002"]["crops"]); C.update(E5["new_crops"])
LT = E5["from_E004"]["from_E003"]["from_E002"]["lighting"]
E48 = json.load(open(R + "E048/E048_results.json")); NLD = E48["nonlighting_kW_per_m2"]["design"]; NLT = E48["nonlighting_kW_per_m2"]["target"]
I49 = json.load(open(R + "E049/inputs_frozen.json")); CM = I49["commons"]; CREW = I49["crew"]; VR = I49["volume_rule"]
E15 = json.load(open(R + "E015/E015_results.json"))["cases"]["nominal"]
PP = json.load(open(R + "E071/peaks_e058.json"))["photoperiod_h"]
I138 = json.load(open(R + "E138/inputs_frozen.json"))

def growth(area):
    dli = {c: (28 if c == "kale" else C[c]["dli_mol_m2_d"]) for c in area}
    kw_m2 = {c: dli[c] / (LT["led_efficacy_umol_per_J"] * 1e-6 * LT["delivery_fraction"]) / 3.6e6 / 24 for c in area}
    light = {c: area[c] * kw_m2[c] for c in area}; A = sum(area.values()); L = sum(light.values())
    peak_light = sum(light[c] * 24 / PP[c] for c in area)
    return dict(lit_area_m2=A, lighting_kW=L, design_kW=L + NLD * A, target_kW=L + NLT * A, peak_light_kW=peak_light, peak_design_kW=peak_light + NLD * A)

def commons(inedible_t):
    r = CM["residue_loop"]; bio_m3 = inedible_t * 1000 / r["bioreactor_loading_g_L_d"] / 1000
    ox_kw = r["oxidizer_kwe"] * r["oxidized_frac"] * inedible_t / r["oxidizer_rated_kg_d"]
    mu = CM["mushroom"]; fresh_kg = mu["fresh_g_pp_d"] * CREW / 1000; dry = fresh_kg / mu["be_nominal"]; wet = dry / (1 - mu["moisture"])
    mush_kW = wet * mu["cp_kJ_kgK"] * mu["pasteurize_dT_K"] / mu["heater_eff"] / 86400 + mu["fans_humidifier_kW"]
    return E15["power_kw"]["total"] + bio_m3 * r["bioreactor_kw_per_m3"] + ox_kw + mush_kW

def earth(heat_design, connected, harvest, I=I138):   # E-138 R2 and R4, unchanged apart from inputs
    heat = heat_design + harvest
    cop0 = I["chiller_EER_AHRI"] / 3.412; cop = cop0 * (1 - I["derate_per_K"] * (I["design_dry_bulb_C"] - I["AHRI_air_C"]))
    pw = heat / cop; cond = heat + pw; fans = I["fan_frac"] * cond
    return dict(heat_kW=heat, chiller_kW=pw, condenser_heat_kW=cond, fans_kW=fans, unit_capacity_kW=heat * I["chiller_unit_share"],
                design_day_kW=connected + harvest + pw + fans, chiller_COP_40C=cop)

def rollup(area, inedible, harvest):
    g = growth(area); cm = commons(inedible)
    out = dict(growth=g, commons_kW=cm, connected_kW=g["design_kW"] + cm, peak_connected_kW=g["peak_design_kW"] + cm)
    out["earth"] = earth(g["design_kW"], out["connected_kW"], harvest); return out

if __name__ == "__main__":
    A46 = json.load(open(R + "E046/E046_partA_results.json"))["rules"]["R2"]
    O1 = json.load(open(R + "E213/_run_O1_restore_52_5_with_EVA.json"))["rules"]["R2"]
    res = {"script_sha256": hashlib.sha256(open(__file__, "rb").read()).hexdigest()}
    # C1: P9 reproduces E-049 / E-058 / C-288
    p9 = rollup(A46["area_by_crop_P9"], A46["P9"]["inedible"], I138["harvest_avg_kW"])
    want = dict(design=267.8, target=147.4, commons=4.92, connected=272.7, peak_design=311.83, peak_connected=316.75)
    got = dict(design=p9["growth"]["design_kW"], target=p9["growth"]["target_kW"], commons=p9["commons_kW"], connected=p9["connected_kW"],
               peak_design=p9["growth"]["peak_design_kW"], peak_connected=p9["peak_connected_kW"])
    res["C1"] = dict(got={k: round(v, 3) for k, v in got.items()}, want=want, pass_=all(abs(got[k] - want[k]) <= 0.05 for k in want))
    # C2: E-138 on its own inputs
    e = earth(I138["heat_design_kW"], I138["connected_kW"], I138["harvest_avg_kW"])
    w2 = dict(heat_kW=275.5, chiller_kW=100.6, condenser_heat_kW=376.1, design_day_kW=388.6)
    res["C2"] = dict(got={k: round(e[k], 3) for k in w2}, want=w2, pass_=all(abs(e[k] - w2[k]) <= 0.05 for k in w2))
    # C3 decoy: double every area
    d2 = growth({c: 2 * v for c, v in A46["area_by_crop_P9"].items()}); d1 = growth(A46["area_by_crop_P9"])
    res["C3"] = dict(ratio_lighting=d2["lighting_kW"] / d1["lighting_kW"], ratio_design=d2["design_kW"] / d1["design_kW"],
                     pass_=abs(d2["lighting_kW"] / d1["lighting_kW"] - 2) < 1e-9 and abs(d2["design_kW"] / d1["design_kW"] - 2) < 1e-9)
    if not (res["C1"]["pass_"] and res["C2"]["pass_"] and res["C3"]["pass_"]):
        json.dump(res, open("results_E339.json", "w"), indent=1); print(json.dumps(res, indent=1)); sys.exit("control failed: nothing used")
    # P10
    ratio = sum(O1["area_by_crop_P9"].values()) / sum(A46["area_by_crop_P9"].values())
    p10 = rollup(O1["area_by_crop_P9"], O1["P9"]["inedible"], I138["harvest_avg_kW"])
    p10_hi = rollup(O1["area_by_crop_P9"], O1["P9"]["inedible"], I138["harvest_avg_kW"] * ratio)
    res["P10"] = p10; res["P10_harvest_scaled"] = dict(harvest_kW=I138["harvest_avg_kW"] * ratio, earth=p10_hi["earth"])
    res["P10_checks"] = dict(design_matches_E213=abs(p10["growth"]["design_kW"] - O1["P9"]["design_kW"]) < 0.01, lit_area_ratio=ratio,
                             duty_vs_E336_range=[291.1, 296.2], duty_in_range=291.1 <= p10["earth"]["heat_kW"] <= 296.2,
                             two_of_three_need_kW_each=p10["earth"]["heat_kW"] / 2, old_unit_kW=137.8)
    json.dump(res, open("results_E339.json", "w"), indent=1)
    print(json.dumps({k: res[k] for k in ("C1", "C2", "C3", "P10_checks")}, indent=1))
    g = p10["growth"]; ea = p10["earth"]
    print("P10: design %.1f target %.1f peak design %.1f commons %.2f connected %.1f peak connected %.1f" % (g["design_kW"], g["target_kW"], g["peak_design_kW"], p10["commons_kW"], p10["connected_kW"], p10["peak_connected_kW"]))
    print("Earth: heat %.1f chillers %.1f cond %.1f fans %.1f unit %.1f site %.1f; harvest-scaled site %.1f" % (ea["heat_kW"], ea["chiller_kW"], ea["condenser_heat_kW"], ea["fans_kW"], ea["unit_capacity_kW"], ea["design_day_kW"], p10_hi["earth"]["design_day_kW"]))
