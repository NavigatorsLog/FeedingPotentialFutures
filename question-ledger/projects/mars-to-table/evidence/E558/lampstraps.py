"""E-558: two thin straps for every lamp of the corridor, up between the ducts to the hull. AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np, fineq as Q, judge558 as JD
Y = json.load(open("layout_D32.json"))["solids"] + json.load(open("small1.json")); L = json.load(open("/home/claude/e502_walk/src/services.json"))["lamps"]; S = [(JD.surf(s, .008), s) for s in Y]; lo = np.array([p.min(0) for p, _ in S]); hi = np.array([p.max(0) for p, _ in S]); o = []
for x in L:
    for sg in (-1, 1):
        best = None
        for d in np.arange(.06, .44, .01):
            X = x + sg * d; s = dict(kind="box", role="strap", name="LS", c=[X, (2.5735 + 2.894) / 2, 0], h=[.0015, (2.894 - 2.5735) / 2, .008], ax=np.eye(3).tolist()); P, n = Q.near(np.array([X - .03, 2.58, -.05]), np.array([X + .03, 2.885, .05])); e = JD.sd(s, P).min() if len(P) else 9.
            for i in np.where((lo < [X + .02, 2.9, .03]).all(1) & (hi > [X - .02, 2.57, -.03]).all(1))[0]: e = min(e, JD.sd(s, S[i][0]).min())
            q = (min(float(e), .010) - .01 * abs(d - .28), round(float(e), 4), round(float(X), 3)); best = max(best, q) if best else q
        o.append(best[2]); print(x, sg, best[1:]) if best[1] < .006 else None
json.dump(o, open("lampstraps.json", "w")); print(len(o), o)
