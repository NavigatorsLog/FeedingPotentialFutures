"""E-544, E-545: builds places_E544.json: ducts by hand, pipes and cables by the router. python3 layout_E544.py OUT.json [ducts]   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, time, pickle, os
import numpy as np
from lib544 import load, door, pts, FL, VES
from route_E544 import Grid
import check_E544 as CK
I = CK.I; DX, SG, PZ = CK.DX, CK.SG, 1.929; T = []; LV = []; CR = []; HO = []; NEED = []; CH = []; GONE = []; NOTE = {}
def add(id, **k): t = dict(id=id, **k); T.append(t); return t
def rnd(p): return [[round(float(c), 4) for c in q] for q in p]
def round_(id, p, d, **k): return add(id, shape="round", pts=rnd(p), d=d, **k)
def box(id, c, s, **k): return add(id, shape="box", c=[round(float(q), 4) for q in c], s=s, **k)
W = lambda r, dx, h, z: (DX[r] + dx, FL + h, SG[r] * z)
def loc(r, x, y, z): X, Z = VES[r]; s = 1 if Z > 0 else -1; return (X + s * x, y, Z + s * z)
ZS, ZR, HM, DM, DB = -.165, .165, 2.524, .287, .25; BK = [0, 8.7, 17.4]; HINGE, LATCH = .90, -.74; AR = 1.47
# ---- the two mains, in three pieces, each with its valve and damper just inside the wall
FLOW = [1164, 810, 810]; END = {"S": DX["G4"] + HINGE + .30, "R": DX["G4"] + LATCH + .35}
for side, z, tag, xv, dm in (("S", ZS, "A-SP-01", ["XV-SP-11", "XV-SP-12", "XV-SP-13"], ["DMP-SP-01", "DMP-SP-02", "DMP-SP-03"]), ("R", ZR, "A-SP-02", ["XV-SP-14", "XV-SP-15", "XV-SP-16"], ["DMP-SP-04", "DMP-SP-05", "DMP-SP-06"])):
    for i, b in enumerate(BK):
        y = FL + HM; x0 = b + .034; prev = f"{tag}/{i}"; me = f"{tag}/{i+1}"
        round_(xv[i], [(x0, y, z), (x0 + .13, y, z)], DB, foam=.03, kind="valve", m3_h=FLOW[i], at=[x0 + .065, y, z], joins=[prev, dm[i], xv[i] + "d", dm[i] + "d"], through_plate=True)
        bz = math.copysign(.385, z); box(xv[i] + "d", (x0 + .065, FL + 2.425, bz), [.12, .21, .12], joins=[xv[i], dm[i] + "d", dm[i]], through_plate=True)
        round_(dm[i], [(x0 + .135, y, z), (x0 + .285, y, z)], DB, foam=.03, kind="damper", m3_h=FLOW[i], at=[x0 + .21, y, z], joins=[xv[i], me, dm[i] + "d"]); box(dm[i] + "d", (x0 + .21, FL + 2.425, bz), [.12, .21, .12], joins=[dm[i], xv[i] + "d"])
        x1 = BK[i + 1] + .025 if i < 2 else END[side]; d = DM if i == 0 else DB
        round_(me, [(x0 + .29, y, z), (x1, y, z)], d, kind="duct", m3_h=FLOW[i], joins=[dm[i]] + ([xv[i + 1]] if i < 2 else []), through_plate=True, **{"from": {"thing": dm[i]}, "to": ({"thing": xv[i + 1]} if i < 2 else {"open": "last branch"})})
        CR.append(dict(duct=me, wall=f"HT-SP-0{i+1}", at=[b, y, z], valve=xv[i], second=dm[i]))
        rz = math.copysign(.62, z); LV.append(dict(id=xv[i], p=[x0 + .065, FL + 1.75, rz], stand=[x0 + .42, math.copysign(.35, z)], floor=FL, rod=True)); round_(xv[i] + "r", [(x0 + .065, FL + 2.36, math.copysign(.45, z)), (x0 + .065, FL + 2.22, rz), (x0 + .065, FL + 1.72, rz)], .012, joins=[xv[i] + "d"], through_plate=True)
# ---- branches to each door: supply on the hinge side, return on the latch side
def arc(r, dx, z0, h_end, s):   # along the ceiling, from |z| = z0 down to height h_end, then out to the plate
    o = []; z = z0
    while True:
        h = 1.08 + math.sqrt(AR ** 2 - z * z)
        if h < h_end + (.20 if h_end < 1.8 else .06): break
        o.append(W(r, dx, h, z)); z += .06
    z1 = math.sqrt(AR ** 2 - (h_end - 1.08) ** 2); o += [W(r, dx, h_end + .075, z1 + .00), W(r, dx, h_end + .012, z1 + .11), W(r, dx, h_end, z1 + .24)] if h_end < 1.8 else [W(r, dx, h_end + .06, math.sqrt(AR ** 2 - (h_end + .06 - 1.08) ** 2)), W(r, dx, h_end + .010, z1 + .055), W(r, dx, h_end, z1 + .19)]; return o
BR = {}
for r in ("C1", "G1", "G2", "G3", "G4"):
    s = SG[r]; seg = 1 if DX[r] < 8 else 2 if DX[r] < 17 else 3; flow = 670 if r == "C1" else 450; n = "C1" if r == "C1" else r
    for what, main, zm, dx, h in (("supply", "A-SP-01", ZS, HINGE, 1.58), ("return", "A-SP-02", ZR, LATCH, 1.907)):
        id = {"C1": {"supply": "A-C1-09", "return": "A-C1-10"}}.get(r, {"supply": f"A-{r}-04", "return": f"A-{r}-03"})[what]; xv = {"supply": f"XV-{n}-31" if r == "C1" else f"XV-{n}-32", "return": f"XV-{n}-32" if r == "C1" else f"XV-{n}-31"}[what]; dm = {"supply": "DMP-C1-03" if r == "C1" else f"DMP-{n}-02", "return": "DMP-C1-05" if r == "C1" else f"DMP-{n}-01"}[what]
        near = zm * s > 0; m = f"{main}/{seg}"; z_v = 1.962 if what == "supply" else 2.078; jo = [m, xv]
        if near: p = [W(r, dx, HM - .012, .20), W(r, dx, HM - .035, .36)] + arc(r, dx, .48, h, s)
        else:
            dm_ = DM if seg == 1 else DB; top = HM - dm_ / 2 - .012; oth = f"{'A-SP-02' if main == 'A-SP-01' else 'A-SP-01'}/{seg}"
            top = HM - DM / 2 - .012; yb = top - .0625
            add(id + "x", shape="flat", w=.42, h=.125, pts=rnd([W(r, dx, yb, -.165 - .10), W(r, dx, yb, .50)]), m3_h=flow, joins=[id, id + "s", id + "t"]); box(id + "s", (DX[r] + dx, FL + top + (HM - top - dm_ / 2 + .03) / 2, -.165 * s), [.38, HM - top - dm_ / 2 + .03, .20], joins=[id + "x", m])
            add(id + "t", shape="flat", w=.37, h=.19, pts=rnd([W(r, dx, yb + .012, .50), W(r, dx, yb + .035, .72)]), m3_h=flow, joins=[id + "x", id]); p = arc(r, dx, .72, h, s); jo = [id + "t", id + "x", xv]
        p.append(W(r, dx, h, z_v)); round_(id, p, DB, kind="duct", m3_h=flow, joins=jo, through_plate=True, **{"from": {"thing": m if near else id + "t"}, "to": {"thing": xv}})
        c = W(r, dx, h, z_v + .065); round_(xv, [W(r, dx, h, z_v), W(r, dx, h, z_v + .13)], DB, foam=.03, kind="valve", m3_h=flow, at=list(c), joins=[id, dm, xv + "d", dm + "d"], through_plate=True, space=r)
        c2 = W(r, dx, h, z_v + .21); round_(dm, [W(r, dx, h, z_v + .135), W(r, dx, h, z_v + .285)], DB, foam=.03, kind="damper", m3_h=flow, at=list(c2), joins=[xv, dm + "d", id + "r", xv + "d"], space=r)
        if what == "supply": bx = lambda z: W(r, .683, 1.58, z)
        else: bx = lambda z: W(r, -.957, 1.907, z)
        box(xv + "d", bx(z_v + .065), [.12, .21, .12], joins=[xv, dm + "d", xv + "r"], through_plate=True, space=r); box(dm + "d", bx(z_v + .21), [.12, .21, .12], joins=[dm, xv + "d"], space=r)
        if what == "supply": LV.append(dict(id=xv, p=list(W(r, .683, 1.50, z_v + .065)), stand=[DX[r] + .35, s * 2.45], floor=0))
        else: q = W(r, -.957, 0, z_v + .065); round_(xv + "r", [(q[0], FL + 1.80, q[2]), (q[0], 1.76, q[2])], .012, joins=[xv + "d"], space=r); LV.append(dict(id=xv, p=[q[0], 1.78, q[2]], stand=[DX[r] - .55, s * 2.5], floor=0, rod=True))
        CR.append(dict(duct=id, wall="HT-" + r + "-01", at=list(W(r, dx, h, PZ + .015)), valve=xv, second=dm)); HO.append(dict(door=r, id=id, dx=dx, h=h, r=.13))
        # inside the room
        zz = z_v + .285
        if what == "supply": q = [W(r, dx, h, zz), W(r, dx, h, zz + .09), W(r, dx, h + .10, zz + .20), W(r, dx, h + .55, zz + .21)]; round_(id + "r", q, DB, kind="duct", m3_h=flow, joins=[dm], space=r, **{"from": {"thing": dm}, "to": {"open": "grille into the room, blowing up and in"}})
        elif r != "C1":
            X = DX[r]; q = [W(r, dx, h, zz), W(r, dx, h, zz + .10), W(r, -.62, h + .20, zz + .42), W(r, -.34, 2.75, 3.55), W(r, -.27, 2.93, 3.85), W(r, -.27, 2.95, 4.15)]; round_(id + "r", q, DB, kind="duct", m3_h=flow, joins=[dm], joins_old=["A-Gn"], space=r, **{"from": {"thing": dm}, "to": {"part": r + ":A-Gn"}})
        else: q = [W(r, dx, h, zz), W(r, dx, h, zz + .10), W(r, -.62, h + .20, zz + .42), W(r, -.40, 3.2, 3.6), W(r, -.35, 3.75, 3.95), W(r, -.35, 3.9, 4.35)]; round_(id + "r", q, DB, kind="duct", m3_h=flow, joins=[dm], space=r, **{"from": {"thing": dm}, "to": {"open": "grille under the ceiling"}})
        BR[(r, what)] = (id, xv, dm, near)
        way = []
        for i in range(1, seg + 1): way += [{"A-SP-01": ["XV-SP-11", "XV-SP-12", "XV-SP-13"], "A-SP-02": ["XV-SP-14", "XV-SP-15", "XV-SP-16"]}[main][i - 1], {"A-SP-01": ["DMP-SP-01", "DMP-SP-02", "DMP-SP-03"], "A-SP-02": ["DMP-SP-04", "DMP-SP-05", "DMP-SP-06"]}[main][i - 1], f"{main}/{i}"]
        way += ([] if near else [id + "s", id + "x", id + "t"]) + [id, xv, dm, id + "r"]; NEED.append(f"{r} {what}"); CH.append(dict(need=f"{r} {what}", way=way))
for a, b in (("C1", "G1"), ("G2", "G3")):   # both rooms of a pair leave the main at the same place: one welded piece
    for w in ("supply", "return"): q = {t["id"]: t for t in T}; ia, ib = BR[(a, w)][0], BR[(b, w)][0]; fam = [k for k in q if k in (ia, ia + "x", ia + "s", ib, ib + "x", ib + "s")]; [q[k]["joins"].extend(j for j in fam if j != k) for k in fam]
# ---- commons exhaust A-C1-01 / A-SP-03: from the thermal step to the habitat
s = -1; dE = .10; fe = 70
box("FCU-C1", loc("C1", 1.10, 3.72, -2.3), [1.30, .70, 2.20], space="C1"); box("TK-WW-C1", loc("C1", 1.60, -1.17, 1.0), [.60, .95, .60], space="C1", joins_old=[])
HX_, HH_ = 1.03, 1.16
round_("A-SP-03", [W("C1", HX_, HH_, 1.962), W("C1", HX_, HH_, 1.62), W("C1", 1.13, HH_ + .10, 1.47), W("C1", 1.20, 1.45, 1.39), W("C1", 1.20, 1.90, 1.24), W("C1", 1.20, 2.15, 1.10), W("C1", 1.20, 2.27, .92), W("C1", 1.20, 2.315, .75), W("C1", 1.20, 2.315, -.55), W("C1", 1.17, 2.24, -.66), (5.42, FL + 2.134, .66), (3.25, FL + 2.134, .66), (3.0, FL + 2.31, .76), (.322, FL + 2.31, .76)], dE, kind="duct", m3_h=fe, joins=["XV-C1-33", "DMP-SP-07"], through_plate=True, **{"from": {"thing": "XV-C1-33"}, "to": {"thing": "DMP-SP-07"}})
round_("XV-SP-17", [(.034, FL + 2.31, .76), (.164, FL + 2.31, .76)], dE, foam=.03, kind="valve", m3_h=fe, at=[.099, FL + 2.31, .76], joins=["DMP-SP-07", "XV-SP-17d"], through_plate=True); round_("DMP-SP-07", [(.17, FL + 2.31, .76), (.32, FL + 2.31, .76)], dE, foam=.03, kind="damper", m3_h=fe, at=[.245, FL + 2.31, .76], joins=["XV-SP-17", "A-SP-03", "XV-SP-17d"])
box("XV-SP-17d", (.099, FL + 2.165, .76), [.10, .12, .10], joins=["XV-SP-17"], through_plate=True); LV.append(dict(id="XV-SP-17", p=[.099, FL + 1.75, .82], stand=[.48, .42], floor=FL, rod=True)); round_("XV-SP-17r", [(.099, FL + 2.12, .82), (.099, FL + 1.72, .82)], .012, joins=["XV-SP-17d"], through_plate=True)
round_("XV-C1-33", [W("C1", HX_, HH_, 1.962), W("C1", HX_, HH_, 2.09)], dE, foam=.03, kind="valve", m3_h=fe, at=list(W("C1", HX_, HH_, 2.03)), joins=["A-SP-03", "DMP-C1-01", "XV-C1-33d"], through_plate=True, space="C1"); round_("DMP-C1-01", [W("C1", HX_, HH_, 2.10), W("C1", HX_, HH_, 2.25)], dE, foam=.03, kind="damper", m3_h=fe, at=list(W("C1", HX_, HH_, 2.17)), joins=["XV-C1-33", "A-C1-01", "XV-C1-33d"], space="C1"); box("XV-C1-33d", W("C1", HX_, HH_ - .14, 2.03), [.10, .11, .10], joins=["XV-C1-33"], through_plate=True, space="C1")
LV.append(dict(id="XV-C1-33", p=list(W("C1", HX_, HH_ - .16, 2.03)), stand=[DX["C1"] + .55, -2.35], floor=0)); HO.append(dict(door="C1", id="A-C1-01", dx=HX_, h=HH_, r=.055)); CR += [dict(duct="A-SP-03", wall="HT-C1-01", at=list(W("C1", HX_, HH_, PZ + .015)), valve="XV-C1-33", second="DMP-C1-01"), dict(duct="A-SP-03", wall="HT-SP-01", at=[0, FL + 2.31, .76], valve="XV-SP-17", second="DMP-SP-07")]
# ---- corridor deck with slots beside the doors, lamps, trays, headers, fire water
D0, D1 = 0, 26.35; box("deck", ((D0 + D1) / 2, FL - .025, 0), [D1 - D0, .05, 1.70], space="SP", as_before=True); cut = {1: [], -1: []}
for r in DX: cut[SG[r]] += [(DX[r] - 1.34, DX[r] - .68), (DX[r] + .68, DX[r] + 1.34)]
for s in (1, -1):
    x = D0
    for i, (a, b) in enumerate(sorted(cut[s]) + [(D1, D1)]):
        if a - x > .02: box(f"deck{s}{i}", ((x + a) / 2, FL - .025, s * 1.025), [a - x, .05, .35], joins=["deck"], as_before=True); 
        x = b
DECK = [t["id"] for t in T if t["id"].startswith("deck")]
for i, x in enumerate([.9, 2.2, 4.43, 6.2, 7.7, 9.5, 10.6, 11.6, 13.13, 14.72, 15.75, 16.72, 18.25, 19.2, 20.2, 21.83, 23.6, 24.6, 25.6]): box(f"lamp{i}", (x, FL + 2.363, 0), [.90, .03, .12], joins=["A-SP-01/1", "A-SP-02/1", "A-SP-01/2", "A-SP-02/2", "A-SP-01/3", "A-SP-02/3"])
F = I["cables"]["feeders"][0]; TA = [f[0] for f in F if f[5] in "NA"]; TB = [f[0] for f in F if f[5] == "B" and f[0] != "E-G4-03"]
for id, z, l, x in (("TR-A", .465, TA, [2.2, 21.9]), ("TR-B", -.465, TB, [2.2, 23.9]), ("TR-C", .465, ["E-G4-03"], [22.1, 23.9])): t = box(id, ((x[0] + x[1]) / 2, FL - .105, z), [x[1] - x[0], .08, .45], through_plate=True); t.update(w=.45, x=x, lines=l)
TRAYS = [dict(id=t["id"], w=t["w"], x=t["x"], lines=t["lines"]) for t in T if t["id"].startswith("TR-")]
fo = {12.7: .010, 25.4: .013, 38.1: .013, 101.6: .014}
HD = {"CW-SP-01": (.40, -.40, 101.6, 1, 0, 22.9, 13.1), "CW-SP-02": (-.40, -.40, 101.6, 1, 0, 22.9, 13.1), "CW-EM-01": (.56, -.385, 38.1, 1, 5.0, 26.1, None), "CW-EM-02": (-.56, -.385, 38.1, 1, 5.0, 26.1, None), "W-SP-01": (-.205, -.085, 12.7, 0, 0, 22.9, None), "NS-C1-01": (-.165, -.085, 12.7, 0, 3.6, 22.9, None), "CO2-SP-01": (.205, -.085, 12.7, 0, 0, 22.9, None), "WW-SP-01": (-.83, -.20, 25.4, 0, 0, 3.75, None)}
for k, (z, h, od, f, x0, x1, kg) in HD.items():
    t = round_(k, [(x0, FL + h, z), (x1, FL + h, z)], od / 1000, foam=fo[od] if f else 0, kind="pipe", header=True, liquid=not k.startswith("CO2"), joins=[], through_plate=True, **{"from": {"wall": 0} if x0 == 0 else {"open": "first branch"}, "to": {"wall": 26.1} if x1 > 26 else {"open": "last branch"}})
    if kg: t["kg_s"] = kg
exec(open("fire_E544.py").read())
if __name__ == "__main__":
    P = dict(things=T, levers=LV, crossings=CR, holes=HO, needs=NEED, chains=CH, trays=TRAYS, gone_parts=["A-SP", "WM-SP", "SHL-SP"], gone_lines=GONE)
    if "ducts" not in sys.argv: exec(open("pipes_E544.py").read()); P.update(things=T, holes=HO, gone_lines=GONE, chains=CH, needs=NEED)
    json.dump(P, open(sys.argv[1], "w")); print(len(T), "things")
