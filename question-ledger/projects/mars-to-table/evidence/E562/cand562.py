"""E-562: every place where a line of a room could be held, kept for pick562.py. python3 cand562.py ROOM   AI safety gate not yet passed; human review required (DR-25)."""
import pickle, sys, time, numpy as np, place562 as P
g = sys.argv[1]; t0 = time.time(); R = P.Room(g); O = {}
for a in R.L:
    C = R.cands(a, (), .016 if a.len < 1. else P.STEP); R.choose(a, C); us = [0.] + [c[0] for c in C] + [a.len]; sp = a.sp
    if a.len >= 1. and max(y - x for x, y in zip(us, us[1:])) > .35 * sp:   # look closer where places are rare
        D = {c[0]: c for c in R.cands(a, (), .016)}; D.update({c[0]: c for c in C}); C = [D[u] for u in sorted(D)]
    O[a.name] = dict(ends=[e if e is None or isinstance(e, str) else e.name for e in a.ends], span=sp, C=[(float(u), float(k), ss, int(to), float(arm), how) for u, k, ss, to, arm, how in C])
    print(a.name, len(C), round(time.time() - t0), flush=True)
pickle.dump(dict(room=g, lines=O, F=R.F, rails=P.RAILS), open(f"cand_{g}.pkl", "wb")); print("done", round(time.time() - t0))
