"""E-535: an intake for CO2 added to E-534 amendment A1, nothing else changed. Amendment A1: options here and tfloor added, nothing else changed. E-534: a fresh test of the weekly sowing forecast. The rule's beliefs and the world are kept apart. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, random, os
os.chdir('/home/claude/e534w'); I = json.load(open('inputs_E534.json')); v = lambda k: I[k]["v"]
_c = os.getcwd(); os.chdir('/home/claude/e530w'); N = {}; exec(open('run_E530.py').read().split('if __name__ == "__main__":')[0], N); os.chdir(_c)
BATCH, V, KC, K, BR, O2, INED, O2C, rooms, AREA, OX, C, CC = (N[k] for k in ('BATCH', 'V', 'KC', 'K', 'BR', 'O2', 'INED', 'O2C', 'rooms', 'A', None or 'O2C', 'O2C', 'O2C')) if False else (N['BATCH'], N['V'], N['KC'], N['K'], N['BR'], N['O2'], N['INED'], N['O2C'], N['rooms'], N['A'], N['N']['OX'], N['N']['C'], N['N']['CC'])
FULL_KG = N['N']['WOB']; DRY_PER_O2 = O2C / (C * CC)                      # dry matter made for each kg of O2, when CO2 and O2 swap one for one
# ---- growth curves (BioSim's), scaled to our seasons, mean 1 over the life
TERM = lambda p, c: [1/p/c, 1/p, c/p, c*c/p, c**3/p, 1/c, 1, c, c*c, c**3, p/c, p, p*c, p*c*c, p*c**3, p*p/c, p*p, p*p*c, p*p*c*c, p*p*c**3, p**3/c, p**3, p**3*c, p**3*c*c, p**3*c**3]
def curve(crop, L):
    m = v("crop_model_2")[{"pepper": "tomato", "kale": "lettuce"}.get(crop, crop)]; T = TERM(m["ppf"], 1200.); tA = sum(x * T[int(i)] for i, x in m["C"].items()); f = L / m["tM"]; tA *= f; tQ = m["tQ"] * f; q = []
    for d in range(L):
        t = d + .5; a = min(1., t / tA); y = 1. if t < tQ else max(0., 1 - (1 - v("canopy")["q_end_share"]) * (t - tQ) / max(1e-9, L - tQ)); q.append(a * y)
    s = sum(q) / L; return [x / s for x in q], tA, tQ
CUR = {c: curve(c, L) for c, L in {b["c"]: b["L"] for b in BATCH}.items()}
EVA_KG_H = v("eva")["kcal_h"] * 4.184 / 1000 / v("eva")["MJ_per_kg_O2"] * v("eva")["RQ"] * O2C   # CO2 breathed into the suit, kg an hour
# ---- calendars
def draw(rng, site):
    G = v("calendars")[site]; U = v("calendars")["upsets"]; L = []; t = 0; k = rng.randint(*(G["landings"] if site == "Moon" else G["crews"]))
    for i in range(k):
        n = rng.choice(G["people"]) if site == "Moon" else rng.randint(*G["people"]); stay = rng.randint(*G["stay_d"]); L.append(dict(ps=t, pe=t + stay, pn=n)); t += rng.randint(*G["gap_d"]) if site == "Moon" else G["gap_d"]
    if site == "Moon":                                                   # never more than fifteen planned at once
        for i, x in enumerate(L):
            while sum(y["pn"] for y in L[:i + 1] if y["ps"] <= x["ps"] < y["pe"]) > G["cap"]: x["ps"] += 7; x["pe"] += 7
            for y in L[i + 1:]: y["pe"] += max(0, x["ps"] - y["ps"]); y["ps"] = max(y["ps"], x["ps"])
    for i, x in enumerate(L):
        x.update(rs=x["ps"], re=x["pe"], rn=x["pn"]); x["ke"] = x["pe"]   # ke: the end the crew itself expects
        if i == 0: continue
        if rng.random() < U["cancelled"]: x["rn"] = 0; continue
        if site == "Moon" and rng.random() < U["late"]: d = rng.randint(*U["late_d"]); x["rs"] += d; x["re"] += d; x["ke"] += d
        if rng.random() < U["fewer"]: x["rn"] = max(1, x["pn"] - rng.randint(1, 2)) if site == "Moon" else max(2, round(x["pn"] / 2))
    for x in L:
        if x["rn"] and rng.random() < U["longer"]: x["re"] += rng.randint(*U["longer_d"])
        elif x["rn"] and site == "Moon" and rng.random() < U["leaves_early"]: x["re"] = rng.randint(x["rs"] + 20, x["re"] - 1)
    return L
def world(rng, kind, days):
    if kind != "W2": return dict(kind=kind, wheat=1., other=1., breath=1., eva=0., lag=37, burned=OX, stops=[])
    g = v("worlds")["W2"]; w = dict(kind=kind, wheat=rng.uniform(*g["wheat_growth"]), other=rng.uniform(*g["other_growth"]), breath=rng.uniform(*g["breath"]), eva=rng.uniform(*g["eva_h_week"]), lag=rng.randint(*g["waste_lag_d"]), burned=rng.uniform(*g["burned_share"]), stops=[])
    t = 0
    while True:
        t += rng.expovariate(g["burner_stops_per_year"] / 365.)
        if t > days: break
        w["stops"].append((int(t), int(t) + g["burner_stop_d"]))
    return w
# ---- one run
def run(rule, L, W, opt=None, e530=None):
    """rule: 'forecast', 'thumb' or 'full'. L: landings as drawn. e530: (real, plan) lists, for the control only"""
    o = dict(floor=.25, eva_known=False, learn=False, dim=False, thumb=v("thumb_m2_per_person"), here=False, tfloor=0., intake=0., runs_below=.9, istops=[]); o.update(opt or {})
    if e530: real, plan = e530; days = max(b for a, b, n in plan)
    else: real = [(x["rs"], x["re"], x["rn"]) for x in L if x["rn"]]; plan = [(x["ps"], x["pe"], x["pn"]) for x in L]; days = max([b for a, b, n in plan] + [b for a, b, n in real])
    crew = lambda cal, t: sum(n for a, b, n in cal if a <= t < b); H = days + 500
    st = [dict(b, sown=None, last=None) for b in BATCH]; ID = range(len(st)); opened = set(); s_ = V("store_kg")["G1, G2"]; cap = s_
    u1 = [b["a"] * O2(b["c"], 56.) / 1000 * O2C for b in st]; r1 = [b["a"] * INED(b["c"], 56.) * b["L"] / 1000 / 7 * K for b in st]; Up = [0.] * H; Rb = [0.] * H; wk = {}; t00 = min(a for a, _, _ in plan)
    gf = [W["wheat"] if b["c"] == "wheat" else W["other"] for b in st]; shp = [CUR[b["c"]][0] if W["kind"] != "W0" else None for b in st]; done = [0.] * len(st); same = W["kind"] != "W2"; sched = {}; pile = {}; maxburn = v("worlds")["W2"]["burner_max_kg_d_factor"] * FULL_KG
    vent = brought = food = need = lost = sown = inn = out = 0.; low = 9e9; s0 = s_; added = 0.; wkly = []; ev = dict(sow={}, harvest={}, kg=0.); hist = []; dimmed = 0; daysin = 0; carb = [0., 0.]; taken = 0.; opt_bias = 0.; exp = {}; hvd = []
    eva_day = W["eva"] * EVA_KG_H / 7
    for t in range(days):
        n = crew(real, t)
        if e530: known = [c for c in real if c[0] <= t] + [c for c in plan if c[0] > t]
        else: known = [(x["rs"], x["ke"] if t < x["ke"] else x["re"], x["rn"]) for x in L if x["rn"] and x["rs"] <= t < x["re"]] + [c for c in plan if c[0] > t]
        if n:
            new = set(rooms(max(n, crew(plan, t) if any(c[0] == t for c in real) else n))) - opened; opened |= new; c2 = V("store_kg")["with G3 or G4"] if opened & {"G3", "G4"} else V("store_kg")["G1, G2"]
            if c2 != cap: s_ += c2 - cap; added += c2 - cap; cap = c2
        else:
            for i in ID:
                b = st[i]
                if b["sown"] is not None:
                    lost += b["a"]
                    for u in range(t, b["sown"] + b["L"]): Up[u] -= u1[i]
                    for d in range(7): Rb[b["sown"] + b["L"] + 37 + d] -= r1[i]
                    b["sown"] = None; done[i] = 0.
        for i in ID:                                                      # harvest
            b = st[i]
            if b["sown"] is not None and t - b["sown"] >= b["L"]:
                g = done[i] / b["L"]; food += KC[b["c"]] * b["a"] * b["L"] * g * min(1., gf[i]); m = b["a"] * b["L"] / 1000 * g * (INED(b["c"], 56.) * min(1., gf[i]) + max(0., gf[i] - 1) * O2(b["c"], 56.) * DRY_PER_O2)
                carb[1] += m; hvd.append(t); ev["harvest"].setdefault(t // 7, []).append((b["c"], b["a"], g)); done[i] = 0.; b["sown"] = None; b["last"] = t
                if same:
                    for d in range(7): sched[t + 37 + d] = sched.get(t + 37 + d, 0) + m / 7
                else: pile[t + W["lag"]] = pile.get(t + W["lag"], 0) + m
        br_b = BR - (eva_day if o["eva_known"] else 0.); lit = sum(b["a"] for b in st if b["sown"] is not None)
        if o["learn"] and t % 7 == 0:                                     # how far the last four weeks came out from what was forecast, kg a day
            hist.append((t, inn - out - brought * 0)); z = [h for h in hist if h[0] >= t - 28]
            if len(z) > 1: opt_bias = ((z[-1][1] - z[0][1]) - sum(exp.get(u, 0.) for u in range(z[0][0], t))) / (t - z[0][0])
        if n:
            ex = {}; P = [crew(known, u) * br_b for u in range(t, min(H, t + 190))]; ends = next((u for u in range(t + 1, t + 200) if not crew(known, u)), None)
            if o["here"]: kh = [c for c in known if c[0] <= t]; ends = next((u for u in range(t + 1, t + 200) if not crew(kh, u)), None)      # A1 (e)
            for i in ID:
                b = st[i]
                if b["sown"] is not None or b["g"] not in opened: continue
                if (t - t00) % 7: continue
                if b["last"] is None and b["slot"] > t - b.setdefault("open", t): continue
                if ends is not None and t + b["L"] > ends and rule != "full": continue
                key = (b["g"], b["c"])
                if t - wk.get(key, -9) < 6: continue
                if key in ex: continue
                if rule == "forecast":
                    x = s_; ok = True; e = t + b["L"]; bias = min(0., opt_bias) if o["learn"] else 0.
                    for j in range(min(190, b["L"] + 37 + 8)):
                        u = t + j; x += P[j] - Up[u] + Rb[u] - (u1[i] if u < e else 0) + (r1[i] if e + 37 <= u < e + 37 + 7 else 0) + bias
                        if x > cap: x = cap
                        if x < o["floor"] * cap: ok = False; break
                elif rule == "thumb": ok = lit + b["a"] <= o["thumb"] * n * (br_b / BR) and s_ >= o["tfloor"] * cap
                else: ok = True
                if not ok: ex[key] = 1; continue
                b["sown"] = t; sown += b["a"]; lit += b["a"]; wk[key] = t; e = t + b["L"]; ev["sow"].setdefault(t // 7, []).append((b["c"], b["a"]))
                for u in range(t, e): Up[u] += u1[i]
                for d in range(7): Rb[e + 37 + d] += r1[i]
        # the world's day
        light = 1.
        if o["dim"] and s_ < v("dim")["below_share"] * cap: light = max(v("dim")["least_light"], v("dim")["least_light"] + (1 - v("dim")["least_light"]) * s_ / (v("dim")["below_share"] * cap)); dimmed += 1 if n else 0
        up = 0.
        for i in ID:
            b = st[i]
            if b["sown"] is not None: f = (shp[i][t - b["sown"]] if shp[i] else 1.) * light; done[i] += f; up += u1[i] * gf[i] * f
        if same: burn = sched.pop(t, 0.)
        else:
            burn = 0.
            if not any(a <= t < z for a, z in W["stops"]) and n:          # a burner needs people there
                room_ = maxburn
                for d in sorted(k for k in pile if k <= t):
                    q = min(pile[d], room_); pile[d] -= q; burn += q; room_ -= q
                    if pile[d] < 1e-9: del pile[d]
                    if room_ <= 0: break
        g_in = n * (BR * W["breath"] - eva_day) + burn * W["burned"] * C * CC; inn += g_in; out += up; carb[0] += up; exp[t] = n * br_b + Rb[t] - Up[t]
        if o["intake"] and s_ < o["runs_below"] * cap and not any(q <= t < z for q, z in o["istops"]): g = min(o["intake"], cap - s_); taken += g; inn += g; g_in += g      # E-535
        s_ += g_in - up
        if s_ > cap: vent += s_ - cap; s_ = cap
        low = min(low, s_)
        if s_ < 0: brought -= s_; s_ = 0.
        need += n * V("need_kcal"); daysin += 1 if n else 0
        if t % 7 == 0: wkly.append((t, n, round(s_, 1), cap, round(sum(b["a"] for b in st if b["sown"] is not None), 1), sorted(opened)[-1] if opened else ""))
    err = s0 + added + inn + brought - out - vent - s_
    return dict(brought_kg=round(brought), brought=brought, taken=taken, lowest_kg=round(low, 1), food_share=round(food / need, 3) if need else 0., lost_share=round(lost / sown, 3) if sown else 0., sown_m2=round(sown), let_out_kg=round(vent), dimmed_share=round(dimmed / max(1, daysin), 3), books=err, wk=wkly, ev=ev, days=days, person_days=sum(n * (b - a) for a, b, n in real))
def ok(r): p = v("pass_rule"); return r["brought"] <= p["import_kg"] and r["lost_share"] <= p["lost_share"]
def lower(x, n, conf=.95):
    """one-sided exact lower bound on a share"""
    if x == 0: return 0.
    a = 1 - conf; lo, hi = 0., 1.
    tail = lambda p: sum(math.comb(n, i) * p**i * (1 - p)**(n - i) for i in range(x, n + 1))
    for _ in range(60):
        m = (lo + hi) / 2
        if tail(m) < a: lo = m
        else: hi = m
    return lo
def the_set(name):
    s = v("sets")[name]; out = []
    for i in range(s["n"]):
        rng = random.Random(s["seed"] * 100000 + i); site = "Moon" if i % 2 == 0 else "Mars"; L = draw(rng, site); d = max(max(x["pe"], x["re"]) for x in L); out.append((i, site, L, world(rng, "W2", d)))
    return out
