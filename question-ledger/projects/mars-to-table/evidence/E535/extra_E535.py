"""E-535 extras, exploratory, after the result. AI safety gate not yet passed; human review required (DR-25)."""
import sys, json; sys.argv = ["x", "none"]
exec(open("run_E535.py").read().split('\nif __name__ == "__main__":')[0].replace('HERE = os.path.dirname(os.path.abspath(__file__))', 'HERE = "/home/claude/e535w"')); R = json.load(open("/home/claude/e535w/results_E535.json")); O = {}
D = fresh("D"); L = {c[0]: c[2] for c in D}; early = {i: any(x["rn"] and x["re"] < x["ke"] for x in l) for i, l in L.items()}; f = {r["cal"]: r for r in R["rows_D"] if r["job"] == "F*"}; s = {r["cal"]: r for r in R["rows_D"] if r["job"] == "S, carried"}
bad = [k for k in f if not f[k]["ok"]]; O["Moon F* fails"] = dict(n=len(bad), a_crew_left_early=sum(early[k] for k in bad), calendars_with_an_early_leaver=sum(early.values()), pass_without_early_leavers=f"{sum(f[k]['ok'] for k in f if not early[k])} of {sum(not early[k] for k in f)}")
per = sorted(s[k]["brought"] / s[k]["crews"] for k in s); need = {q: per[int(q / 100 * len(per))] for q in (50, 80, 90, 95)}; fk = {k: max(0, s[k]["food"] - f[k]["food"]) * s[k]["pd"] * 1.8 / s[k]["crews"] for k in s}
O["Moon, a crew"] = dict(CO2_needed_kg={k: round(x) for k, x in need.items()}, earth_food_saved_median_kg=round(Q.median(fk.values())), food_over_what_must_be_packed={k: round(Q.median(fk.values()) / (x * 1.7), 2) if x else None for k, x in need.items()})
C = fresh("C"); fc = {r["cal"]: r for r in R["rows_C"] if r["job"] == "F*"}; sc = {r["cal"]: r for r in R["rows_C"] if r["job"] == "S, 6 units"}
O["Mars, a crew: Earth food saved kg, median"] = round(Q.median(max(0, sc[k]["food"] - fc[k]["food"]) * sc[k]["pd"] * 1.8 / sc[k]["crews"] for k in sc)); O["Mars: a year of failures"] = dict(short=[round(sc[k]["brought"]) for k in sc if sc[k]["brought"] > 100])
def hrs(a):
    (i, site, l, W) = a; c, st = rough("C", i, max(max(x["pe"], x["re"]) for x in l)); o = []
    for name, rule, n in (("F*", "F", 0), ("S, 6 units", "S", 6)):
        q = dict(FS if rule == "F" else SS)
        if n: q.update(intake=n * UNIT * c, istops=st)
        h = hours(S.run("forecast" if rule == "F" else "thumb", l, W, q)); o.append((name, {k: sum(x[1] * m > x[2] for x in h) / len(h) for k, m in (("by hand (E-407)", 1.), ("test path (E-421)", 48.64 / 84.8), ("best case (E-421)", 36.41 / 84.8))}, {b: [round(x[1], 1) for x in h if lo <= x[0] <= hi] for b, lo, hi in (("2 to 5", 2, 5), ("6 to 9", 6, 9), ("10 to 15", 10, 15))}))
    return o
with Pool(2) as p: H = [y for o in p.imap(hrs, C[:100], chunksize=4) for y in o]
for nm in ("F*", "S, 6 units"):
    O[f"hours on Mars, {nm}: weeks over nominal, median calendar"] = {k: round(Q.median(h[1][k] for h in H if h[0] == nm), 3) for k in H[0][1]}; O[f"hours a week on Mars by hand, {nm}"] = {b: round(Q.median([x for h in H if h[0] == nm for x in h[2][b]]), 1) for b in H[0][2]}
json.dump(O, open("/home/claude/e535w/extra_E535.json", "w"), indent=1); print(json.dumps(O, indent=1))
