"""E-400 tray root-zone specification (OI-529). Usage: python3 run_E400.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, os, shutil, subprocess

I = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "inputs_E400.json")))
T = I["tray"]; W = I["water"]; G = I["g"]; AR = I["arcillite"]
RHO, MU = W["rho"], W["mu_Pa_s"]; NU = MU / RHO


def film(Q_L_min, width_m, g, slope):
    """Nusselt laminar film on an incline: depth, mean speed, film Reynolds number."""
    q = Q_L_min / 60000.0 / width_m                       # m2/s per unit width
    h = (3 * MU * q / (RHO * g * slope)) ** (1 / 3)
    u = RHO * g * slope * h ** 2 / (3 * MU)
    return dict(h_mm=h * 1e3, u_m_s=u, Re_f=4 * q / NU, massbal=u * h * width_m * 60000.0 / Q_L_min)


def spec(name, c):
    n, w = c["channels"], c["ch_w_m"]
    fit_w = n * w + (n + 1) * I["wall_m"]["value"]
    trays = math.ceil(c["area_m2"] / T["area_m2"] - 1e-9)
    dens = c["plants_per_tray"] / T["area_m2"]
    out = dict(method=c["method"], channels=n, ch_w_m=w, depth_m=c["depth_m"], fit_width_m=round(fit_w, 3),
               R1_fits=fit_w <= T["w_m"] + 1e-9 and T["w_m"] <= T["hatch_m"],
               trays=trays, plants_per_tray=c["plants_per_tray"], plants=trays * c["plants_per_tray"],
               density_m2=round(dens, 2), area_covered_m2=round(trays * T["area_m2"], 2))
    band = I["density_band_per_m2"].get(name)
    out["density_in_band"] = None if band is None else (band[0] * 0.98 <= dens <= band[1] * 1.02)
    out["evidence"] = c["evidence"]
    # film water per tray (design flow, design slope) at each gravity, and the band
    fl = {}
    for site, g in G.items():
        f = film(I["flow_L_min_per_channel"]["design"], w, g, I["slope"]["design"])
        f1 = film(I["flow_L_min_per_channel"]["design"], w, g, I["slope"]["also_report"])
        lo = film(I["flow_L_min_per_channel"]["band"][0], w, g, I["slope"]["design"])
        hi = film(I["flow_L_min_per_channel"]["band"][1], w, g, I["slope"]["also_report"])
        wet = n * w * T["l_m"]
        fl[site] = dict(h_mm=round(f["h_mm"], 3), h_mm_1pct=round(f1["h_mm"], 3), Re_f=round(f["Re_f"], 1),
                        film_L=round(wet * f["h_mm"], 4), film_L_band=[round(wet * lo["h_mm"], 4), round(wet * hi["h_mm"], 4)],
                        massbal=f["massbal"], Re_hi=hi["Re_f"])
    out["film"] = fl
    vm = c["media_m"] * T["area_m2"] * 1000.0               # litres of media
    out["media_L"] = round(vm, 3)
    out["media_dry_kg"] = [round(vm * AR["bulk_kg_L"][0], 2), round(vm * AR["bulk_kg_L"][1], 2)]
    out["media_water_kg"] = [round(vm * AR["water_frac"][0], 2), round(vm * AR["water_frac"][1], 2)]
    days = c.get("standing_fruit_d", c["cycle_d"])
    edible = c["fresh_g_m2_d"] * days * T["area_m2"] / 1000.0
    out["edible_fresh_kg"] = round(edible, 2)
    film_max = max(v["film_L_band"][1] for v in fl.values())   # worst gravity, high flow, low slope
    tb = I["tray_body_kg"]
    lb_plan = tb["plan"] + out["media_dry_kg"][1] + out["media_water_kg"][1] + film_max + edible
    lb_hi = tb["band"][1] + out["media_dry_kg"][1] + out["media_water_kg"][1] + film_max + edible
    out["mass_lower_bound_kg"] = dict(plan=round(lb_plan, 2), tray_body_high=round(lb_hi, 2))
    out["R2_pass"] = lb_plan <= T["loaded_limit_kg"]
    out["R2_flag_80pct"] = lb_plan > 0.8 * T["loaded_limit_kg"]
    out["R2_pass_tray_body_high"] = lb_hi <= T["loaded_limit_kg"]
    out["R3_grade"] = c["evidence"]
    # tray water per m2 (film plus media water), for the thermal check
    out["tray_water_L_m2"] = dict((site, round((v["film_L"]) / T["area_m2"], 3)) for site, v in fl.items())
    out["tray_water_L_m2_high"] = round((film_max + out["media_water_kg"][1]) / T["area_m2"], 3)
    out["tray_water_L_m2_low"] = round((min(v["film_L_band"][0] for v in fl.values()) + out["media_water_kg"][0]) / T["area_m2"], 3)
    out["channels_total"] = trays * n
    return out


R = {"crops": {k: spec(k, c) for k, c in I["crops"].items()}}
C = R["crops"]
tot_trays = sum(v["trays"] for v in C.values()); tot_area = sum(c["area_m2"] for c in I["crops"].values())
lit = I["module"]["lit_m2"]; lit_tot = sum(lit.values())
R["totals"] = dict(trays=tot_trays, lit_area_m2=round(tot_area, 2), tray_area_m2=round(tot_trays * T["area_m2"], 2),
                   channels=sum(v["channels_total"] for v in C.values()), module_lit_total_m2=lit_tot)

# R4: trays cover each P10 area, total within one tray per crop of the area
R["R4"] = dict(each_covers=all(v["area_covered_m2"] >= I["crops"][k]["area_m2"] - 1e-9 for k, v in C.items()),
               excess_m2=round(tot_trays * T["area_m2"] - tot_area, 2), PASS=(tot_trays * T["area_m2"] - tot_area) <= len(C) * T["area_m2"])

# R5: circulation flow and pump power per room, room share by lit area
ch_per_m2 = R["totals"]["channels"] / tot_area
P = I["pump"]; R5 = {}
for room, a in lit.items():
    Q = ch_per_m2 * a * I["flow_L_min_per_channel"]["design"] / 60000.0       # m3/s
    kw = {h: Q * h * 1e3 / P["eta"] / 1e3 for h in (P["head_kPa"]["band"][0], P["head_kPa"]["mid"], P["head_kPa"]["band"][1])}
    Qhi = ch_per_m2 * a * I["flow_L_min_per_channel"]["band"][1] / 60000.0
    R5[room] = dict(flow_L_s=round(Q * 1e3, 2), flow_L_s_at_2Lmin=round(Qhi * 1e3, 2),
                    pump_kW_at_head=dict((str(k), round(v, 2)) for k, v in kw.items()))
duty_min = P["P_NS_duty_kW"][0]
R["R5"] = dict(rooms=R5, PASS=all(r["pump_kW_at_head"][str(P["head_kPa"]["mid"])] <= duty_min for r in R5.values()),
               band_crosses=any(r["pump_kW_at_head"][str(P["head_kPa"]["band"][1])] > duty_min for r in R5.values()))

# R6: module solution inventory per lit m2 against the 50 L/m2 thermal assumption
def inv(key):
    w = sum(C[k][key] * I["crops"][k]["area_m2"] for k in C) / tot_area      # tray water, L per m2, area weighted
    return w
tray_lo, tray_hi = inv("tray_water_L_m2_low"), inv("tray_water_L_m2_high")
tank = I["module"]["tank_max_L"]
R6 = dict(tray_L_m2=[round(tray_lo, 3), round(tray_hi, 3)],
          with_tank_L_m2=dict((room, [round(tray_lo + tank / a, 2), round(tray_hi + tank / a, 2)]) for room, a in lit.items()))
hi_all = max(v[1] for v in R6["with_tank_L_m2"].values())
R6["assumption_L_m2"] = I["thermal_assumption_L_m2"]["value"]
R6["ratio_best_case"] = round(hi_all / R6["assumption_L_m2"], 3)
R6["PASS"] = hi_all >= R6["assumption_L_m2"]
R["R6"] = R6

# R8: gravity, film depth and channel drainage
R["R8"] = dict((site, dict(flat_h_mm=C["wheat"]["film"][site]["h_mm"], channel_h_mm=C["peanut"]["film"][site]["h_mm"],
                           flat_h_mm_1pct=C["wheat"]["film"][site]["h_mm_1pct"])) for site in G)

# R1 and R3 summaries
R["R1"] = dict(PASS=all(v["R1_fits"] for v in C.values()), depths_m=sorted({v["depth_m"] for v in C.values()}),
               tier_clearance="not recorded in the inputs found; open")
R["R2"] = dict(PASS=all(v["R2_pass"] for v in C.values()), flag_80pct=[k for k, v in C.items() if v["R2_flag_80pct"]],
               fail_tray_body_high=[k for k, v in C.items() if not v["R2_pass_tray_body_high"]],
               note="lower bound: excludes stems, leaves, roots and root-mat water")
R["R3"] = dict(PASS=all(v["evidence"] == "direct" and v["density_in_band"] for v in C.values()),
               partial=[k for k, v in C.items() if v["evidence"] != "direct"],
               density_out_of_band=[k for k, v in C.items() if v["density_in_band"] is False])

# decoy: potato in deep water culture must fail R3 even though it passes mass and water
D = I["decoy"]
R["decoy"] = dict(name=D["name"], standing_L_m2=D["standing_m"] * 1000, R3_rejects=D["evidence"] != "direct",
                  would_pass_R6_alone=(D["standing_m"] * 1000 + tank / min(lit.values())) >= R6["assumption_L_m2"])

# controls
C1 = all(abs(v["density_m2"] * T["area_m2"] - v["plants_per_tray"]) < 0.01 for v in C.values())
C2 = all(abs(f["massbal"] - 1) < 1e-9 for v in C.values() for f in v["film"].values())
C3 = all(f["Re_hi"] < 1000 for v in C.values() for f in v["film"].values())
R["controls"] = dict(C1_density_identity=C1, C2_film_mass_balance=C2, C3_laminar_Re_lt_1000=C3)

# R7: rerun the current freeze model (E-376 copy) with the specified water, best case (tray high plus tank)
here = os.path.dirname(os.path.abspath(__file__)); sb = os.path.join(here, "sb")
src = os.path.join(here, "..", "E376", "G")
if os.path.isdir(sb): shutil.rmtree(sb)
shutil.copytree(src, sb)
def run_freeze(tray_L_m2, tag):
    d = os.path.join(sb, "E068"); S = json.load(open(os.path.join(d, "sources_e068.json")))
    S["tray_water_L_m2"]["value"] = tray_L_m2
    json.dump(S, open(os.path.join(d, "sources_e068.json"), "w"), indent=1)
    subprocess.run([sys.executable, "e068_freeze.py", f"freeze_{tag}.json"], cwd=d, check=True)
    return json.load(open(os.path.join(d, f"freeze_{tag}.json")))
rep = run_freeze(50, "repro")
best = round(hi_all, 3); low = round(tray_lo + tank / max(lit.values()), 3)
fb, fl_ = run_freeze(best, "best"), run_freeze(low, "low")
C4 = abs(rep["sites"]["mars"]["hold_h_50mm_k_high"] - I["rerun"]["repro_hold_mars_h"]) < 1e-9 and \
     abs(rep["sites"]["moon"]["hold_h_at_3x_mli"] - I["rerun"]["repro_moon_h"][0]) < 1e-9
R["controls"]["C4_rerun_reproduces_E376"] = C4
def pick(f): return dict(mars_hold_h_50mm=round(f["sites"]["mars"]["hold_h_50mm_k_high"], 2),
                         mars_thickness_mm_k_high=round(f["sites"]["mars"]["thickness_mm_k_high"], 0),
                         mars_achievable=f["sites"]["mars"]["achievable"],
                         moon_hold_h=[round(f["sites"]["moon"]["hold_h_at_3x_mli"], 1), round(f["sites"]["moon"]["hold_h_at_mli_lab"], 1)],
                         moon_achievable=f["sites"]["moon"]["achievable"], q_max_moon_W_m2=round(f["sites"]["moon"]["q_max_W_m2"], 3))
R["R7"] = dict(water_L_m2=dict(assumed=50, best=best, low=low), at_50=pick(rep), at_best=pick(fb), at_low=pick(fl_),
               e064_bridge_h=dict(at_50=round(I["rerun"]["e064_bridge_h"], 2), at_best=round(I["rerun"]["e064_bridge_h"] * best / 50, 2),
                                  at_low=round(I["rerun"]["e064_bridge_h"] * low / 50, 2)),
               moon_still_achievable=fb["sites"]["moon"]["achievable"])
R["controls"]["all_pass"] = all(v for k, v in R["controls"].items() if k != "all_pass")
json.dump(R, open(sys.argv[1], "w"), indent=1)
print(json.dumps({k: R[k] for k in ("totals", "R1", "R2", "R3", "R4", "R6", "R7", "R8", "controls", "decoy")}, indent=1))
