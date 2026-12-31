"""Do the 3D commons and the plan of D-513 say the same? (DR-214) python3 plan_rows_check.py INPUTS SOLIDS   AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
I = json.load(open(sys.argv[1]))["layout"]; S = {s["name"]: s for s in json.load(open(sys.argv[2]))}; R = lambda s: [s["x"] - s["w"] / 2, s["x"] + s["w"] / 2, s["z"] - s["d"] / 2, s["z"] + s["d"] / 2]
M = {"dryer": "DC-C1", "root_store": "RS-C1", "thresher": "TH-C1", "mill_lathe": "RR-C1 mill", "bench": "RR-C1 bench"}; bad = []
for k, n in M.items():
    if n not in S: bad.append((k, "not in the model")); continue
    d = max(abs(a - b) for a, b in zip(I[k], R(S[n]))); print(k, round(d, 3), "m apart"); d > .02 and bad.append((k, d))
racks = [R(s) for n, s in S.items() if n.startswith("STORES")]; plan = list(I["up_keep_racks"].values())
for r in plan:
    if min(max(abs(a - b) for a, b in zip(r, q)) for q in racks) > .03: bad.append(("rack in the plan, not in the model", r))
for q in racks:
    if min(max(abs(a - b) for a, b in zip(r, q)) for r in plan) > .03: bad.append(("rack in the model, not in the plan", [round(x, 2) for x in q]))
print("racks", len(plan), len(racks), "volume", round(sum(s["w"] * s["d"] * s["h"] for n, s in S.items() if n.startswith("STORES")), 2)); print("PASS" if not bad else bad)
