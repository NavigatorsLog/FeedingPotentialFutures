"""E-485: room tables for the refitted crop plan, gate B. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, re, sys, os
import rebuilt as B
from build_leg import J, P, diff
from chain import chain, floors_from_places, PLACES, E49, STORED, W, G
DAYS = dict(lettuce=28, kale=85, pepper=85, white_potato=132, sweet_potato=85, peanut=104, dry_bean=85, wheat=90)
FRESH = dict(wheat=23.01, white_potato=101.25, sweet_potato=108.71, peanut=6.02, dry_bean=11.33, lettuce=131.35, kale=131.35, pepper=148.94)   # E-132; the last three solved from its G1 total (BVAD values)
TSEC = dict(nominal=dict(wheat=248, dry_bean=308, white_potato=173, sweet_potato=173, peanut=173), high=dict(wheat=368, dry_bean=488, white_potato=218, sweet_potato=218, peanut=218))
LEV = E49 and dict(lettuce=4, pepper=1)
def e189(lit, exch):
    """Ethylene side stream, rebuilt from E-189's written method: 2.5 umol/m2/d, twice that at peak, 90% per pass, 10 ppb, bed 0.05 m at 0.5 m/s."""
    o = {}; vm = 8.314 * 296.15 / 56500
    for g in G:
        p = 2 * 2.5e-6 * lit[g] / 24 * vm * 1e9; q = p / 10 / .9; bed = q / 3600 / .5 * .05
        o[g] = dict(B_Qs_m3_h=round(q), B_charge_kg=round(bed * 800, 1), B_carbon_kg=round(bed * 500, 1), B_fan_W=round(q / 3600 * 300 / .5), B_ppb_peak_with_exchange=round(p / (q * .9 + exch[g]), 1), A_ppb_peak=round(p / exch[g]))
    return o
def harvest(o, places):
    r = J("E369/sb_P10/E132/results_E132.json"); oldF = {m["name"]: m["crops"] for m in E49["rules"]["R2"]["modules"]}; M = {m["name"]: m for m in o["E049"]["rules"]["R2"]["modules"]}; tot = 0; tab = {}
    trays = {g: {c: (n / 2 if c == "pepper" else n) for c, n in v.items()} for g, v in places.items()}; per = lambda d: {c: n / DAYS[c] for c, n in d.items()}
    for g in G:
        t = per(trays[g]); old = {c: f / .33 / DAYS[c] for c, f in oldF[g].items()}; tot += sum(t.values()); R = r["rooms"][g]
        for case in ("nominal", "high"):
            S = TSEC[case]; busy = sum(t[c] * S[c] for c in t if c in S)
            if g == "G1": busy += R[case]["gantry_util"] * 72000 - sum(old[c] * S[c] for c in old if c in S) + max(0, sum(t[c] - old[c] for c in ("lettuce", "kale"))) * S["dry_bean"]
            R[case]["gantry_util"] = busy / 72000; R[case]["harvests_per_day"] = sum(t.values()); R[case]["by_crop"] = {c: round(v, 3) for c, v in t.items()}
            R[case]["fresh_kg_per_day"] = sum(FRESH[c] * f * LEV.get(c, 2) * .535 for c, f in M[g]["crops"].items()) / 1000; R[case]["area_m2"] = M[g]["growth_floor_m2"]; R[case]["crew_bvad_h"] = 13 * M[g]["growth_floor_m2"] / 365
        R.pop("low"); tab[g] = dict(trays_per_day=sum(t.values()), by_floor_as_before=sum(f / .33 / DAYS[c] for c, f in M[g]["crops"].items()), stored_before=sum(old.values()))
    V = J("E370/sb_fix/E143/variants_E143.json"); crop = o["E049"]["rules"]["R2"]["totals"]["lit_area_m2"]; base = V["base"]["crew_h_per_day_4_rooms"]
    for v, mn in (("base", 0), ("L", 4), ("S", 10)): V[v]["kg_per_m2"] = [round(x / crop, 2) for x in V[v]["kg"]]; V[v]["mars_pays"] = [x / crop <= 10 for x in V[v]["kg"]]; V[v]["moon_pays"] = [x / crop <= 28 for x in V[v]["kg"]]; V[v]["crew_h_per_day_4_rooms"] = base + tot * mn / 60
    return r, V, dict(rooms=tab, trays_per_day_total=tot)
def flags(o):
    """every judged pass or fail, by name."""
    f = {}
    def walk(x, p):
        if isinstance(x, dict): [walk(v, f"{p}.{k}") for k, v in x.items()]
        elif isinstance(x, list): [walk(v, f"{p}[{i}]") for i, v in enumerate(x)]
        elif isinstance(x, bool): f[p] = x
    for k in ("E161", "E178", "E179", "E180", "E188k", "E195", "E185", "E185p", "E186", "E186p", "E187", "E196"): walk(o[k], k)
    walk(o["E188"]["options"]["B"], "E188.B"); f["E188.recommends B"] = o["E188"]["recommend"] == "B"; [f.update({f"E188.K5.{g}": v["pass"]}) for g, v in o["E188"]["K5"].items()]
    for x in o["E150"]["feeders"]: f[f"E150.{x['feeder'].split()[0]}"] = x["passes"]
    f["E151.R1"] = o["E151"]["options"]["C_as_drawn"]["R1"]["pass_"]; f["E166.R1"] = all(v["pass_"] for k, v in o["E166"].items() if k.startswith("R1")); [f.update({f"E141.{g}": o["E141"]["T2_T5"][g]["pass_"]}) for g in G]
    skip = re.compile(r"^(E179\.C1|E185\.C1|E186\.C1|E187\.C1|E185\.controls_pass|E186\.all_pass|E187\.all_pass)|decoy|D1|D2|C2_|raised|fails|K1_low")
    return {k: v for k, v in f.items() if not skip.search(k)}
def sizes(o):
    s = {f"{k} breaker, wire": f"{v['breaker_A']} A, {v['sets']} x {v['size']}" for k, v in o["E151"]["options"]["C_as_drawn"]["runs"].items()}; H = o["E195"]
    for g in G:
        w = H["fluids"]["W"]["by_module"][g]; r = o["E188"]["options"]["B"]["rooms"][g]
        s.update({f"{g} coolant pipe": f"{w['D_mm']} mm", f"{g} exchanger": f"{H['HX'][g]['duty_kW']} kW, {H['HX'][g]['area_m2']} m2", f"{g} pump": f"{w['pump_kW']:.2f} kW", f"{g} fan, duct": f"{r['fan_kW_each']:.1f} kW, {r['day']['V_m3_s'] / 6:.2f} m2", f"{g} heater, diode OR": f"{o['E180']['rating_kW'][g]} kW, {o['E180']['K2'][g]['new_rating_A']} A",
                  f"{g} panel converter": f"{o['E150']['converters_kW'][g]} kW", f"{g} tier blocks": ", ".join(f"{b} {c}" for c, b in o["E141"]["T2_T5"][g]["blocks"].items() if b), f"{g} stock tanks 30 d": ", ".join(f"{k} {v:.1f} L" for k, v in o["E186"]["rooms"][g]["tank_L_30d"].items()), f"{g} make-up tube": o["E185"]["options"]["A"]["branch_tube"][g], f"{g} drain tank": f"{o['E196']['tank_L'][g]:.0f} L"})
    s["reserve tank"] = f"{o['E185']['reserve_tank_m3']:.2f} m3"; s["header tube"] = o["E185"]["options"]["A"]["header_tube"]; s["dosing head"] = f"{o['E186p']['head_L_h']} L/h"; s["main breaker"] = str(o["E342"]["main_breaker_A"]); s["exchange duct"] = f"{o['E166']['R1|0.01']['trunk_duct_D_m']} m"
    return s
if __name__ == "__main__":
    old = chain({m["name"]: m["crops"] for m in E49["rules"]["R2"]["modules"]}); assert all(not diff(old[k], J(f)) for k, f in STORED.items())
    fl = floors_from_places(PLACES); heat = chain(fl); new = chain(fl, .204); out = {}
    T0, T1 = old["E049"]["rules"]["R2"]["totals"], new["E049"]["rules"]["R2"]["totals"]; out["B1"] = dict(change={k: T1[k] / T0[k] - 1 for k in T0}, pass_=all(abs(T1[k] / T0[k] - 1) < 1e-5 for k in T0))
    a, b = flags(old), flags(new); worse = [k for k in a if a[k] and not b.get(k, False)]; better = [k for k in a if not a[k] and b.get(k)]; new_fail = [k for k in b if k not in a and not b[k]]
    out["B2"] = dict(judged=len(a), worse=worse, better=better, still_failing=[k for k in a if not a[k] and not b.get(k)], not_in_old_and_failing=new_fail, pass_=not worse and not new_fail)
    RB = new["E188"]["options"]["B"]["rooms"]; out["B3"] = dict(canopy_heat_alone={g: round(heat["E188"]["options"]["B"]["rooms"][g]["v_canopy"], 4) for g in G}, canopy={g: round(RB[g]["v_canopy"], 4) for g in G}, air_m3_s={g: round(RB[g]["day"]["V_m3_s"], 3) for g in G}, fan_kW={g: round(RB[g]["fan_kW_each"], 3) for g in G}, floor_used_in=[g for g in G if RB[g]["v_canopy"] - heat["E188"]["options"]["B"]["rooms"][g]["v_canopy"] > 1e-9], pass_=all(.20 <= RB[g]["v_canopy"] <= .70 for g in G))
    PKd = {g: new["E195_in"]["heat_peak_kW"][g] / 2 for g in G}; out["B4"] = dict(duty={g: new["E195"]["HX"][g]["duty_kW"] for g in G}, half={g: PKd[g] for g in G}, pass_=all(new["E195"]["HX"][g]["duty_kW"] >= 1.2 * PKd[g] - .05 for g in G))
    e, e3 = J("E482/results_E482_A2.json")["new"], J("E482/results_E482_A3.json")["rooms"]; cmp = {}
    for g in G: cmp[g] = {"light peak kW": [new["peaks"]["peaks"][g]["peak_light"], e[g]["light_peak_kW"]], "water kg/d": [new["E185_in"]["transp_kg_d"][g], e[g]["water_kg_d"]], "air m3/s": [RB[g]["day"]["V_m3_s"], e3[g]["air_m3_s"]], "running kW": [new["E188k"]["K1"][g]["running_kW"], e3[g]["running_kW"]], "half loop kW": [PKd[g], e[g]["half_loop_kW"]]}
    off = {f"{g} {k}": round(100 * (v[0] / v[1] - 1), 1) for g in G for k, v in cmp[g].items()}; out["B5"] = dict(pairs=cmp, off_pct=off, over_3=[k for k, v in off.items() if abs(v) > 3], pass_=all(abs(v) <= 3 for v in off.values()))
    dfl = {g: dict(v) for g, v in fl.items()}; dfl["G4"] = {"wheat": fl["G4"]["wheat"] * 1.3}; dec = chain(dfl, .204, water_only=True); fd = flags(dec); hx = dec["E195"]["HX"]["G4"]["duty_kW"]; sd, sn = sizes(dec), sizes(new); out["B6"] = dict(rules_broken=[k for k in b if b[k] and not fd.get(k, False)], canopy_G4=round(dec["E188"]["options"]["B"]["rooms"]["G4"]["v_canopy"], 3), G4_exchanger_needs_kW=hx, over_drawn_exchanger=hx > new["E195"]["HX"]["G4"]["duty_kW"]); out["B6"]["pass_"] = bool(out["B6"]["rules_broken"]) or out["B6"]["over_drawn_exchanger"]
    so = sizes(old); out["sizes_changed"] = {k: [so[k], sn[k]] for k in so if so[k] != sn[k]}; out["sizes_same"] = [k for k in so if so[k] == sn[k]]
    c166 = J("E374/ctrl/E166/inputs_frozen.json"); chk = e189(c166["lit_m2"], J("E374/ctrl/E166/results_E166.json")["R1|0.01"]["room_m3_h"]); prt = json.load(open("/home/claude/draw_build/E189/results_E189.json"))["H44"]; out["E189_printed_values_that_differ"] = [str(x) for x in diff(chk, prt)]; M1 = {m["name"]: m for m in new["E049"]["rules"]["R2"]["modules"]}; new["E189"] = dict(H44=e189({g: M1[g]["lit_area_m2"] for g in G}, new["E166"]["R1|0.01"]["room_m3_h"]))
    new["E132"], new["E143v"], out["harvest"] = harvest(new, PLACES); out["variants"] = {k: dict(kg_per_m2=v["kg_per_m2"], crew=v["crew_h_per_day_4_rooms"], mars=v["mars_pays"], moon=v["moon_pays"]) for k, v in new["E143v"].items()}
    M0 = {m["name"]: m for m in old["E049"]["rules"]["R2"]["modules"]}; A0, A1 = old["e062"]["partA"]["modules"], new["e062"]["partA"]["modules"]
    out["rooms"] = {g: {k: [round(x, 2) for x in v] for k, v in {"lit m2": (M0[g]["lit_area_m2"], M1[g]["lit_area_m2"]), "light avg": (M0[g]["lighting_kW"], M1[g]["lighting_kW"]), "light peak": (old["peaks"]["peaks"][g]["peak_light"], new["peaks"]["peaks"][g]["peak_light"]), "non-light": (A0[g]["nonlight_design"], A1[g]["nonlight_design"]), "design peak": (A0[g]["peak_design"], A1[g]["peak_design"]), "water kg/d": (M0[g]["transp_kg_d"], M1[g]["transp_kg_d"]), "O2 kg/d": (M0[g]["o2_kg_d"], M1[g]["o2_kg_d"])}.items()} for g in G}
    out["plant"] = dict(sched_peak=[old["E205"]["SB_DR82"]["peak_kW"], new["E205"]["SB_DR82"]["peak_kW"]], unstaggered=[old["E205"]["SA"]["peak_kW"], new["E205"]["SA"]["peak_kW"]], main=[old["E342"], new["E342"]], bus=[old["bus_kW"], new["bus_kW"]], hab_kW=[old["E195"]["hab_total_kW"], new["E195"]["hab_total_kW"]], alum_kg=[old["E151"]["options"]["C_as_drawn"]["R4_kg"], new["E151"]["options"]["C_as_drawn"]["R4_kg"]], worst_drop=[old["E151"]["options"]["C_as_drawn"]["R1"]["worst_path"], new["E151"]["options"]["C_as_drawn"]["R1"]["worst_path"]])
    out["gate_B"] = {k: out[k]["pass_"] for k in ("B1", "B2", "B3", "B4", "B5", "B6")}; out["all_pass"] = all(out["gate_B"].values()); W("results_E485.json", out)
    os.makedirs("tables", exist_ok=True); [W(f"tables/{k}.json", v) for k, v in new.items()]
    print(json.dumps({k: v for k, v in out.items() if k not in ("sizes_same",)}, indent=1, default=str))
