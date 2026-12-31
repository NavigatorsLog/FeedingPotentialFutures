"""E-546 part 1: does a kerb of soil bags hold the bed of a room? Usage: python3 run_E546.py inputs_E546.json results_E546.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
I = json.load(open(sys.argv[1])); g, so, ba, li, lo = (I[k] for k in ("geometry", "soil", "bags", "limits", "loads")); v = lambda d, k: d[k]["v"]
R, RHO, ROW, L = v(g, "shell_radius_m"), v(so, "density_kg_m3"), v(g, "row_height_m"), v(g, "straight_length_m"); BW = v(g, "bag_m")[1]; tan = lambda a: math.tan(math.radians(a))
def surface(way, face):
    """height of the soil at a distance x behind the kerb's inner face, and where the room starts to lie on it. The shell's underside stands off by its wrap, which lies on the soil"""
    H, s = way["rows"] * ROW - way["down"], way["slope"]; under = lambda x: R - math.sqrt(max(0, R * R - (face - x) ** 2)) if face - x < R else 9
    x = 0.
    while H + s * x < under(x): x += .0005
    c = x; return H, c, (lambda x: min(H + s * x, under(x)) if x < 2 * face - c else H + s * (2 * face - x))
def push(H, surf, phi, q, c0, c1, coh=0., area=None):
    """largest level push on a smooth upright back, N per m over g (kg per m); q: load in kg/m2 of plan between c0 and c1"""
    best = (0, 0, 0, 0); dx = .002
    for k in range(int(phi * 10) + 5, 899):
        th = k / 10; t = tan(th); x = A = Q = 0.
        while x * t < surf(x) and x < 8: A += (surf(x) - x * t) * dx; Q += q * dx if c0 <= x <= c1 else 0; x += dx
        W = A * RHO; ln = x / math.cos(math.radians(th)); d = math.radians(th - phi)
        P = ((W + Q) * math.sin(d) - coh * ln * math.cos(math.radians(phi))) / math.cos(d)
        if P > best[0]: best = (P, W * math.tan(d), Q * math.tan(d), th)
    return best
def judge(way, face, phi, coh=0.):
    H, c, surf = surface(way, face); width = 2 * (face - c); lie = 2 * (face - c); out = dict(width_m=round(width, 3), top_of_kerb_m=round(way["rows"] * ROW, 3), slope_margin=round(tan(phi) / way["slope"], 2), stages={})
    room = v(lo, "room_furnished_kg") / L / lie; arch = math.pi * (R + (face - R) + .25) * v(lo, "cover_m") * RHO / lie; mu_c = v(ba, "cloth_on_cloth_friction"); mu_s = min(mu_c, v(ba, "cloth_on_soil_part_of_tan") * tan(phi)); hk = way["rows"] * ROW
    lay = way.get("lay", way["rows"])
    for nm, q, rows in (("1 bed only", 0, lay), ("2 room on it", room, lay), ("3 covered", room + arch, 8)):
        P, Ps, Pq, th = push(H, surf, phi, q, c, 2 * face - c, coh); foot = way.get("foot", 1); W = (rows + foot - 1) * ROW * BW * RHO; arm = (rows * BW / 2 + (foot - 1) * BW * 1.5) / (rows + foot - 1) if foot > 1 else BW / 2   # foot: bags side by side in the lowest row; the upper rows stand on the outer one
        # between the rows of the kerb: the push on the part above the joint, taken for soil of that height with the same surface above it
        rowmin = 99
        for r in range(1, way["rows"]):
            Hr = H - r * ROW; Pr = push(Hr, lambda x: surf(x) - r * ROW, phi, q, c, 2 * face - c, coh)[0]; Wr = (rows - r) * ROW * BW * RHO; rowmin = min(rowmin, Wr * mu_c / Pr if Pr > 0 else 99)
        M = Ps * H / 3 + Pq * H / 2
        out["stages"][nm] = dict(load_kg_m2=round(q), push_kg_m=round(P, 1), plane_deg=th, kerb_and_wall_kg_m=round(W), sliding_ground=round(W * mu_s / P, 2) if P > 0 else 99, sliding_between_rows=round(rowmin, 2), overturning=round(W * arm / M, 2) if M > 0 else 99)
    s = out["stages"].values(); out["PASS"] = bool(round(width, 2) >= v(g, "bed_width_needed_m") - .01 and out["slope_margin"] >= v(li, "slope") and all(min(e["sliding_ground"], e["sliding_between_rows"]) >= v(li, "sliding") and e["overturning"] >= v(li, "overturning") for e in s)); return out
WAYS = {"A two rows, 1 in 1.5": dict(rows=2, down=.05, slope=1 / 1.5), "B two rows, 1 in 1.8": dict(rows=2, down=0., slope=1 / 1.8), "C three rows, 1 in 20": dict(rows=3, down=0., slope=.05),
        "D two rows, foot two bags thick, 1 in 1.8": dict(rows=2, down=0., slope=1 / 1.8, foot=2, extra=1), "E three rows laid, two filled, 1 in 1.8": dict(rows=2, lay=3, down=0., slope=1 / 1.8)}   # D and E: amendment 1
F = {"Mars": v(g, "kerb_face_from_axis_m"), "Moon": v(g, "kerb_face_moon_m")}
if __name__ == "__main__":
    o = {"controls": {}}; lev = push(1., lambda x: 1., 35, 0, 0, 0)[0] / (.5 * RHO); ka = (1 - math.sin(math.radians(35))) / (1 + math.sin(math.radians(35))); b = math.radians(20); cb, cp = math.cos(b), math.cos(math.radians(35)); rk = cb * (cb - math.sqrt(cb * cb - cp * cp)) / (cb + math.sqrt(cb * cb - cp * cp)) * cb
    sl = push(1., lambda x: 1 + x * math.tan(b), 35, 0, 0, 0)[0] / (.5 * RHO); o["controls"] = dict(level=[round(lev, 4), round(ka, 4)], level_ok=abs(lev / ka - 1) < .01, sloping_level_part=[round(sl, 4), round(rk, 4)], sloping_ok=sl >= rk * .97)
    dphi = v(so, "design_friction_deg"); o["ways"] = {w: {n: judge(k, f, dphi) for n, f in F.items()} for w, k in WAYS.items()}
    o["decoys"] = {"drift soil at 18 deg, way B on Mars": judge(WAYS["B two rows, 1 in 1.8"], F["Mars"], 18), "one row": judge(dict(rows=1, down=0., slope=1 / 1.8), F["Mars"], dphi)}
    good = [w for w in WAYS if all(e["PASS"] for e in o["ways"][w].values())]; o["pick"] = min(good, key=lambda w: WAYS[w].get("extra", 0)) if good else None
    o["clear_of_shell_m"] = {n: round(min(f - math.sqrt(max(0, (f - .005) ** 2 - (R - y) ** 2)) for y in [i * .01 for i in range(int(3 * ROW * 100) + 1)]), 3) for n, f in F.items()}
    # weaker soils: the cohesion that way needs
    if o["pick"]:
        k = WAYS[o["pick"]]; o["cohesion_needed_kPa"] = {}
        for n, gr in (("Mars", 3.71), ("Moon", 1.62)):
            for phi in (27, 30):
                for ck in range(0, 60):
                    c = ck / 20; r = judge(k, F[n], phi, c * 1000 / gr); Hs = 1.45; b = math.atan(k["slope"]); slope_ok = (tan(phi) / k["slope"] + c * 1000 / gr / (RHO * .3 * math.sin(b) * math.cos(b))) >= v(li, "slope")     # a slip 0.3 m deep, along the slope
                    if slope_ok and all(min(e["sliding_ground"], e["sliding_between_rows"]) >= v(li, "sliding") and e["overturning"] >= v(li, "overturning") for e in r["stages"].values()): break
                o["cohesion_needed_kPa"][f"{n}, {phi} deg"] = c
    json.dump(o, open(sys.argv[2], "w"), indent=1); print(json.dumps(o, indent=1))
