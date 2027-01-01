"""E-561: sizes, drop, fill and weight of every cable in a growth room, for three lamp circuits and three ways. python3 run_E561.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, itertools, copy
I = json.load(open("inputs_E561.json")); A = json.load(open("inputs_A1.json")); v = lambda k: I[k]["v"]; B = json.load(open("inputs_A2.json")); A3 = json.load(open("inputs_A3.json")); w2 = lambda k: B[k]["v"]; V = v("volt"); PI4 = math.pi / 4
sys.path.insert(0, "/home/claude/e561w"); from boxes import boxes
G = list(v("copper_75C_A"))
HEAT = None
def size(kW, L, fac=1.25, ver=0, thin=0, duty=1.0):   # (amps, breaker, gauge, drop %)
    a = kW * 1000 / V; b = next((x for x in v("breakers_A") if x >= a * fac - 1e-9), None)
    if b is None: return a, None, None, None
    def ok(g): return min(v("copper_75C_A")[g] * v("air_factor"), v("small_max_A").get(g, 1e9)) >= (b if v("copper_75C_A")[g] * v("air_factor") < b or g in v("small_max_A") else 0) and v("copper_75C_A")[g] * v("air_factor") >= b
    drop = lambda g: 2 * L * v("ohm_km")[g] / 1000 * a / V * 100
    i = next((n for n, g in enumerate(G) if ok(g) and drop(g) <= v("drop_max_pct")), None)
    if i is None: return a, b, None, None
    if HEAT and not thin:   # A3: least copper and heat together
        cost = lambda g: 2 * L * v("copper_g_m")[g] * v("insul_factor") / 1e6 + duty * 2 * L * v("ohm_km")[g] / 1000 * a * a / 1000 * HEAT
        i = min((n for n, g in enumerate(G) if ok(g) and drop(g) <= v("drop_max_pct")), key=lambda n: cost(G[n]))
    i = max(0, i - thin); return a, b, G[i], drop(G[i])
def control():   # the six circuits of D-412; lengths of D-412 are not printed, so the drop is left at 5 m
    h = v("harvest_kW"); want = {"PNL-HV-Gn": (32, "8"), "GHR-Gn": (20, "12"), "TEL-Gn": (2, "14"), "TSD-Gn": (6, "14"), "stations": (3, "14"), "CTL-HV-Gn": (4, "14")}
    got = {k: size(h[k], 5)[1:3] for k in want}; return {k: [got[k], want[k], tuple(got[k]) == want[k]] for k in want}
WAY = {"O": {"RO": (.75, 4.33), "LO": (-.75, 4.33), "RU": (1.90, -1.35), "LU": (-1.61, -1.26), "RW": (w2("strip_x"), 2.0), "LW": (-w2("strip_x"), 2.0)}, "U": {"RO": (1.90, -1.35), "LO": (-1.61, -1.26), "RU": (1.90, -1.35), "LU": (-1.61, -1.26), "RW": (1.90, -1.35), "LW": (-1.61, -1.26)}, "W": {"RO": (w2("strip_x"), 2.0), "LO": (-w2("strip_x"), 2.0), "RU": (w2("strip_x"), 2.0), "LU": (-w2("strip_x"), 2.0), "RW": (w2("strip_x"), 2.0), "LW": (-w2("strip_x"), 2.0)}}
CAB = {"A": (1.4, 1.9, -7.6), "B": (-1.0, 1.9, -7.6)}; HV = (3.5, 1.3, -.55)
def along(way, tray, to, cab):
    x, y = WAY[way][tray]; c = CAB[cab]; y0 = 0 if y < 0 else 1.9; return abs(c[0] - x) + abs(y - y0) + abs(to[2] - c[2]) + abs(to[0] - x) + abs(to[1] - y)
def lamps(room):
    o = []
    for a, b in {(tuple(a.round(3)), tuple(b.round(3))) for a, b in boxes(room, {"LED-Gn"})["LED-Gn"] if (b - a)[0] > .3 and (b - a)[2] > .3}:
        o.append({"at": [(a[0] + b[0]) / 2, a[1], (w2("feed_z")["near"] if a[2] < 0 else w2("feed_z")["far"]) if abs(a[2]) < 6.5 else (a[2] + b[2]) / 2], "m2": (b[0] - a[0]) * (b[2] - a[2]), "x": (a[0] + b[0]) / 2})
    return o
def key(l, c):
    x, y, z = l["at"]; h = round(y, 0); side = "R" if x > 0 else "L"; row = "mid" if abs(x) < 1.69 and abs(z) < 6.5 else "end" if abs(z) > 6.5 else "out"; half = "near" if z < 0 else "far"
    return (side, row, half, round(x, 2), h) if c == "L1" else (side, row, half, h) if c == "L2" else (side, row, half)
def room(r, way, circ, thin=0, moved=None):
    C = []; L = lamps(r); m2 = sum(l["m2"] for l in L); kW = v("lamps")["peak_kW"][r]; g = {}
    for l in L: g.setdefault(key(l, circ), []).append(l)
    for k, q in sorted(g.items(), key=str):
        side = k[0]; tray = side + ("O" if k[1] == "mid" else "W"); n = sum(l["m2"] for l in q) / m2; d = max(1.2 * along(way, tray, l["at"], "A") for l in q); own = sum(abs(q[0]["at"][1] - l["at"][1]) for l in q)
        C.append({"what": "LED " + " ".join(map(str, k)), "tray": tray, "section": "N", "kW": n * kW, "L": d + own / 2, "dark": n})
    P = copy.deepcopy(A["place"]); [P[k].update(tray=t) for k, t in w2("tray_of").items()]; h = v("harvest_kW"); sm = v("small_kW")
    pw = {"FN-Gn-A": v("fan_kW")[r], "FN-Gn-B": v("fan_kW")[r], "P-CW-Gn-A": v("pump_cw_kW")[r], "P-CW-Gn-B": v("pump_cw_kW")[r], "P-NS-Gn-A": v("pump_ns_kW")[r], "P-NS-Gn-B": v("pump_ns_kW")[r], "HTT-Gn": sm["HTT-Gn"], "P-CD-Gn": sm["P-CD-Gn"], "UV-CD-Gn": w2("uv_kW")["UV-CD-Gn"], "P-DOS-Gn": sm["P-DOS-Gn"], "P-TM-Gn": w2("uv_kW")["P-TM-Gn"], "UV-TM-Gn": w2("uv_kW")["UV-TM-Gn"], "FN-TC-Gn": sm["FN-TC-Gn"], "PNL-HV-Gn": h["PNL-HV-Gn"], "CTL-HV-Gn": h["CTL-HV-Gn"]}
    for k, kw in pw.items():
        t = (moved or {}).get(k, P[k]["tray"]); s = P[k]["section"]; cab = "B" if s in ("B", "OR-B") else "A"; C.append({"what": k, "tray": t, "section": s, "kW": kw, "L": 1.2 * along(way, t, P[k]["at"], cab)})
    for n in range(v("heater_kW")["stages"]): C.append({"what": f"HTR-Gn stage {n+1}", "tray": P["HTR-Gn"]["tray"], "section": "OR-A", "kW": v("heater_kW")["total"] / 3, "L": 1.2 * along(way, P["HTR-Gn"]["tray"], P["HTR-Gn"]["at"], "A")})
    for c in C:
        c["A"], c["breaker"], c["AWG"], c["drop"] = size(c["kW"], c["L"], thin=thin if c["what"].startswith("LED") else 0, duty=A3["lamp_duty"]["v"] if c["what"].startswith("LED") else 1.0)
    S = []
    for k, q in P.items():
        if q["tray"] in ("RO", "LO", "RU", "LU") and "section" not in q: S.append({"what": k, "tray": q["tray"], "L": 1.2 * along(way, q["tray"], q["at"], "B" if q["tray"][0] == "L" else "A")})
    hv = 0
    for k, q in P.items():
        if q["tray"] == "HV":
            for a in (q["at"] if isinstance(q["at"][0], list) else [q["at"]]): hv += 1.2 * (abs(a[0] - HV[0]) + abs(a[1] - 2.0) + .7 + abs(a[2] - HV[2])) * (2 if k.split("-")[0] in ("GHR", "TSD", "PCK", "WSH", "RSD", "TEL") else 1)
    for c in C: c["kg"] = c["L"] * 2 * v("copper_g_m")[c["AWG"]] * v("insul_factor") / 1000 if c["AWG"] else None
    sig = sum(s["L"] for s in S); kg = {"power": sum(c["kg"] for c in C if c["kg"]), "signal": sig * v("signal_cable")["g_m"] / 1000, "harvest cell": hv * w2("harvest_wire_kg_m")}
    phys = {}   # trays that are one and the same in this way
    for t in ("RO", "LO", "RU", "LU", "RW", "LW"): phys.setdefault(WAY[way][t], []).append(t)
    T = {}
    for xy, ts in phys.items():
        cc = [c for c in C if c["tray"] in ts]; ss = [s for s in S if s["tray"] in ts]
        if not cc and not ss: continue
        f = sum(PI4 * (v("cable_od_mm")[c["AWG"]] / 10) ** 2 for c in cc if c["AWG"]) ; fs = len(ss) * PI4 * .25; need = (f + fs) / (1 - v("tray_free")); w = next((w for w, a in v("tray_fill_cm2").items() if a >= need), None); zs = [P[x["what"]]["at"][2] if x["what"] in P and not isinstance(P[x["what"]]["at"], str) else 6.2 for x in cc + ss]; ln = min(14.0, max(zs) + 7.5)
        T["+".join(ts)] = {"power_cables": len(cc), "signal_cables": len(ss), "cm2": round(f + fs, 1), "width_mm": w, "m": round(ln, 1), "kg": round(ln * w2("tray_extra") * v("tray_kg_m")[w], 1) if w else None, "sections": sorted({c["section"] for c in cc})}
    kg["trays"] = sum(t["kg"] or 0 for t in T.values()); pr = {tuple(x) for x in v("pairs")}; tr = {c["what"]: WAY[way][c["tray"]] for c in C}; st = {s["what"]: WAY[way][s["tray"]] for s in S}; lost = sum(2 * c["L"] * v("ohm_km")[c["AWG"]] / 1000 * c["A"] ** 2 for c in C if c["AWG"])
    sec = {}
    for c in C: sec.setdefault(WAY[way][c["tray"]], set()).add(c["section"])
    R = {"R2_size": all(c["AWG"] and c["drop"] <= 3 and v("copper_75C_A")[c["AWG"]] * v("air_factor") >= c["breaker"] for c in C), "R3_fill": all(t["width_mm"] for t in T.values()), "R4_halves": all(not {"A", "B"} <= s for s in sec.values()), "R4_votes": all(len({st[t] for t in q}) == 3 for q in v("votes")), "R6_dark": max(c.get("dark", 0) for c in C) <= v("dark_share") + 1e-9}
    return {"rules": R, "pass": all(R.values()), "kg": {k: round(x, 1) for k, x in kg.items()}, "kg_total": round(sum(kg.values()), 1), "pieces": len(C) + len(S), "darkest": round(max(c.get("dark", 0) for c in C), 3), "worst_drop": max(((round(c["drop"], 2), c["what"], c["AWG"]) for c in C if c["AWG"])), "loss_W_all_on": round(lost), "loss_W_lamps": round(sum(2 * c["L"] * v("ohm_km")[c["AWG"]] / 1000 * c["A"] ** 2 for c in C if c["AWG"] and c["what"].startswith("LED"))), "trays": T, "circuits": [{k: (round(x, 3) if isinstance(x, float) else x) for k, x in c.items()} for c in C], "signals": [{k: (round(x, 2) if isinstance(x, float) else x) for k, x in s.items()} for s in S]}
if __name__ == "__main__":
    P = json.load(open("parts.json")); want = {k for k in P if k not in A["other_places"] and k not in A["power_free_heater_own"]}; have = set(A["place"]); o = {"_about": "E-561. AI safety gate not yet passed; human review required (DR-25).", "R1_complete": {"on the sheets": len(want), "without a way": sorted(want - have), "decoy noticed": bool(want - (have - {"AT-Gn-112"}))}, "control_D412": control(), "options": {}}
    for w in "OUW":
        for c in ("L1", "L2", "L3"): o["options"][w + c] = {r: room(r, w, c) for r in ("G1", "G2", "G3", "G4")}
    o["planted"] = {"section B in tray A": not room("G4", "O", "L2", moved={"FN-Gn-B": "RO"})["rules"]["R4_halves"], "lamp cable two sizes too thin": not room("G4", "O", "L2", thin=2)["rules"]["R2_size"]}
    json.dump(o, open(sys.argv[1], "w"), indent=1, default=lambda x: x.item()); print(o["R1_complete"]); print(o["control_D412"]); print(o["planted"])
    for k, x in o["options"].items(): print(k, {r: (y["pass"], y["kg_total"], y["pieces"], y["worst_drop"]) for r, y in x.items()}, [n for n, b in x["G4"]["rules"].items() if not b])
    for k in ("OL1", "OL2"):
        y = o["options"][k]["G4"]; print(k, y["kg"], y["loss_W_all_on"], y["trays"], y["darkest"])
