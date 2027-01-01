"""E-562 rule 9 (A2): is the floor beam of E-503 enough under the rounded ends of a room? Beam on two posts and two welded pads, small beam elements. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, numpy as np
E, FY = 68.9e9, 241e6; H, B, TF, TW = .12, .05, .003, .0015; A = 2 * B * TF + (H - 2 * TF) * TW; I = (B * H ** 3 - (B - TW) * (H - 2 * TF) ** 3) / 12; Z = I / (H / 2); RC, AX, TOP, PX, L2 = 3.70, 1.275, -.03, 1.075, 13.667 / 2; PA = (.06 ** 2 - .056 ** 2)
IN = dict(coil_kg=[250, 500, "[CL] no maker chosen; the commons' fan coil is 60 to 140 kg for 5 kW (M-56), a room's coil takes 24 to 64 kW (D-321)"], people_kg=[300, "[CL] three people of 100 kg at one place, as they come in"], live_kg=[560, "E-503: crew and a loaded cart at one place"], floor_kg_m2=[16, "E-503: 9.3 to 15.2, rounded up"], g=dict(arrival=4.0, twin=1.0, mars=.38, moon=.165), legs_x=[1.1, "3D model: the coil's legs"], pipes_kg_m=[40, "[CL] pipes and holds under this floor"])
def half(q, y): r = RC * math.sqrt(1 - (q / 1.85) ** 2); return math.sqrt(r * r - (AX - y) ** 2), AX - math.sqrt(r * r - PX ** 2)
def solve(w, xp, P, q, posts=True, n=400):
    x = np.linspace(-w, w, n + 1); h = x[1] - x[0]; K = np.zeros((2 * n + 2, 2 * n + 2)); f = np.zeros(2 * n + 2); k = E * I / h ** 3 * np.array([[12, 6 * h, -12, 6 * h], [6 * h, 4 * h * h, -6 * h, 2 * h * h], [-12, -6 * h, 12, -6 * h], [6 * h, 2 * h * h, -6 * h, 4 * h * h]])
    for i in range(n): d = [2 * i, 2 * i + 1, 2 * i + 2, 2 * i + 3]; K[np.ix_(d, d)] += k; f[d] -= q * np.array([h / 2, h * h / 12, h / 2, -h * h / 12])
    for p, a in P: f[2 * int(abs(x - a).argmin())] -= p
    K0 = K.copy(); K[0, 0] += 1e12; K[2 * n, 2 * n] += 1e12; ids = [int(abs(x - s * PX).argmin()) for s in (-1, 1)] if posts else []
    for i in ids: K[2 * i, 2 * i] += E * PA / max(xp, .05)
    u = np.linalg.solve(K, f); M = [abs(E * I * (u[2 * i] - 2 * u[2 * i + 2] + u[2 * i + 4]) / h ** 2) for i in range(n - 1)]; return max(M), [float(E * PA / max(xp, .05) * u[2 * i]) for i in ids], float(-u[::2].min() * 1000)
out = dict(_about=__doc__, inputs=IN, section=dict(A_mm2=round(A * 1e6), Z_mm3=round(Z * 1e9)), rows=[])
# control: a beam with a load in the middle, no posts
m, _, s = solve(1.5, 1, [(1000., 0.)], 0., posts=False); out["control"] = dict(M_Nm=[round(m, 1), 750.0], sag_mm=[round(s, 3), round(1000 * 1000 * 27 / 48 / E / I, 3)])
for name, q0, share in (("1.0 m past the last frame", .667, 1.0), ("1.9 m past the last frame", 1.567, .7)):
    w, y1 = half(q0, TOP - H); post = TOP - H - y1
    for case, g in IN["g"].items():
        for end in ("far end, coil", "hatch end, people"):
            G = 9.81 * g; fl = IN["floor_kg_m2"][0] * 1.0 * G + IN["pipes_kg_m"][0] / 2 * G; P = []
            if end[0] == "f": P += [(IN["coil_kg"][1] / 2 * share * G, s * 1.1) for s in (-1, 1)]
            if case != "arrival": P.append(((IN["live_kg"][0] if end[0] == "h" else IN["people_kg"][0]) * G, 0.))
            for posts in (True, False):
                M, N, sag = solve(w, post, P, fl, posts); out["rows"].append(dict(beam=name, end=end, case=case, posts=posts, half_width_m=round(w, 2), post_m=round(post, 2), MPa_at_twice_the_load=round(2 * M / Z / 1e6), post_N=[round(abs(n)) for n in N], sag_mm=round(sag, 1), ok=bool(2 * M / Z < FY)))
r = [x for x in out["rows"] if x["posts"]]; out["worst"] = max(r, key=lambda x: x["MPa_at_twice_the_load"]); out["pass"] = all(x["ok"] for x in r); out["decoy_no_posts_caught"] = not all(x["ok"] for x in out["rows"] if not x["posts"]); json.dump(out, open("endbeam_E562.json", "w"), indent=1); print(out["section"], out["control"], out["worst"], out["pass"], "decoy", out["decoy_no_posts_caught"], max(x["MPa_at_twice_the_load"] for x in out["rows"] if not x["posts"]))
