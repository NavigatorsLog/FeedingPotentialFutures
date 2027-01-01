"""E-562 A2, A3: hoses at the pumps and where the mains start, slip sleeves at the ends of the drains, as rings round the pipe. AI safety gate not yet passed; human review required (DR-25)."""
import math, numpy as np, lines562 as LN, frame562 as FR
def straight(a, e, want):
    """how far the pipe runs straight from its end"""
    u = np.arange(0, min(a.len, want) + .004, .01); d = a.dirn(.004 if e == 0 else a.len - .004); q = [x for x in u if abs(a.dirn(min(max(x if e == 0 else a.len - x, .003), a.len - .003)) @ d) > .995]; n = 0.
    for x in u:
        if x in q: n = x
        else: break
    return n
def RIM(d): x = np.cross(d, [1, 0, 0] if abs(d[0]) < .9 else [0, 1, 0]); x /= np.linalg.norm(x); y = np.cross(d, x); return np.array([math.cos(q) * x + math.sin(q) * y for q in np.arange(0, 6.28, .2)])
def extras(g):
    o = []
    for a in LN.room(g):
        for e in (0, -1):
            if LN.hose(a, e):
                n = max(.06, straight(a, e, .20))
                while n > .05 and any(b is not a and b.part == a.part and np.linalg.norm(b.P[[0, -1]] - a.at(0. if e == 0 else a.len), axis=1).min() > a.true_r and b.dist(a.at(n if e == 0 else a.len - n)[None] + a.true_r * RIM(a.dirn(min(n, a.len) if e == 0 else a.len - n))).min() < b.true_r + .012 for b in LN.room(g)): n -= .01
                c = a.at(n / 2 if e == 0 else a.len - n / 2); o.append(dict(line=a.name, what="hose", solids=[dict(kind="ring", c=c.round(5).tolist(), d=a.dirn(n / 2 if e == 0 else a.len - n / 2).round(5).tolist(), r0=a.true_r, r1=a.true_r + .004, w=round(float(n), 4), role="hose")]))
            elif a.drain and a.od < 110:
                n = .05; k = .03 if straight(a, e, .1) >= .055 else .025; c = a.at(k if e == 0 else a.len - k); o.append(dict(line=a.name, what="sleeve", solids=[dict(kind="ring", c=c.round(5).tolist(), d=a.dirn(k if e == 0 else a.len - k).round(5).tolist(), r0=a.true_r, r1=a.true_r + .005, w=n, role="sleeve")]))
    return o
if __name__ == "__main__":
    import json, sys
    for g in sys.argv[1:]: o = extras(g); json.dump(o, open(f"extras_{g}.json", "w")); print(g, {w: sum(x["what"] == w for x in o) for w in ("hose", "sleeve")}, [x["solids"][0]["w"] for x in o if x["what"] == "hose"])
