"""E-185 POST HOC (disclosed): (1) K7 used only the 1 in minimum; select the smallest tube passing the same K7 rule.
(2) Explain C3: report Reynolds numbers of the 1 in half-full drain on Moon and Earth.
Imports the frozen instrument unchanged."""
import runpy, json, math, io, contextlib
with contextlib.redirect_stdout(io.StringIO()):
    ns = runpy.run_path("e185_run.py")
I, R = ns["I"], json.load(open("results_E185.json"))
need = R["K7"]["need_L_s"] / 1000
sel = {}
for pl, g in I["g"].items():
    for s in ns["SIZES"][ns["SIZES"].index(I["min_gravity_tube"]):]:
        if ns["gravity_Q"](ns["tube_id"](s), I["drain_slope"], g) >= need:
            sel[pl] = (s, ns["gravity_Q"](ns["tube_id"](s), I["drain_slope"], g) * 1000); break
def Re_of(D, g):
    A = math.pi*D*D/8; Rh = D/4; f = 0.02
    for _ in range(100):
        V = math.sqrt(8*g*Rh*I["drain_slope"]/f); Re = I["rho"]*V*4*Rh/I["mu"]; f = ns["f_sj"](Re, 4*Rh)
    return Re, V
D1 = ns["tube_id"]("1")
re = {pl: Re_of(D1, g)[0] for pl, g in I["g"].items()}
OPT = R["options"]; common = R["K4"]["pass"] and R["K6"]["pass"] and (sel["Moon"] is not None) and R["K8"]["pass"] and R["K9"]["pass"]
feas = R["feasible"]
rank = sorted(feas, key=lambda n: (OPT[n]["M1_habitat_kg_d"], OPT[n]["M4_hatch_lines"], OPT[n]["valves_extra"])) if common else []
use = I["max_fill"] - I["heel"]; vA = R["reserve_tank_m3"]
aut = {n: {"plan_d": vA*use*I["rho"]/OPT[n]["reserve_draw_kg_d"], "bound_d": vA*use*I["rho"]/OPT[n]["reserve_draw_bound_kg_d"]} for n in OPT}
# level set points as volumes for the chosen tank
lv = {"fill_start_pct": 80, "fill_stop_pct": 85, "high_alarm_pct": 88, "overflow_lip_pct": 92, "low_alarm_pct": 50, "lowlow_pump_stop_pct": 5}
out = {"posthoc": True, "K7_select": sel, "K7_pass_with_select": sel["Moon"] is not None, "C3_Re_1in": re,
       "C3_note": "Flow is hydraulically smooth turbulent (Re 2,757 to 7,984), where friction falls with Re (Blasius), so capacity scales as g^(4/7), not sqrt(g); sqrt(g) holds only for fully rough flow. The C3 expectation was wrong, not the instrument", "C3_blasius_ratio": (1.62/9.81)**(4/7),
       "common_pass": common, "recommend": rank[0] if rank else None, "rank": rank, "autonomy_days_700L": aut, "levels": lv,
       "level_volumes_L": {k: v/100*vA*1000 for k, v in lv.items()}}
json.dump(out, open("posthoc_E185.json", "w"), indent=1, default=float); print(json.dumps(out, indent=1, default=float))
