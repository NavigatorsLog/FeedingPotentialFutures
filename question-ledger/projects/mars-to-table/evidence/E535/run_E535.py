"""E-535: CO2 from the Mars air, and whether to carry more to the Moon. python3 run_E535.py size|final. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, random, statistics as Q
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE); I = json.load(open(HERE + "/inputs_E535.json")); w = lambda k: I[k]["v"]
src = open('/home/claude/e534w/repair_E534.py').read().split('if __name__ == "__main__":')[0].replace('import sim_E534_A1 as S', 'import sim_E535 as S'); exec(src)
FS = dict(eva_known=True, learn=False, dim=True, floor=.5, here=True); SS = dict(thumb=1e9, tfloor=.25, dim=True, here=True); UNIT = w("unit")["kg_CO2_h"] * 24
def fresh(name):
    s = w("sets")[name]; out = []
    for i in range(s["n"]):
        rng = random.Random(s["seed"] * 100000 + i); L = S.draw(rng, s["site"]); out.append((i, s["site"], L, S.world(rng, "W2", max(max(x["pe"], x["re"]) for x in L))))
    return out
def rough(seed, i, days):
    r = random.Random(f"intake {seed} {i}"); q = w("rough"); c = r.uniform(*q["capacity"]); t = 0; st = []
    while True:
        t += r.expovariate(q["stops_per_year"] / 365.)
        if t > days: return c, st
        st.append((int(t), int(t) + q["stop_d"]))
def job(a):
    (i, site, L, W), jobs, tag = a; out = []; days = max(max(x["pe"], x["re"]) for x in L)
    for name, rule, n in jobs:
        c, st = rough(tag, i, days); o = dict(FS if rule == "F" else SS)
        if n: o.update(intake=n * UNIT * c, istops=st)
        r = S.run("forecast" if rule == "F" else "thumb", L, W, o); h = hours(r); stay = max(x["re"] - x["rs"] for x in L if x["rn"])
        out.append(dict(cal=i, site=site, job=name, ok=S.ok(r), food=r["food_share"], brought=r["brought"], lost=r["lost_share"], taken=r["taken"], pd=r["person_days"], days=r["days"], books=abs(r["books"]), over=sum(x[1] > x[2] for x in h) / len(h), over_cons=sum(x[1] > x[3] for x in h) / len(h), hw=Q.median(x[1] for x in h), dim=r["dimmed_share"], crews=sum(1 for x in L if x["rn"])))
    return out
def go2(cals, jobs, tag):
    with Pool(2) as p: return [d for o in p.imap(job, [(c, jobs, tag) for c in cals], chunksize=4) for d in o]
def tab(rows):
    out = {}
    for j in dict.fromkeys(r["job"] for r in rows):
        R = [r for r in rows if r["job"] == j]; n = len(R); x = sum(r["ok"] for r in R); out[j] = dict(n=n, passed=x, lower=round(S.lower(x, n), 3), holds=S.lower(x, n) >= .90, food=round(Q.median(r["food"] for r in R), 3), food_p10=round(sorted(r["food"] for r in R)[int(.1 * n)], 3), brought_median=round(Q.median(r["brought"] for r in R)), brought_max=round(max(r["brought"] for r in R)), short_of_CO2=sum(r["brought"] > 100 for r in R), lost_too_much=sum(r["lost"] > .05 for r in R), taken_median=round(Q.median(r["taken"] for r in R)), taken_a_stay=round(Q.median(r["taken"] / r["crews"] for r in R)), taken_a_stay_max=round(max(r["taken"] / r["crews"] for r in R)), over_nominal=round(Q.median(r["over"] for r in R), 3), over_conservative=round(Q.median(r["over_cons"] for r in R), 3), hours_week=round(Q.median(r["hw"] for r in R), 1), dimmed=round(Q.median(r["dim"] for r in R), 3), books=max(r["books"] for r in R))
    return out
if __name__ == "__main__":
    os.chdir(HERE)
    if sys.argv[1] == "size":
        A = [c for c in S.the_set("A")]; old = json.load(open('/home/claude/e534w/results_E534_A1.json'))["table"]["F a1 b0 c1 d0.5 e1"]; z = go2(A, [("F*", "F", 0)], "A"); t0 = tab(z)["F*"]; same = t0["passed"] == old["passed"] and t0["food"] == old["food_median"]
        rows = go2([c for c in A if c[1] == "Mars"], [("F*", "F", 0)] + [(f"S, {n} units", "S", n) for n in range(9)], "A"); t = tab(rows); n = next((k for k in range(9) if t[f"S, {k} units"]["holds"]), None)
        json.dump(dict(control_same_as_E534=same, table=t, units=n), open("size_E535.json", "w"), indent=1); print("control:", same, t0["passed"], t0["food"]); [print(k, x) for k, x in t.items()]; print("units:", n)
    else:
        n = json.load(open("size_E535.json"))["units"]; C = go2(fresh("C"), [("F*", "F", 0), (f"S, {n} units", "S", n), ("S, none", "S", 0)], "C"); D = go2(fresh("D"), [("F*", "F", 0), ("S, carried", "S", 0)], "D"); tc, td = tab(C), tab(D); f = {r["cal"]: r for r in C if r["job"] == "F*"}; s = {r["cal"]: r for r in C if r["job"] == f"S, {n} units"}
        food_kg = [max(0, s[k]["food"] - f[k]["food"]) * s[k]["pd"] * w("earth_food") for k in s]; u = w("unit"); mass = [(n + 1) * u["kg_low"], (n + 1) * u["kg_high"]]; air = w("mars_air"); M = {}
        most = tc[f"S, {n} units"]["taken_a_stay_max"]; kPa = w("pressure_kPa"); V = w("air_m3")["first phase"]
        for m, c in w("carry_over").items():
            mol = most * 1000 / 44.01 / air["CO2"] * c; M[m] = dict(CO_mg_m3=round(mol * air["CO"] * 28.01 * 1000 / V, 2), pressure_rise_pct=round(100 * mol * (air["N2"] + air["Ar"] + air["O2"] + air["CO"]) * 8.314 * 295 / V / 1000 / kPa, 2)); M[m]["ok"] = M[m]["CO_mg_m3"] <= w("CO_limit_mg_m3") and M[m]["pressure_rise_pct"] <= 1
        kW = n * u["W"] * (1 + w("chiller_share")) / 1000; x = tc[f"S, {n} units"]; gain = x["food"] / tc["F*"]["food"] - 1
        mf = {r["cal"]: r for r in D if r["job"] == "F*"}; ms_ = {r["cal"]: r for r in D if r["job"] == "S, carried"}; ratio = [max(0, ms_[k]["food"] - mf[k]["food"]) * ms_[k]["pd"] * w("earth_food") / max(1e-9, ms_[k]["brought"] * (1 + w("tank_per_kg"))) for k in ms_]
        G = dict(M1=x["holds"], M2=gain >= w("worth")["mars_food_gain"] and mass[1] < Q.median(food_kg), M3=M["freezer"]["ok"], M4=kW <= w("power")["share"] * w("power")["three units, net kW"], M5=x["over_nominal"] <= .05, compressor_must_fail=not M["compressor"]["ok"], none_must_fail=not tc["S, none"]["holds"], moon_carry=Q.median(ratio) >= w("worth")["moon_ratio"])
        R = dict(units=n, mars=tc, moon=td, food_gain=round(gain, 3), earth_food_replaced_kg=round(Q.median(food_kg)), units_kg=mass, air=M, power_kW=round(kW, 2), power_share=round(kW / w("power")["three units, net kW"], 4), moon_food_over_CO2=round(Q.median(ratio), 2), moon_CO2_kg_median=td["S, carried"]["brought_median"], rules=G, adopt=all(G[k] for k in ("M1", "M2", "M3", "M4")))
        json.dump(dict(R, rows_C=C, rows_D=D), open("results_E535.json", "w"), indent=0); [print("Mars", k, v) for k, v in tc.items()]; [print("Moon", k, v) for k, v in td.items()]; print({k: v for k, v in R.items() if k not in ("mars", "moon")})
