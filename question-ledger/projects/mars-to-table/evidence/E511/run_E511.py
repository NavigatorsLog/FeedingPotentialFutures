"""E-511: leak budget of a Mars growth room. Usage: python3 run_E511.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, math
src = open("run_E510.py").read(); exec(src[:src.index("panels(91, .10); out[")])
def with_leak(parts, g): return [parts[0] + [(g / A, 1., 0, 0, 0)], parts[1]] if g else parts
def pair(mm, water, g): return [min(H(with_leak(sp(r, s, "pess", mm), g), r, water[r]) for r in ROOMS) for s in (True, False)]
def limit(mm, water):
    g = 0.; last = None
    while g <= 40:
        v = pair(mm, water, g)
        if not (v[0] >= 11.51 and v[1] >= 6.12): return last, v
        last = [g, v]; g += .5
    return last, None
panels(91, .10); a = limit(50, TODAY); panels(91, .05); b = limit(75, HALF); none = pair(75, HALF, 0.)
k_al, k_st, U50, U75 = 167., 16., .01 / .05, .01 / .075
fin = lambda P, t, U, k=k_al: P * math.sqrt(k * t * U)                      # W/K of a long tube wall of perimeter P, thickness t, losing heat through U
half = lambda L, P, U: L * P * U                                             # a tunnel between two rooms equally warm: its own skin only
est = {"door neck, 2.54 m across, 3 to 5 mm wall, 50 mm of blanket": [fin(math.pi * 2.54, .003, U50) * .5, fin(math.pi * 2.54, .005, U50)],   # low: the corridor is half as cold
       "one or two escape tunnels, half of each 1 m tunnel": [half(.5, 2 * (.76 + 1.22), U50), 2 * half(.5, 2 * (.96 + 1.42), U50)],
       "seams between blankets, 1 to 4% of the loss": [.01 * U75 * A, .04 * U75 * A], "blanket squeezed under soil and bed, 1 to 5% thinner": [.01 * U75 * A, .05 * U75 * A],
       "relief and pressure valves outside, two to four, 100 mm, bare outside": [2 * fin(math.pi * .1, .002, 1., k_st), 4 * fin(math.pi * .1, .003, 3.)],
       "heater pipes, two, steel": [2 * k_st * math.pi * .025 * .0015 / .075 * 1., 2 * fin(math.pi * .05, .002, 3., k_st)]}
S = [round(sum(v[i] for v in est.values()), 1) for i in (0, 1)]; bare = fin(math.pi * 2.54, .005, 3.); lim = b[0][0] if b[0] else None
out = dict(limit_today=a, limit_new=b, estimate={k: [round(x, 2) for x in v] for k, v in est.items()}, sum_W_K=S, bare_neck_W_K=round(bare, 1), at_high=pair(75, HALF, S[1]), at_low=pair(75, HALF, S[0]), budget_kW_at_120K=round(lim * .12, 2), shell_kW_75mm=round(U75 * A * .12, 2),
    verdict="no change" if S[1] <= lim else "budget on the sheets, measured at start-up" if S[0] <= lim else "design must change", controls=dict(no_leak=abs(none[0] - 14.7) <= .1 and abs(none[1] - 9.1) <= .1, decoy_bare_neck=bare > .5 * lim))
out["controls"]["all_pass"] = all(out["controls"].values()); json.dump(out, open(sys.argv[1], "w"), indent=1, default=lambda o: o.item()); print(json.dumps(out, indent=0, default=lambda o: o.item()))
