import json, math, numpy as np, frame as F
mk = lambda id, pts, r=32.1, part="SV-EM", mat="purple": F.Line([id, "pipe", part, mat, r, [[1000 * c for c in p] for p in pts]])
# a) straight between two fixed ends: E * (alpha shell - alpha pipe) * dT
F.WALLS = (); a = mk("a", [[9, 1, 0], [16, 1, 0]]); J = F.links([a]); c = {"cold": dict(shell=-61, other=-61)}; S = F.solve([a], J, "S", None, c); r = F.stress(S, S["raw"]["cold"])["a"][0]; want = 105e9 * (23e-6 - 8.6e-6) * 83 / 1e6
# b) an L between two fixed ends, legs 4 and 2 m, against the closed form (slope and deflection), in three planes; elbow factors off
F.I["elbow"]["v"]["plain"] = 1; got = []
for p in ([[13.05, 1.275, 0], [17.05, 1.275, 0], [17.05, 3.275, 0]], [[13.05, 1.275, 0], [13.05, 1.275, 4], [13.05, 3.275, 4]], [[13.05, 1.275, 0], [13.05, 5.275, 0], [15.05, 5.275, 0]]):
    b = mk("b", p); J = F.links([b]); S2 = F.solve([b], J, "S", None, {"hot": dict(shell=22, other=122)}); q = F.stress(S2, S2["raw"]["hot"], "weight")["b"]; got.append(round(q[0] - q[2], 2))
g = 8.6e-4; da, db = 4 * g, 2 * g; th = (6 * da / 4 - 6 * db / 16) / (4 * (1 / 4 + 1 / 2)); w2 = 105e9 * .0381 / 2 * abs(2 * th / 2 - 6 * da / 4) / 1e6
# c) weight: a straight pipe on two clamps, mid sag and stress against a beam table (fixed ends: w l^2 / 12, w l^4 / 384 EI)
c_ = mk("c", [[13, 1.275, 0], [15.7, 1.275, 0]]); c_.P = np.array([[13, 1.275, 0], [14.35, 1.275, 0], [15.7, 1.275, 0.]]); c_.S = np.array([0, 1.35, 2.7]); c_.clamps = [1.35]; c_.clamps = []; J = F.links([c_]); S3 = F.solve([c_], J, "S", None, {"weight": {}}, tol=-1); o, t = .0381, .00071; A = math.pi * (o - t) * t; Iz = math.pi / 64 * (o ** 4 - (o - 2 * t) ** 4); w = 9.81 * (A * 4510 + math.pi / 4 * (o - 2 * t) ** 2 * 1000); sg = F.stress(S3, S3["raw"]["weight"], "weight")["c"][0]; sag = abs(S3["U"]["weight"][1::6]).max() * 1000
R = dict(straight_MPa=[round(r, 2), round(want, 2)], L_MPa=[got, round(w2, 2)], weight_MPa=[round(sg, 2), round(w * 2.7 ** 2 / 12 * o / 2 / Iz / 1e6, 2)], sag_mm=[round(sag, 2), round(w * 2.7 ** 4 / 384 / (105e9 * Iz) * 1000, 2)]); R["ok"] = bool(abs(r / want - 1) < .02 and all(abs(x / w2 - 1) < .02 for x in got) and abs(R["weight_MPa"][0] / R["weight_MPa"][1] - 1) < .02 and abs(R["sag_mm"][0] / R["sag_mm"][1] - 1) < .05); json.dump(R, open("selftest.json", "w"), indent=1, default=float); print(R)
