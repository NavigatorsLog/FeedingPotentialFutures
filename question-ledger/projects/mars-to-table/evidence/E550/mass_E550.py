"""E-549, E-550: what the new pipes weigh. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
A, B = json.load(open("/home/claude/e550w/sp_3.json")), json.load(open("/home/claude/e550w/c1_6.json")); N, O = (json.load(open("/home/claude/e549w/" + f)) for f in ("out_new.json", "out_RevGO_A1.json"))
L = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:])); kgm = lambda od, t, rho: math.pi * (od - t) * t * 1e-6 * rho; w = lambda od, t: math.pi / 4 * ((od - 2 * t) / 1000) ** 2 * 1000
pipe = sum(L(t["pts"]) for t in A["things"] if t["shape"] == "round"); dr = sum(L(p) for p in B["drains"].values()); su = sum(L(p) for p in B["supply"].values())
foam = math.pi / 4 * (.0327 ** 2 - .0127 ** 2) * 60   # 60 kg a cubic metre [CL]
fire = {k: 1.4 * (kgm(25.4, 1.65, 4510) * X["length_m"]["big"] + kgm(19.05, 1.24, 4510) * X["length_m"]["small"]) for k, X in (("now", N), ("before", O))}
E541 = 298.3
parts = {"fire pipe beyond the 298 kg of E-541": fire["now"] - E541, "cooler pipes, titanium, with joints": 1.4 * pipe * kgm(12.7, .89, 4510), "their foam": pipe * foam, "their water": pipe * w(12.7, .89), "twenty hand valves, 0.3 kg each [CL]": 6.0, "galley drains, stainless, with joints": 1.4 * dr * kgm(50.8, .89, 8000), "galley supply, stainless, with joints": 1.4 * su * kgm(12.7, .89, 8000)}
s = sum(parts.values()); R = dict(lengths_m=dict(fire_now=N["length_m"], fire_before=O["length_m"], cooler_pipes=round(pipe, 1), drains=round(dr, 1), supply=round(su, 1)), kg={k: round(x, 1) for k, x in parts.items()}, sum_kg=round(s, 1), t=[round(s / 1000, 2), round(1.6 * s / 1000, 2)], note="high end: 1.6 times, for brackets and what is not drawn [CL]")
json.dump(R, open("mass_E550.json", "w"), indent=1); print(json.dumps(R))
