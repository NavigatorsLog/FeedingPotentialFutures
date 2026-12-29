"""E-510 after amendment A1: least water, reserve and weight for 91 panels, 50 mm deep. Usage: python3 post_E510.py results_E510.json out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
src = open("run_E510.py").read(); cut = src[:src.index("panels(91, .10); out[")]; exec(cut)
R = json.load(open(sys.argv[1])); panels(91, .05); t = R["layouts"]["a: 91 panels, 50 mm deep"]
def least(r):
    for w in range(0, HALF[r] + 1, 100):
        if H(sp(r), r, w) >= 11.51 and H(sp(r, False), r, w) >= 6.12: return w
L = {r: least(r) for r in ROOMS}; ln = R["mass"]["lines"]; ln["M-22 panels and UV loop"][1] = ln["M-22 panels and UV loop"][0]
net = [round(sum(v[1][i] - v[0][i] for v in ln.values()), 2) for i in (0, 1)]
out = dict(least_L=L, water_L=HALF, reserve_t=round(sum(HALF[r] - L[r] for r in ROOMS) / 1000, 2), reserve_before_t=round(sum(TODAY[r] - v for r, v in zip(ROOMS, (700, 3300, 3200, 3200))) / 1000, 2), lines=ln, net_t=net, base_mars_t=[round(251.2 + net[0], 1), round(327.9 + net[1], 1)],
    ranges={k: [min(v[k] for v in t["table"].values()), max(v[k] for v in t["table"].values())] for k in t["table"]["G1"]}, at_least_water=[min(H(sp(r, s), r, L[r]) for r in ROOMS) for s in (True, False)])
json.dump(out, open(sys.argv[2], "w"), indent=1); print(json.dumps(out))
