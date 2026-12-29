"""Exploratory, after E-491 and E-492 were seen: Mars with the aerogel outside the soil bags. Not a frozen test."""
import json, sys, io, contextlib
s = open("run_E492.py", encoding="utf-8").read(); G = {"__file__": __import__("os").path.abspath("run_E492.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("gS = ")], G)
J = G["J"]; Ma = J["mars"]; G["SK"] = -100; G["dT"] = 120; sim, W, wl = G["simP"], G["W"], G["wl"]; U = lambda mm: Ma["k_ins"] / (mm / 1000); out = {}
for c in ("mid", "pess"):
    k, rc, L, b = Ma["soil_k"][c], Ma["soil_rc"][c], J["soil_m"][c], J["bare"][c]
    out[c] = {f"{mm}mm": dict(outside_h=round(sim(W[wl], [(b, U(50), 0, 0, 0, None), ((1 - b) * .75, None, k, rc, L, U(mm)), ((1 - b) * .25, None, k, rc, L, None)]), 1), inside_h=round(sim(W[wl], [(b, U(50), 0, 0, 0, None), (1 - b, U(mm), k, rc, L, None)]), 1)) for mm in (10, 20, 30, 50)}
json.dump(out, open("explore_mars.json", "w"), indent=1); print(json.dumps(out))
