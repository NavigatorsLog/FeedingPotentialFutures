"""E-562: puts the places already found through the sharper test (floor plate, real end walls, ways out of pumps and filter), and looks for new ones where a line then lacks. python3 filter.py ROOM   AI safety gate not yet passed; human review required (DR-25)."""
import pickle, sys, time, numpy as np, place562 as P, firm562 as FM
g = sys.argv[1]; t0 = time.time(); D = pickle.load(open(f"cand_{g}.pkl", "rb")); R = P.Room(g); D["rails"], D["F"] = P.RAILS, R.F; n0 = n1 = 0; again = []
for a in R.L:
    r = D["lines"][a.name]; C = []
    for c in r["C"]:
        n0 += 1; to = c[3]
        if to >= 0 and R.F[to][0] == 'duct frame': continue   # made anew: the foot goes through the sheet to the frame
        last = [x for x in c[2] if x["role"] != "plate"][-1]
        if to == -1 and abs(last["c"][2]) > FM.HALF - .05:
            if R.dome.query(P.surf(last, .01))[0].min() > .010: continue
        if R.clear(c[2], a, to): C.append(c); n1 += 1
    us = [0.] + [c[0] for c in C] + [a.len]; gap = lambda q: max(y - x for x, y in zip(q, q[1:])); old = gap([0.] + [c[0] for c in r["C"]] + [a.len])
    if (gap(us) > max(.5 * r["span"], old + .05) or a.kind == 'fire' and gap(us) > .5 * r["span"] or a.part.startswith('SV') and gap(us) > .45 * r["span"]) and a.len > .3 * r["span"]: again.append((a, [(x + .004, y - .004) for x, y in zip(us, us[1:]) if y - x > .3 * r["span"]]))
    r["C"] = C
print(g, "places", n0, "->", n1, "again", len(again), round(time.time() - t0), flush=True)
for a, gaps in again:
    C = {c[0]: c for c in D["lines"][a.name]["C"]}; n = len(C); C.update({round(float(u), 4): (float(u), float(k), ss, int(to), float(arm), how) for u, k, ss, to, arm, how in R.cands(a, (), .03 if a.od > 14 and a.part[:2] != 'SV' else .06, gaps)}); D["lines"][a.name]["C"] = [C[u] for u in sorted(C)]; print("  ", a.name, n, "->", len(C), round(time.time() - t0), flush=True)
pickle.dump(D, open(f"cand_{g}.pkl", "wb"))
