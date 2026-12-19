"""E-448 run. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E448.json")); v = lambda k: I[k]["v"]; b = v("bands")
def C(share, crew, remaining=999):
    c = v("reserve_kg_pp_full") * share / v("grown_share_full") * crew
    return c * min(1.0, remaining / v("replant_gap_d"))
band = lambda r: "RED" if r < b["red_below"] else ("GREEN" if r >= b["green_at_or_above"] else "AMBER")
tiers = {}
for n, t in v("tiers").items():
    c = C(t["share"], t["crew"])
    tiers[n] = {"C_kg": round(c), "red_below_kg": round(b["red_below"] * c), "green_at_kg": round(c),
                "with_reserve": band(c / c), "without_reserve_no_surplus": band(0 / c)}
f = v("tiers")["Full"]; cf = C(f["share"], f["crew"])
cases = {"full_with_reserve_day0": (cf / cf, "GREEN"), "full_without_reserve": (0 / cf, "RED"),
         "full_without_reserve_surplus_60pct": (0.6 * cf / cf, "AMBER"), "full_half_reserve_eaten": (0.5 * cf / cf, "AMBER"),  # A1: epsilon removed
         "late_40d_left_0.2t": (200 / C(f["share"], f["crew"], 40), "GREEN")}
scen = {k: {"r": round(r, 3), "got": band(r), "expected": e, "ok": band(r) == e} for k, (r, e) in cases.items()}
res = {"tiers": tiers, "scenarios": scen, "scenarios_pass": all(s["ok"] for s in scen.values()), "control_495": round(cf) == 495,
       "overlap": f"existing Moon reserve {v('existing_moon_reserve_t')} t (DR-36) is sized for partial crop loss; the {round(cf)} kg collapse cover is a different case; whether it is inside or on top of the 2.0 t is Christopher's call"}
json.dump(res, open("results_E448.json", "w"), indent=1); print(json.dumps(res, indent=1))
