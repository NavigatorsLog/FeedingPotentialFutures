"""E-533: which joints come apart by hand, and which parts can be made on the base. AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys
I = json.load(open("inputs_E533.json")); V = lambda k: I[k]["v"]; RU = {k: v["v"] for k, v in I["rules"].items()}; K = I["kinds"]; CAB = {k: v["v"] for k, v in I["cabin"].items()}
ROOM = json.load(open("room_E533.json"))
GPM = 15.850323; PSI = 6.894757
def drop(kind, b):                    # kPa lost in ONE joint of this kind on this line
    q, od = b["q"], b["od"]
    if not q or kind in ("none", "weld", "bolt", "clamp", "lid", "yoke", "band"): return 0.
    v = q / 1000 / (math.pi * ((od - 1.42) / 1000) ** 2 / 4)
    if kind == "clampv": return 2 * .1 * .5 * 1000 * v * v / 1000
    if kind == "drybig": return V("big_K") * .5 * 1000 * v * v / 1000
    s = next((x for x in V("dry_sizes") if x[0] >= od - .1), V("dry_sizes")[-1]); return (q * GPM / 60 * 60 / s[1]) ** 2 * PSI if False else ((q * GPM) / s[1]) ** 2 * PSI
def spill(kind, b):
    od = b["od"]; m = K[kind]["spill"]
    if m in ("none", "gas", "air", "power"): return 0.
    if m == "all": return b["behind_L"]
    if m == "drained": return 0.
    s = next((x for x in V("dry_sizes") if x[0] >= od - .1), None); return (s[2] if s else .182 * (od / 25.4) ** 2) / 1000
PAIR = dict(J01=2, J02=2, J03=12, J04=1, J05=2, J06=2, J07=2, J08=0, J09=2, J10=2, J11=2, J12=8, J13=2, J14=4, J15=2, J16=2, J21=4, J22=4, J23=4)    # joints the water goes through in one line [CL]
ALLOW = {"AIR": ["band", "bolt", "weld"], "GAS": ["yoke", "bolt"], "OX": ["bolt", "weld"], "MIST": ["bolt", "clamp", "clampv", "weld"]}
def gates(kind, b, force=False):
    k, f = K[kind], []; allow = ALLOW.get(b["line"], ["bolt", "clamp", "clampv", "dry", "dryti", "drybig", "weld"])
    if b["id"] in ("J02", "J11", "J17", "J08"): allow = allow + ["lid"]
    if b["id"] == "J04": allow = allow + ["none"]
    if kind not in allow and not force: return ["not made for this"]
    if (b["opens"] >= RU["hand_if_opens"] or (b["opens"] > 0 and b["hours"] <= RU["hand_if_hours"])) and not k["hand"]: f.append("G1 by hand")
    if b["opens"] > 0 and spill(kind, b) > RU["spill_L"][b["fluid"]]: f.append("G2 spill")
    lim = RU["friction_kPa"].get(b["line"]); d = drop(kind, b) * PAIR.get(b["id"], 0)
    if lim is not None and d > lim: f.append("G3 flow")
    w = k.get("wetted", [])
    if b["fluid"] in ("roots", "acid") and ("steel" in w or "fluoroelastomer" in w): f.append("G4 material")
    if b["fluid"] == "silver" and "titanium" in w: f.append("G4 material")
    if b["fluid"] == "pure oxygen" and kind not in ("weld", "bolt"): f.append("G4 material")
    if b["id"] in ("J22", "J20") and ("fluoroelastomer" in w or kind in ("clamp", "clampv", "dryti")): f.append("G4 material")
    if b["od"] > k.get("max_od", 9e9): f.append("G5 size")
    if kind == "weld" and b["opens"] > 0: f.append("G1 cannot open")
    if kind == "weld" and b["id"] in ("J03", "J23", "A03"): f.append("joined on the base")
    return f
def hours(kind, b): return K[kind]["min"] / 60 * b["opens"] if K[kind]["min"] < 1e8 else 0.
def choose(b):
    P = [k for k in K if k not in ("plug", "lug") and not gates(k, b)]
    if not P: return None, []
    m = min(hours(k, b) for k in P); T = [k for k in P if hours(k, b) <= m + RU["leak_tie_h"]]; s = min(K[k]["seals"] for k in T); T2 = [k for k in T if K[k]["seals"] == s]
    return min(T2, key=lambda k: K[k]["kg1"]), P
def contact(A):
    need = A * RU["contact_margin"] / CAB["air_factor"]; s = next((c for c in V("contacts") if c[1] >= need), None); return need, s
# ---------- part A
A = []
for b in I["breaks"]:
    c, P = choose(b); A.append(dict(id=b["id"], what=b["what"], n=b["n"], opens=b["opens"], choice=c, passes=P, fails={k: gates(k, b) for k in K if k not in ("plug", "lug") and gates(k, b) and gates(k, b) != ["not made for this"]}, crew_h=round(hours(c, b), 2) if c else None, spill_L=spill(c, b) if c else None, kPa=round(drop(c, b) * PAIR.get(b["id"], 0), 2) if c else None))
E = []
for p in I["power"]:
    need, s = contact(p["A"]); kind = "plug" if s else "lug"; E.append(dict(id=p["id"], what=p["what"], n=p["n"], opens=p["opens"], amps=round(p["A"], 1), needs=round(need, 1), contact=s[0] if s else None, choice=kind, by_hand_ok=not (kind == "lug" and p["opens"] >= RU["hand_if_opens"]), crew_h=round(K[kind]["min"] / 60 * p["opens"], 2)))
ALL = A + E; TRUE = ("dry", "dryti", "drybig", "plug", "yoke"); HAND = [k for k in K if K[k]["hand"]]
def share(S, w): t = sum(x[w] for x in ALL); return round(100 * sum(x[w] for x in ALL if x["choice"] in S) / t, 1)
def share2(S, w, L): t = sum(x[w] for x in L); return round(100 * sum(x[w] for x in L if x["choice"] in S) / t, 1) if t else None
notray = [x for x in ALL if x["id"] != "J04"]
claim = {"by hand, by openings, %": share(HAND, "opens"), "by hand, by number, %": share(HAND, "n"), "true quick disconnect, by openings, %": share(TRUE, "opens"), "true quick disconnect, by number, %": share(TRUE, "n"), "without the tray drips": {"by hand, by openings": share2(HAND, "opens", notray), "true, by openings": share2(TRUE, "opens", notray), "true, by number": share2(TRUE, "n", notray)}, "cables only": {"true, by number": share2(TRUE, "n", E), "true, by openings": share2(TRUE, "opens", E)}, "pipes and ducts only": {"by hand, by openings": share2(HAND, "opens", A), "true, by number": share2(TRUE, "n", A), "true, by openings": share2(TRUE, "opens", A)}}
# ---------- three plans
def plan(pick):
    t = dict(seals=0, kg=0., crew_h=0., litres=0., failing=[])
    for b in I["breaks"]:
        k = pick(b); t["seals"] += K[k]["seals"] * b["n"]; t["kg"] += K[k]["kg1"] * b["n"] * (1 if b["line"] == "AIR" else max(.3, b["od"] / 50)); t["crew_h"] += hours(k, b) if K[k]["min"] < 1e8 else 0; t["litres"] += spill(k, b) * b["opens"]; f = [x for x in gates(k, b, True)]
        if f: t["failing"].append([b["id"], k, f])
    return {k: (round(v, 1) if isinstance(v, float) else v) for k, v in t.items()}
def q(b):
    if b["line"] == "AIR": return "band"
    if b["line"] == "GAS": return "yoke"
    return "dry" if b["od"] <= 25.4 else "drybig" if b["od"] <= 102 else "clamp"
def tools(b): return "bolt"
CH = {a["id"]: a["choice"] for a in A}; PL = {"Q quick everywhere": plan(q), "R by the rules": plan(lambda b: CH[b["id"]] or "clamp"), "T tools": plan(tools)}
# ---------- keys
def keys(same=False):
    out, bad = {}, []
    BK = {b["id"]: b for b in I["breaks"]}
    for pl, js in I["places"].items():
        G = {}
        for j in js:
            for f in I["fluids_at"].get(j, []): G.setdefault("one" if same else (CH[j] if CH[j] not in ("clamp", "clampv") else "clamp", BK[j]["od"]), {}).setdefault(f, []).append(j)
        for g, F in G.items():
            for i, f in enumerate(sorted(F)): out.setdefault(pl, []).append(dict(size=g if same else [g[0], g[1]], fluid=f, key=1 if same else i + 1, joints=F[f]))
            if same and len(F) > 1: bad.append([pl, sorted(F)])
        if not same:
            seen = {}
            for x in out.get(pl, []):
                k = (tuple(x["size"]), x["key"])
                if k in seen and seen[k] != x["fluid"]: bad.append([pl, k])
                seen[k] = x["fluid"]
    return out, bad
KY, bad = keys(); _, badsame = keys(True); most = max(x["key"] for v in KY.values() for x in v)
# ---------- controls A
D = {"1 in dry-break on the 102 mm pump line fails": gates("dry", next(b for b in I["breaks"] if b["id"] == "J01")), "steel dry-break on plant food fails": gates("dry", next(b for b in I["breaks"] if b["id"] == "J07")), "plug on the 403 A feeder fails": contact(403)[1] is None, "one size and key for all fails": len(badsame)}
# ---------- a pump swap
SW = V("swap"); base = sum(SW.values()); swap = {k: round((base + 2 * K[k]["min"] + 2 * .5) / 60, 2) for k in ("bolt", "clamp", "clampv")}; swap["record now (E-066)"] = 4.0
# ---------- part B
def enough(m, p):
    if m > 30: return math.ceil(m + 3.09 * math.sqrt(m))      # amendment A2: the exact sum never ends for large means
    n = 0; t = math.exp(-m); c = t
    while c < p: n += 1; t *= m / n; c += t
    return n
WAYS = I["ways"]; G = {k: v["v"] for k, v in I["gates"].items()}
def wgates(w, s):
    W, f = WAYS[w], []
    if w == "fly": return f
    if not W["sealed"] and W["melt_g"] > G["melt_g"]: f.append("H1 danger")
    if w == "plastic": f.append("H2 fire")
    if w == "machine" and s["now"] == "titanium": f.append("H1 danger")
    if w.startswith("print") and s["role"] in G["no_print_roles"]: f.append("H3 duty")
    if w == "plastic" and s["role"] in G["no_print_roles"] + ["holds pressure", "guards people"]: f.append("H3 duty")
    if w == "cast" and s["role"] in G["no_cast_roles"] + ["fastener"]: f.append("H3 duty")
    if s["mm"] > W["box_mm"]: f.append("H4 fits")
    if s["role"] in ("touches plant food",) : f.append("H5 material")
    if s["now"] == "PTFE" and w not in ("machine",): f.append("H5 material")
    return f
def partB(x):
    R = []; tot = {}
    for s in I["small_parts"]:
        m = s["n"] * s["p"] * x; n = enough(m, V("pos")); ok = {w: wgates(w, s) for w in WAYS}; R.append(dict(id=s["id"], what=s["what"], breaks=round(m, 2), fly_n=n, fly_kg=round(n * s["kg"], 2), ways=[w for w in WAYS if not ok[w]], refused={w: f for w, f in ok.items() if f}, shelf=[w for w in WAYS if w != "fly" and not ok[w] and WAYS[w]["h"] > s["hours"]]))
    return R
def pays(x, stays):
    out = {}
    for name, W in (("print", ["print"]), ("print_big", ["print_big"]), ("machine", ["machine"]), ("print_big and machine", ["print_big", "machine"]), ("print and machine", ["print", "machine"])):
        L = [s for s in I["small_parts"] if any(not wgates(w, s) for w in W)]; fly = sum(enough(s["n"] * s["p"] * x * stays, V("pos")) * s["kg"] for s in L)
        waste = max(I["stock"]["v"]["waste"][w] for w in W); mu = sum(s["n"] * s["p"] * x * stays * s["kg"] for s in L); var = sum(s["n"] * s["p"] * x * stays * s["kg"] ** 2 for s in L); feed = (mu + 3.09 * math.sqrt(var)) * waste; shelf = sum(s["kg"] for s in L if min(WAYS[w]["h"] for w in W if not wgates(w, s)) > s["hours"])
        kg = sum(WAYS[w]["kg"] for w in W); out[name] = dict(kinds=len(L), flown_kg=round(fly, 1), stock_kg=round(feed, 1), shelf_kg=round(shelf, 1), machine_kg=kg, saves_kg=round(fly - feed - shelf - kg, 1), pays=fly > feed + shelf + kg)
    return out
B = {str(x): partB(x) for x in (.1, 1, 10)}; PAY = {f"{x}x, {n} stay{'s' if n > 1 else ''}": pays(x, n) for x in (.1, 1, 10) for n in (1, V("stays"))}
E6 = V("e066"); tot = sum(e[1] for e in E6); mk = sum(e[1] * e[2] for e in E6); O = V("owens"); own = round(100 * (1 - O["third_made"] / O["all_flown"]), 1)
sp = {s["id"]: s for s in I["small_parts"]}
DB = {"printed plastic clip refused": wgates("plastic", sp["K05"]), "cast handrail bracket refused": wgates("cast", sp["K12"]), "titanium part machined in the cabin refused": wgates("machine", sp["K17"]), "Owens and de Weck saving, %": own}
sm = V("stays"); big = {"kg a stay that could be made": round(mk, 1), "share_pct": round(100 * mk / tot, 1), "stays until a 180 kg printer and 90 kg mill are paid for by these alone": round(270 / (mk * (1 - 0)) if mk else 9e9, 1)}
R = dict(A=A, E=E, claim=claim, plans=PL, keys=KY, keys_bad=bad, most_keys=most, controls_A=D, swap_h=swap, B=B, pays=PAY, controls_B=DB, big_spares=big, room=ROOM)
json.dump(R, open("results_E533.json", "w"), indent=1)
if __name__ == "__main__":
    for a in A: print(a["id"], a["n"], a["opens"], a["choice"], a["crew_h"], "h", a["kPa"], "kPa |", a["passes"])
    for e in E: print(e["id"], e["what"], e["amps"], e["needs"], e["contact"], e["choice"], e["by_hand_ok"], e["crew_h"])
    print(json.dumps(claim, indent=0)); print(json.dumps(PL)[:3000]); print(bad, most, D); print(swap)
    for b in B["1"]: print(b["id"], b["what"], b["breaks"], b["fly_n"], b["fly_kg"], b["ways"], "shelf first:", b["shelf"])
    for k, v in PAY.items(): print(k, v)
    print(DB, big, "cast allowed for:", [b["id"] for b in B["1"] if "cast" in b["ways"]])
