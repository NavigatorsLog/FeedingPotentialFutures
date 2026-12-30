"""E-527 P2 and the water that runs back when the pump stops. AI safety gate not yet passed; human review required (DR-25)."""
from routes_E527 import *
SITE = dict(Earth=9.80665, Mars=3.71, Moon=1.62); FILTER, DRIP, ETA = 20., 10., .5          # kPa across a loaded filter and the drips; pump and motor together (E-490)
def head(r, top="riser, inner racks"):
    P = routes(r); get = lambda w: max((p for p in P if p["what"] == w), key=lambda p: p["q"]); fr = 0
    for w in ("suction", "trunk, with filter F-NS-Gn", "main across the room", "main, inner racks", top, "feed along the bay"):
        p = get(w); L = sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])); fr += dp(p["q"], p["bore"] / 1000, L, K=1.0 * (len(p["pts"]) - 1) + 1.0)[0]
    lift = {k: (2.95 + 1.54) * g for k, g in SITE.items()}; Q = Q490[r]
    return fr, {k: (round(v + fr + FILTER + DRIP, 1), round(Q * (v + fr + FILTER + DRIP) / ETA / 1000, 2)) for k, v in lift.items()}
def back(r):
    P = routes(r); vol = lambda p: sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])) * math.pi * (p["bore"] / 1000) ** 2 / 4 * 1000
    feed = sum(vol(p) for p in P if p["kind"] == "feed" and p["what"] != "suction"); dr = sum(vol(p) * min(.5, .5 * fill(p)) for p in P if p["kind"] in ("down", "collector")); return round(feed), round(dr)
if __name__ == "__main__":
    for r in BASE: f, h = head(r); print(r, "friction %.1f kPa" % f, h, "PASS" if max(v[1] for v in h.values()) <= 2.14 else "FAIL", "| litres in feed pipes, in drains", back(r))
    m = {}
    for p in routes("G2"):
        L = sum(math.dist(a, b) for a, b in zip(p["pts"], p["pts"][1:])); o, b = p["od"], p["bore"]; m[p["tube"]] = m.get(p["tube"], 0) + (L * math.pi / 4 * (o * o - b * b) * 1e-6 * 2700 if p["tube"] not in ("gutter",) else L * .15 * .001 * 2700)
    print("metal kg in G2 (aluminium, 2,700 kg/m3):", {k: round(v, 1) for k, v in m.items()}, "sum", round(sum(m.values())))
