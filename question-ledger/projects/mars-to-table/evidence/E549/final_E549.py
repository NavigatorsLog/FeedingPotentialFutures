"""E-549: the layout that is judged: the router's ways made straight, with a tee where three runs meet. python3 final_E549.py OUT.json     AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, numpy as np
FL, PZ = .195, 1.929; BIG, SML = .0254, .01905; DX = {"C1": 4.35, "G1": 4.35, "G2": 13.05, "G3": 13.05, "G4": 21.75}; SG = {"C1": -1, "G1": 1, "G2": -1, "G3": 1, "G4": -1}
P0 = json.load(open("/home/claude/e544w/places_E544.json")); zt = 1.5149; T = []
def pipe(id, p, d, room, space, joins=(), plate=None):
    t = dict(id=id, shape="round", pts=p, d=d, kind="fire", liquid=True, joins=list(joins), joins_old=["WM", "TK-WM"], space=space, room=room)
    if plate is not None: t["plate"] = plate; t["through_plate"] = True
    T.append(t)
# from the tee behind the hand valve of each door through the plate to the lines overhead
pipe("WM-G1-01", [[2.985, 1.695, zt], [3.21, 1.695, zt], [3.21, 1.695, 2.5], [3.21, 2.83, 2.5], [3.21, 2.83, 4.06]], BIG, "G1", "G1", ["WM-G1-02"], 1)
pipe("WM-G3-01", [[11.685, 1.695, zt], [11.91, 1.695, zt], [11.91, 1.695, 2.5], [11.91, 2.83, 2.5], [11.91, 2.83, 4.06]], BIG, "G3", "G3", ["WM-G3-02"], 1)
pipe("WM-G2-01", [[11.685, 1.695, -zt], [11.91, 1.695, -zt], [11.91, 1.695, -2.52], [11.91, 2.83, -2.52], [11.91, 2.83, -4.06]], BIG, "G2", "G2", ["WM-G2-02"], 1)
pipe("WM-G4-01", [[20.385, 1.695, -zt], [20.61, 1.695, -zt], [20.61, 1.695, -2.52], [20.61, 2.83, -2.52], [20.61, 2.83, -4.06]], BIG, "G4", "G4", ["WM-G4-02"], 1)
pipe("WM-C1-01", [[5.725, 1.695, -zt], [5.49, 1.695, -zt], [5.49, 1.695, -2.129], [5.49, 1.65, -2.129], [5.49, 1.65, -2.66], [5.49, 3.78, -2.66], [5.49, 3.78, -4.13], [6.01, 3.78, -4.13], [6.01, 4.48, -4.13]], BIG, "C1", "C1", ["WM-C1-04"], 1)
# a smaller pipe leaves it for what lies under the floor
pipe("WM-G1-02", [[3.21, 1.695, 2.409], [3.21, -.46, 2.409], [3.21, -.46, 3.88], [5.15, -.46, 3.88], [5.15, -.52, 3.88], [5.15, -.52, 4.18]], SML, "G1", "G1", ["WM-G1-01"])
pipe("WM-G3-02", [[11.91, 1.695, 2.40], [11.91, -.52, 2.40], [13.85, -.52, 2.40], [13.85, -.52, 4.18]], SML, "G3", "G3", ["WM-G3-01"])
pipe("WM-G2-02", [[11.91, 1.695, -2.409], [11.85, 1.695, -2.409], [11.85, -.52, -2.409], [11.85, -.52, -4.18], [12.25, -.52, -4.18]], SML, "G2", "G2", ["WM-G2-01"])
pipe("WM-G4-02", [[20.61, 1.695, -2.33], [20.61, -.52, -2.33], [20.95, -.52, -2.33], [20.95, -.52, -4.18]], SML, "G4", "G4", ["WM-G4-01"])
pipe("WM-C1-04", [[5.49, 1.65, -2.33], [5.49, -.21, -2.33], [4.35, -.21, -2.33], [4.35, -.21, -5.42], [4.35, -.163, -5.42]], SML, "C1", "C1", ["WM-C1-01"])
# the two sets of bottles
pipe("WM-G1-03", [[3.6, -.06, .72], [3.628, -.04, .76], [3.628, -.04, .886], [3.628, .495, .886], [3.628, .495, 2.35], [3.58, .495, 2.35], [3.58, -.70, 2.35], [4.65, -.70, 2.35], [4.65, -.70, 3.96], [4.65, -.64, 3.96]], BIG, "G1", "G1", [], 3)
pipe("WM-G4-03", [[23.17, .495, -1.365], [23.17, .495, -1.10], [22.5, .495, -1.10], [22.5, .495, -2.37], [22.5, -.70, -2.37], [21.45, -.70, -2.37], [21.45, -.70, -3.96], [21.45, -.64, -3.96]], BIG, "G4", "G4", [], 2)
exec(open("/home/claude/e549w/changes.py").read()) if len(sys.argv) > 2 else None
HO = []
for t in T:
    if "plate" not in t: continue
    a, b = t["pts"][t["plate"]], t["pts"][t["plate"] + 1]; assert abs(a[0] - b[0]) + abs(a[1] - b[1]) < 1e-9 and abs(a[2]) < PZ < abs(b[2]), t["id"]; HO.append(dict(door=t["room"], id=t["id"], dx=round(a[0] - DX[t["room"]], 4), h=round(a[1] - FL, 4), r=round(t["d"] / 2 + .008, 4)))
gone = []; m = lambda p: [[c / 1000 for c in q] for q in p]
S = {q[0]: q for q in json.load(open("/home/claude/e502_walk/src_before_E549/services.json"))["sp"]}
for k in S:
    if k.startswith("WM"): gone.append([m(S[k][5]), .0127])   # the lines of E-541 are the same water and may be touched
for t in T:
    for u, v in zip(t["pts"], t["pts"][1:]):   # a sleeve where it goes through the floor
        if abs(v[1] - u[1]) > .02 and min(u[1], v[1]) < 0 < max(u[1], v[1]) + .02 and abs(u[2]) > 2: gone.append([[[u[0], -.10, u[2]], [u[0], .045, u[2]]], t["d"] / 2 + .014])
old = [t for t in P0["things"] if t["id"].startswith(("deck", "TR-")) or t["id"].startswith("WM-set")]; old = [t for t in old if not t["id"].startswith("WM-set")]
for t in old: t["as_before"] = True
json.dump(dict(things=T + old, holes=P0["holes"] + HO, new_holes=HO, gone_lines=gone, gone_parts=["WM-SP"], levers=[], crossings=[], needs=[], chains=[], trays=P0["trays"]), open(sys.argv[1], "w"), indent=1)
L = lambda p: sum(math.dist(a, b) for a, b in zip(p, p[1:])); print({t["id"]: round(L(t["pts"]), 2) for t in T}, "total", round(sum(L(t["pts"]) for t in T), 1)); print(HO)
