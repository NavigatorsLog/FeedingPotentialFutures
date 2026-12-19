"""E-437 run. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
I = json.load(open("inputs_E437.json"))
w0, w1 = I["water_kg"]["v"]; hw = I["our_hw_kg_m2"]["v"]; f0, f1 = I["small_scale_factor"]["v"]
A = (hw*f0 + w0, hw*f1 + w1)
b = I["bps"]; e = I["eden"]
p1 = (b["m2"], b["kg"]/b["m2"]); p2 = (e["m2"], (e["kg_total"]-e["kg_container"])/e["m2"])
k = math.log(p2[1]/p1[1]) / math.log(p2[0]/p1[0])
per = lambda a: p1[1]*(a/p1[0])**k
B = (per(1.0) + w0, per(1.0) + w1)
cls = lambda m: "tens of kg" if m < 100 else ("100s of kg" if m < 1000 else "ton class")
g = I["ghm"]; ghm = g["hw_kg_m2"] + g["structure_kg_m2"]; ext = per(g["m2"])
ctl = ext/ghm
v = I["veggie"]
out = {"lookA_kg": [round(x) for x in A], "lookB_kg": [round(x) for x in B], "lookB_kg_per_m2_dry": round(per(1.0), 1),
 "anchors_kg_per_m2": {"BPS": round(p1[1], 1), "EDEN_subsystems": round(p2[1], 1)}, "exponent": round(k, 4),
 "R1": {"A": [cls(A[0]), cls(A[1])], "B": [cls(B[0]), cls(B[1])]},
 "R2": "PASS" if max(A[1], B[1]) <= 1000 else "FAIL",
 "R3_overlap": max(A[0], B[0]) <= min(A[1], B[1]),
 "control": {"lookB_at_658m2_kg_per_m2": round(ext, 1), "ghm_kg_per_m2": round(ghm, 1), "ratio": round(ctl, 2), "pass": 0.5 <= ctl <= 2.0},
 "veggie_floor_kg_per_m2_unsealed": round(v["kg"]/v["m2"], 1),
 "share_of_2t_pallet": [round(min(A[0], B[0])/2000, 2), round(max(A[1], B[1])/2000, 2)]}
json.dump(out, open("results_E437.json", "w"), indent=1); print(json.dumps(out, indent=1))
