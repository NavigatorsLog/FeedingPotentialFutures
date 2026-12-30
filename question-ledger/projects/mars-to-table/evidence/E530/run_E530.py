"""E-530: planting that follows the crew. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
s = open('/home/claude/e526w/run_E526.py').read(); N = {'__file__': '/home/claude/e526w/run_E526.py', '__name__': 'x'}; exec(s, N)
I = json.load(open('inputs_E530.json')); V = lambda k: I[k]["v"]
A, O2, INED, O2C, DAYS = N['AREA'], N['o2'], N['ined'], N['O2C'], N['DAYS']; K = N['OX'] * N['C'] * N['CC']; BR = N['CREW_O2'] * N['RQ'] * O2C
FULL = {}
for (g, c), a in A.items(): FULL[c] = FULL.get(c, 0) + a
KC = {c: V("kcal_d_full")[c] / FULL[c] for c in FULL}          # kcal a day for each lit m2 in steady growth
BATCH = []
for (g, c), a in A.items():
    n = max(1, round(DAYS[c] / 7)); BATCH += [dict(g=g, c=c, a=a / n, slot=7 * i, L=DAYS[c]) for i in range(n)]
def crew(cal, t): return sum(n for a, b, n in cal if a <= t < b)
def rooms(n): return ("G1", "G2") if n < 8 else ("G1", "G2", "G3") if n < 12 else ("G1", "G2", "G3", "G4")
def run(way, real, plan, w=56., lag=37, days=None, extra=0.):
    days = days or max(b for a, b, n in plan); lag = int(lag); cap_t = lambda t, op: V("store_kg")["with G3 or G4"] if op & {"G3", "G4"} else V("store_kg")["G1, G2"]
    wk = {}; st = [dict(b, sown=None, last=None) for b in BATCH]; opened = set(); start = 370. if way == "All" else None; s_ = None; vent = brought = 0.; ret = {}; food = 0.; need = 0.; lost = sown = 0.; hv = []; low = 9e9; log = []; up1 = {id(b): b["a"] * O2(b["c"], w) / 1000 * O2C for b in st}; net1 = {id(b): up1[id(b)] - b["a"] * INED(b["c"], w) / 1000 * K for b in st}
    breath = lambda n: n * (BR + extra); kc_day = 0.; pc = 0.; ends = [t for t in range(days + 1) if crew(plan, t - 1) and not crew(plan, t)]
    for t in range(days):
        n = crew(real, t); pn = crew(plan, t)
        if n: opened |= set(rooms(n if way != "All" else 15)) if way in ("All", "Rooms", "Present") else set(rooms(max(n, pn)))
        cap = cap_t(t, opened) if opened else V("store_kg")["G1, G2"]
        if s_ is None: s_ = cap
        elif t and cap != log[-1][3]: s_ += cap - log[-1][3]          # a room that opens brings its own full store
        if not n:
            for b in st:
                if b["sown"] is not None: lost += b["a"]; b["sown"] = None; ret[t + lag] = ret.get(t + lag, 0) + 0
        up = 0.
        for b in st:
            if b["sown"] is not None and t - b["sown"] >= b["L"]:       # harvest
                kc = KC[b["c"]] * (w / 56. if False else 1) * b["a"] * b["L"]; food += kc; hv.append(t); m = b["a"] * INED(b["c"], w) * b["L"] / 1000
                for d in range(7): ret[t + lag + d] = ret.get(t + lag + d, 0) + m / 7
                b["sown"] = None; b["last"] = t
        if n:
            grow = sum(net1[id(b)] for b in st if b["sown"] is not None)
            for b in st:
                if b["sown"] is not None or b["g"] not in opened or (b["last"] is None and (t - min(a for a, _, _ in plan)) % 7 != 0): continue
                if b["last"] is None and way != "Plan" and b["slot"] > t - b.setdefault("open", t): continue
                if b["last"] is None and way == "Plan" and b["slot"] > t - b.setdefault("open", t): continue
                if t - wk.get((b["g"], b["c"]), -9) < 6: continue
                if way in ("Present", "Plan"):
                    if way == "Present": lim = breath(n)
                    else:
                        fut = [crew(plan, u) for u in range(t, min(t + b["L"], days))]; lim = breath(min(sum(fut) / len(fut), max(n, 1) + 1e9))
                        e = next((x for x in ends if x > t), None)
                        if e is not None and t + b["L"] > e: continue
                        if s_ < V("floor_share") * cap: continue
                    if grow + net1[id(b)] > lim: continue
                b["sown"] = t; sown += b["a"]; grow += net1[id(b)]; wk[(b["g"], b["c"])] = t
        up = sum(up1[id(b)] for b in st if b["sown"] is not None); back = ret.pop(t, 0) * K; s_ += breath(n) + back - up
        if s_ > cap: vent += s_ - cap; s_ = cap
        low = min(low, s_)
        if s_ < 0: brought += -s_; s_ = 0.
        need += n * V("need_kcal"); log.append((t, n, round(s_, 1), cap, round(sum(b["a"] for b in st if b["sown"] is not None), 1)))
    gaps = [b - a for a, b in zip([0] + hv, hv + [days])]; present = [l for l in log if l[1]]
    return dict(brought_kg=round(brought), let_out_kg=round(vent), lowest_kg=round(low, 1), food_share=round(food / need, 3) if need else 0, lost_share=round(lost / sown, 3) if sown else 0, sown_m2=round(sown), mean_area_m2=round(sum(l[4] for l in present) / max(1, len(present)), 1), first_harvest_d=hv[0] if hv else None, log=log)
def upset(u):
    x = I["upsets"][u]; plan = I["schedules"][x["of"]]; real = [x["change"].get(str(i), c) if str(i) in x["change"] else c for i, c in enumerate(plan)]; return [c for c in real if c], plan
WAYS = ("All", "Rooms", "Present", "Plan"); CAL = [k for k in I["schedules"] if not k.startswith("Fifteen")]; sl = lambda d: {k: v for k, v in d.items() if k != "log"}
def table(**k): return {c: {w: sl(run(w, I["schedules"][c], I["schedules"][c], **k)) for w in WAYS} for c in CAL}
def utable(**k): return {u: {w: sl(run(w, *upset(u), **k)) for w in WAYS} for u in I["upsets"]}
def score(T, U):
    o = {}
    for w in WAYS: o[w] = dict(V1=all(T[c][w]["brought_kg"] == 0 for c in CAL), V2=all(U[u][w]["brought_kg"] <= V("upset_import_kg") for u in U), V3=all(T[c][w]["lost_share"] <= V("lost_share") for c in CAL), food=round(sum(T[c][w]["food_share"] for c in CAL) / len(CAL), 3))
    P = [w for w in WAYS if all(o[w][v] for v in ("V1", "V2", "V3"))]; return o, (max(P, key=lambda w: o[w]["food"]) if P else None)
if __name__ == "__main__":
    F = I["schedules"]["Fifteen from day 0"]; ref = N['slim'](N['start'](56., 15, N['G'], 37, 370)); me = run("All", F, F, days=420); two = sum(A[k] * O2(k[1], 56.) for k in A if k[0] in ("G1", "G2")) / 1000 * O2C - K * sum(A[k] * INED(k[1], 56.) for k in A if k[0] in ("G1", "G2")) / 1000 - 4 * BR
    ctl = {"lowest store, fifteen people": dict(E526=ref["lowest_kg"], here=me["lowest_kg"], ok=abs(me["lowest_kg"] - ref["lowest_kg"]) <= 5), "gap for four people, kg a day": dict(scoping=.71, here=round(two, 2), ok=abs(two - .713) < .02)}
    T, U = table(), utable(); o, best = score(T, U); ctl["all rooms for four people must fail"] = T[CAL[0]]["All"]["brought_kg"] > 0
    ex = V("toilet_CO2") + V("scraps_CO2"); X = {"waste back in 2 d": (table(lag=2), utable(lag=2)), "wheat at 78": (table(w=78.), utable(w=78.)), "toilet and scraps burned": (table(extra=ex), utable(extra=ex))}
    R = dict(controls=ctl, planned=T, upsets=U, score=o, chosen=best, toilet=dict(gap=round(two, 2), closes_kg_d=round(4 * ex, 2), share=round(4 * ex / two, 2)), other={k: dict(planned=a, upsets=b, score=score(a, b)) for k, (a, b) in X.items()}, logs={c: {w: run(w, I["schedules"][c], I["schedules"][c])["log"][::7] for w in ("Rooms", "Plan")} for c in CAL})
    json.dump(R, open("results_E530.json", "w"), indent=1); print(json.dumps(ctl))
    for c in T:
        print(c)
        for w in WAYS: print("  ", w, T[c][w])
    for u in U: print(u, {w: (U[u][w]["brought_kg"], U[u][w]["lost_share"], U[u][w]["food_share"]) for w in WAYS})
    print(o, best, R["toilet"]); print({k: v["score"] for k, v in R["other"].items()})
