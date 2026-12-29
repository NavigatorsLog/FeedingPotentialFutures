"""E-511 A1: the power-free heater with the leak budget counted. Usage: python3 heater_E511.py ../E510/results_E510.json ../E510/results_post_E510.json results_E511.json out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
a, p, b = (json.load(open(f)) for f in sys.argv[1:4]); h = a["heater"]; kw0 = h["kW_a_room"][1]; kw = kw0 + b["limit_new"][0][0] * .110; f = kw / kw0; g = h["gas_t"][1] * f
k = [(x - .08) / h["gas_t"][0] for x in h["composite_t"][0]]; comp = [round(.08 + x * g, 2) for x in k]; steel = round(.08 + 4 * g, 2); ln = p["lines"]; ln["M-32 heater"][1] = [comp[0], steel]
net = [round(sum(v[1][i] - v[0][i] for v in ln.values()), 2) for i in (0, 1)]
out = dict(kW_a_room=round(kw, 2), gas_t=round(g, 2), composite_t=comp, steel_t=steel, todays_banks_h=round(h["gas_t"][0] / g * 100), lines=ln, net_t=net, base_mars_t=[round(251.2 + net[0], 1), round(327.9 + net[1], 1)], startup_limit_W_K=round(.01 / .075 * 459.2 + b["limit_new"][0][0], 1)); json.dump(out, open(sys.argv[4], "w"), indent=1); print(json.dumps(out))
