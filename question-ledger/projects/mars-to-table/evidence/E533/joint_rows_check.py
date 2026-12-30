"""Do the 3D model and the joint list of E-533 agree? Every pump, exchanger and coil joint of rows J01, J05, J09, J10 and J12 is counted in both.
usage: joint_rows_check.py RESULTS_E533_A3.json WALK_SRC_DIR OUT.json      control: the source before the fix (src_before_J01) must fail.
AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL], 2026-12-30."""
import json, sys, os
A = {x["id"]: x for x in json.load(open(sys.argv[1]))["A"]}; S = sys.argv[2]
J = json.load(open(f"{S}/joints.json")); V = json.load(open(f"{S}/joints_service.json")) if os.path.exists(f"{S}/joints_service.json") else []
near = lambda q, box: all(a <= k <= b for k, (a, b) in zip(q, box)); out = {}
# where each row's joints must stand in one growth room, mm: box, how many a room
ROW = {"J01": [([(-900, -400), (-1200, -1000), (900, 940)], 2), ([(-800, -430), (-1480, -1300), (1080, 1200)], 2)],
       "J05": [([(-160, 100), (-1180, -540), (2740, 2820)], 4)], "J09+J10": [([(950, 1450), (-1340, -1040), (-80, 200)], 4)],
       "J12": [([(1180, 1620), (-1560, -1040), (640, 960)], 8), ([(-400, 1000), (0, 370), (7100, 7460)], 4)]}
for k, boxes in ROW.items():
    n = 0; v = 0
    for box, want in boxes:
        a = [x for x in J if near(x[2], box)] + [x for x in V if near(x[2], box)]; n += 4 * len(a); v += 4 * sum(1 for x in a if x[4])
    want = sum(A[i]["n"] for i in k.split("+")); out[k] = {"list": want, "model": n, "with_valves": v, "ok": n == v and (n == want or (k == "J12" and n == want - 4))}
out["J12"]["note"] = "the list also counts four joints at the commons coil, whose pipes the model does not draw"
out["lengths"] = {"list": sum(A[i]["n"] for i in ("J03a", "J03b", "J03c")), "model": sum(len(x[5]) for x in J if not (x[0] == "NS-Gn-01" and x[3][1] == .53)), "note": "pipe lengths; twelve of them are also pump joints of J01"}
out["lengths"]["ok"] = out["lengths"]["list"] == out["lengths"]["model"]; out["pass"] = all(x["ok"] for x in out.values())
json.dump(out, open(sys.argv[3], "w"), indent=1); print(json.dumps(out))
