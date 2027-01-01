"""E-562: closer places for the lines named. python3 more.py ROOM STEP LINE ...   AI safety gate not yet passed; human review required (DR-25)."""
import pickle, sys, place562 as P
g, st = sys.argv[1], float(sys.argv[2]); D = pickle.load(open(f"cand_{g}.pkl", "rb")); R = P.Room(g); D["rails"], D["F"] = P.RAILS, R.F
for a in R.L:
    if a.name in sys.argv[3:] or a.name.split(" ")[0] in sys.argv[3:]:
        C = {c[0]: c for c in D["lines"][a.name]["C"]}; n = len(C); C.update({round(float(u), 4): (float(u), float(k), ss, int(to), float(arm), how) for u, k, ss, to, arm, how in R.cands(a, (), st)}); D["lines"][a.name]["C"] = [C[u] for u in sorted(C)]; print(g, a.name, n, "->", len(C), flush=True)
pickle.dump(D, open(f"cand_{g}.pkl", "wb"))
