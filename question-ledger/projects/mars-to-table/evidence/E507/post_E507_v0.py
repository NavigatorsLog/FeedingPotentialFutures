"""E-507, figures for the sheets: the picked floor (4 m2 of openings each way, half of them blocked, dull finish) in every state D-802 lists. Usage: python3 post_E507.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
import model_E507 as M
from model_E507 import *
ROOMS = ("G1", "G2", "G3", "G4"); BARE, PAINT = (.10, .10, .20), (.85, .85, .85); K = dict(loop=2.); out = {}
def slip(parts, x):                                                       # a tenth of the covered shell loses its soil
    up, dn = parts; cov = sum(p[0] for p in up + dn if p[4]); q = []
    for side in (up, dn): q.append([(p[0] * (1 - x / cov), *p[1:]) if p[4] else p for p in side] + [(sum(p[0] for p in side if p[4]) * x / cov, side[0][1], 0, 0, 0)])
    return q
class Cold(M.Soil):                                                       # soil starts at the outside cold; the room is held at 20 degC for 14 days first
    def __init__(s, U, k, rc, L, sink, dt, n=40):
        a = Soil(U, k, rc, L, sink, 3600., n); a.T = np.full(n, float(sink))
        for _ in range(24 * 14): a.pre(); a.step(20.)
        Soil.__init__(s, U, k, rc, L, sink, dt, n); s.T = a.T
def day14(w, r, eps, **kw):
    keep = M.Soil; M.Soil = Cold
    try: return float(hold(w, *split(w, True, "pess", r), r, eps, **kw)["h5"])
    finally: M.Soil = keep
for nm, eps, kw in (("picked floor", PAINT, K), ("as drawn before", BARE, {})):
    o = out[nm] = {}
    for w in ("moon", "mars"):
        o[w] = {r: dict(settled=float(hold(w, *split(w, True, "pess", r), r, eps, **kw)["h5"]), freeze=float(hold(w, *split(w, True, "pess", r), r, eps, **kw)["h0"]), day14=day14(w, r, eps, **kw), tenth_gone=float(hold(w, *slip(split(w, True, "pess", r), .1), r, eps, **kw)["h5"]), before_soil=float(hold(w, *split(w, False, "pess", r), r, eps, **kw)["h5"]), middle=float(hold(w, *split(w, True, "mid", r), r, eps, **kw)["h5"])) for r in ROOMS}; print(nm, w, o[w])
json.dump(out, open(sys.argv[1], "w"), indent=1)
