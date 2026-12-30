"""E-530 amendment A1: sowing by a weekly forecast (designed after the first result). AI safety gate not yet passed; human review required (DR-25)."""
import json, sys
exec(open('run_E530.py').read().split('if __name__ == "__main__":')[0])
def fc(mode, real, plan, w=56., lag=37, extra=0., floor=.25, days=None):
    days = days or max(b for a, b, n in plan); H = days + 400; seen = set(); wk = {}; st = [dict(b, sown=None, last=None) for b in BATCH]; opened = set(); vent = brought = food = need = lost = sown = 0.; hv = []; low = 9e9; s_ = V("store_kg")["G1, G2"]; cap = s_; Up = [0.] * H; Rb = [0.] * H; log = []; t00 = min(a for a, _, _ in plan)
    br = BR + extra; u1 = {id(b): b["a"] * O2(b["c"], w) / 1000 * O2C for b in st}; r1 = {id(b): b["a"] * INED(b["c"], w) * b["L"] / 1000 / 7 * K for b in st}
    for t in range(days):
        n = crew(real, t); known = [c for c in real if c[0] <= t] + ([c for c in plan if c[0] > t] if mode == "calendar" else [])
        if n:
            new = set(rooms(max(n, crew(plan, t) if mode == "calendar" and any(c[0] == t for c in real) else n))) - opened; opened |= new; c2 = V("store_kg")["with G3 or G4"] if opened & {"G3", "G4"} else V("store_kg")["G1, G2"]
            if c2 != cap: s_ += c2 - cap; cap = c2
        else:
            for b in st:
                if b["sown"] is not None:
                    lost += b["a"]
                    for u in range(t, b["sown"] + b["L"]): Up[u] -= u1[id(b)]
                    for d in range(7): Rb[b["sown"] + b["L"] + lag + d] -= r1[id(b)]
                    b["sown"] = None
        for b in st:
            if b["sown"] is not None and t - b["sown"] >= b["L"]: food += KC[b["c"]] * b["a"] * b["L"]; hv.append(t); b["sown"] = None; b["last"] = t
        if n:
            ex = {}
            P = [crew(known, u) * br for u in range(t, min(H, t + 190))]; ends = next((u for u in range(t + 1, t + 200) if not crew(known, u)), None)
            for b in st:
                if b["sown"] is not None or b["g"] not in opened: continue
                if (t - t00) % 7: continue
                if b["last"] is None and b["slot"] > t - b.setdefault("open", t): continue
                if ends is not None and t + b["L"] > ends: continue
                key = (b["g"], b["c"])
                if t - wk.get(key, -9) < 6: continue
                if key in ex: continue                       # the same crop just failed the forecast today
                x = s_; ok = True; e = t + b["L"]
                for i in range(min(190, b["L"] + lag + 8)):
                    u = t + i; x += P[i] - Up[u] + Rb[u] - (u1[id(b)] if u < e else 0) + (r1[id(b)] if e + lag <= u < e + lag + 7 else 0)
                    if x > cap: x = cap
                    if x < floor * cap: ok = False; break
                if not ok: ex[key] = 1; continue
                b["sown"] = t; sown += b["a"]; wk[key] = t
                for u in range(t, e): Up[u] += u1[id(b)]
                for d in range(7): Rb[e + lag + d] += r1[id(b)]
        s_ += n * br + Rb[t] - Up[t]
        if s_ > cap: vent += s_ - cap; s_ = cap
        low = min(low, s_)
        if s_ < 0: brought -= s_; s_ = 0.
        need += n * V("need_kcal"); log.append((t, n, round(s_, 1), cap, round(sum(b["a"] for b in st if b["sown"] is not None), 1)))
    pr = [l for l in log if l[1]]; full = sum(A.values()); return dict(brought_kg=round(brought), let_out_kg=round(vent), lowest_kg=round(low, 1), food_share=round(food / need, 3), lost_share=round(lost / sown, 3) if sown else 0, sown_m2=round(sown), mean_area_m2=round(sum(l[4] for l in pr) / len(pr), 1), mean_share_of_all_rooms=round(sum(l[4] for l in pr) / len(pr) / full, 2), first_harvest_d=hv[0] if hv else None, log=log)
MODES = ("calendar", "here"); NM = {"calendar": "Forecast, calendar", "here": "Forecast, here"}
if __name__ == "__main__":
    out = {}
    def both(**k):
        T = {c: {NM[m]: sl(fc(m, I["schedules"][c], I["schedules"][c], **k)) for m in MODES} for c in CAL}; U = {u: {NM[m]: sl(fc(m, *upset(u), **k)) for m in MODES} for u in I["upsets"]}; o = {}
        for w in NM.values(): o[w] = dict(V1=all(T[c][w]["brought_kg"] == 0 for c in CAL), V2=all(U[u][w]["brought_kg"] <= 100 for u in U), V3=all(T[c][w]["lost_share"] <= .05 for c in CAL), food=round(sum(T[c][w]["food_share"] for c in CAL) / len(CAL), 3))
        return dict(planned=T, upsets=U, score=o)
    out["base"] = both(); ex = V("toilet_CO2") + V("scraps_CO2"); out["toilet and scraps burned"] = both(extra=ex); out["wheat at 78"] = both(w=78.); out["waste back in 2 d"] = both(lag=2)
    out["15 people from day 0"] = {NM[m]: sl(fc(m, I["schedules"]["Fifteen from day 0"], I["schedules"]["Fifteen from day 0"])) for m in MODES}
    pick = [w for w, x in out["base"]["score"].items() if x["V1"] and x["V2"] and x["V3"]]; out["chosen"] = max(pick, key=lambda w: out["base"]["score"][w]["food"]) if pick else None
    out["logs"] = {c: fc("calendar", I["schedules"][c], I["schedules"][c])["log"][::7] for c in CAL}
    json.dump(out, open("results_E530_A1.json", "w"), indent=1)
    for c, x in out["base"]["planned"].items():
        for w, d in x.items(): print(c, "|", w, {k: d[k] for k in ("brought_kg", "let_out_kg", "lowest_kg", "food_share", "lost_share", "mean_share_of_all_rooms")})
    for u, x in out["base"]["upsets"].items(): print(u, {w: (d["brought_kg"], d["lowest_kg"], d["lost_share"], d["food_share"]) for w, d in x.items()})
    for k in ("base", "toilet and scraps burned", "wheat at 78", "waste back in 2 d"): print(k, out[k]["score"])
    print(out["15 people from day 0"], out["chosen"])
