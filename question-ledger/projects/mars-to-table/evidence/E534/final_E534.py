"""E-534 stage 2: the two frozen rules, once, on set B. AI safety gate not yet passed; human review required (DR-25)."""
exec(open('repair_E534.py').read().split('if __name__ == "__main__":')[0])
F = dict(eva_known=True, learn=False, dim=True, floor=.5, here=True); TH = dict(thumb=25, tfloor=.25, eva_known=False, dim=True, here=True)
if __name__ == "__main__":
    J = [("F* W2", "forecast", "W2", F), ("T* W2", "thumb", "W2", TH), ("old forecast W2", "forecast", "W2", None), ("F* W0", "forecast", "W0", F), ("T* W0", "thumb", "W0", TH), ("F* W1", "forecast", "W1", F), ("T* W1", "thumb", "W1", TH)]
    rows = go("B", J); t = table(rows); L = {c[0]: c[2] for c in S.the_set("B")}
    early = {i: any(x["rn"] and x["re"] < x["pe"] and x["re"] < x["ke"] for x in l) for i, l in L.items()}
    why = {j: dict(failed=sum(not r["ok"] for r in rows if r["job"] == j), of_these_a_crew_left_early=sum((not r["ok"]) and early[r["cal"]] for r in rows if r["job"] == j), CO2=sum(r["brought_kg"] > 100 for r in rows if r["job"] == j)) for j in ("F* W2", "T* W2")}
    f, th = t["F* W2"], t["T* W2"]; gain = f["food_median"] / th["food_median"] - 1
    pick = ("F*" if gain >= v("better_by") else "T*") if f["PASS"] and th["PASS"] else "F*" if f["PASS"] else "T*" if th["PASS"] else None
    json.dump(dict(table=t, why=why, food_gain_of_F=round(gain, 3), chosen=pick, rows=rows), open("results_E534_B.json", "w"), indent=0)
    for k, x in t.items(): print(k, {a: x[a] for a in ("passed", "share", "lower", "PASS", "moon", "mars", "brought_median", "brought_p90", "brought_max", "too_much_CO2", "too_much_lost", "food_median", "food_p10", "small_hours_week", "small_over_nominal", "small_over_conservative", "hours_week", "over_nominal_median", "over_conservative_median", "dimmed_median", "books_worst")})
    print(why, round(gain, 3), "chosen:", pick)
