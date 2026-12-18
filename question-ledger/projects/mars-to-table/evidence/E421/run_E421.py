import json, runpy, io, contextlib, sys, math
I = {k: v["v"] for k, v in json.load(open("inputs_E421.json")).items()}
sys.argv = ["x", "/tmp/_e421_e408.json"]
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path(I["e408_script"])
B, model, automate, names, E8 = g["B"], g["model"], g["automate"], g["names"], g["I"]
cellsfx = tuple(I["cell_line_suffixes"]); W = I["w_room_day"]; R4 = I["rooms"] * 7; A, Acons = I["allowance_h"]
def nc(d): return {k: v for k, v in d.items() if not k.endswith(cellsfx)}
def auto_nc(i, **kw):
    l, f = model(B, i, **kw); return nc(automate(l, f, i))
base_nc = {n: auto_nc(i) for i, n in enumerate(names)}
tot = lambda d: sum(d.values())
o = {}
o["C1"] = {"central_w075": round(tot(base_nc["central"]) + 0.75 * R4, 1)}; o["C1"]["PASS"] = o["C1"]["central_w075"] == I["e408_cell_central_h"]
M0 = {n: round(tot(base_nc[n]) + W[i] * R4, 2) for i, n in enumerate(names)}; o["M0"] = M0
C = E8["candidates"]; P = B["plan"]
def save(i, **kw): return tot(base_nc[names[i]]) - tot(auto_nc(i, **kw))
L1 = {}
for i, n in enumerate(names):
    s = {}
    s["S1_seed_mats"] = save(i, sow_override={"wheat:sow": C["S1_wheat_seed_mats"]["sow_min_per_tray"]})
    tips = C["S2_sweet_potato_tips"]["g_fresh_per_plant_cycle"] / 1000 * 4 * P["sweet_potato"]["trays"] / P["sweet_potato"]["cycle_d"] * 7
    kale = P["kale"]["area_m2"] * P["kale"]["g_m2_d"] * 7 / 1000
    s["S2_tips_replace_kale"] = min(1.0, tips / kale) * sum(v for k, v in base_nc[n].items() if k.startswith("kale:"))
    s["S3_kale_once"] = save(i, events_override={"kale:harvest": 1})
    s["S4_pepper_unpruned"] = save(i, drop=("pepper:prune",))
    lk = model(B, i)[0]
    s["S5_stick_straight_in"] = save(i, drop=tuple(k for k in lk if k.endswith(":transfer")))
    L1[n] = {k: round(v, 2) for k, v in s.items()}
o["L1_savings_in_cell_case"] = L1
L1tot = {n: round(sum(L1[n].values()), 2) for n in names}; o["L1_total"] = L1tot
# rule: central with L1 and w at E-132 low
nonw_c = tot(base_nc["central"]) - L1tot["central"]
o["test_path_central_w04"] = round(nonw_c + W[0] * R4, 2)
o["VERDICT"] = "CLOSABLE BY TESTS" if o["test_path_central_w04"] <= A else "NOT CLOSABLE BY TESTS"
o["break_even_w_with_L1"] = round((A - nonw_c) / R4, 3)
o["break_even_w_without_L1"] = round((A - tot(base_nc["central"])) / R4, 3)
# model levers, central
fac = model(B, 1)[1]; up = E8["automation_upkeep_factor"]["value"][1]
L3 = E8["A1_daily_check"]["review_h_per_wk_eden"] * (fac["geomean"] - fac["rooms"]) * up
maint_c = sum(v for k, v in base_nc["central"].items() if k.startswith("maint:"))
L4 = maint_c - maint_c / up
o["L3_review_by_rooms_h"] = round(L3, 2); o["L4_upkeep_1p0_h"] = round(L4, 2)
combos = {}
for name, extra in {"L1+w0.4": 0, "L1+w0.4+L3": L3, "L1+w0.4+L4": L4, "L1+w0.4+L3+L4": L3 + L4}.items():
    t = o["test_path_central_w04"] - extra
    combos[name] = {"total_h": round(t, 2), "gap_to_47.4_h": round(t - A, 2), "cooking_cut_needed_h": round(max(0, t - A), 2),
                    "cooking_cut_pct": round(max(0, t - A) / I["cook_h"] * 100, 1)}
o["combos_central"] = combos
o["M0_central_gap_h"] = round(M0["central"] - A, 2); o["M0_central_cooking_cut_pct"] = round((M0["central"] - A) / I["cook_h"] * 100, 1)
o["conservative_view"] = {"allowance_h": Acons, "best_central_h": combos["L1+w0.4+L3+L4"]["total_h"], "fits": combos["L1+w0.4+L3+L4"]["total_h"] <= Acons}
o["lines_central_nc"] = {k: round(v, 2) for k, v in sorted(base_nc["central"].items(), key=lambda x: -x[1])[:12]}
json.dump(o, open("results_E421.json", "w"), indent=1); print(json.dumps(o, indent=1))
