"""E-445 check of the autonomy ladder. AI safety gate not yet passed; human review required (DR-25)."""
import json
I = json.load(open("inputs_E445.json")); v = lambda k: I[k]["v"]
ladder = [v("t0_autonomy_d"), v("moon_gap_d"), 56, 112, v("t0_run_d"), v("target_d")]  # A1: 112 d rung inserted
ratios = [round(b / a, 2) for a, b in zip(ladder, ladder[1:])]
res = {"ladder_d": ladder, "step_ratios": ratios,
       "starts_at_or_below_t0": ladder[0] <= v("t0_autonomy_d"), "ends_at_target": ladder[-1] >= v("target_d"),
       "no_step_over_2_2x": all(r <= 2.2 for r in ratios),
       "blackout_fits_rungs_28d_plus": all(d >= v("mars_blackout_d") for d in ladder if d >= 28)}
res["control_pass"] = all(res[k] for k in ("starts_at_or_below_t0", "ends_at_target", "no_step_over_2_2x", "blackout_fits_rungs_28d_plus"))
json.dump(res, open("results_E445.json", "w"), indent=1); print(json.dumps(res))
