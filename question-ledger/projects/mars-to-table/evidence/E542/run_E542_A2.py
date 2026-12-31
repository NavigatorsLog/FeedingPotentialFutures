"""E-542: thresher, dryer and root store with one part broken at a time. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, itertools, sys
H = os.path.dirname(os.path.abspath(__file__)); D = json.load(open(H + "/inputs_E542.json")); OUT = sys.argv[1] if len(sys.argv) > 1 else "results_E542_A2.json"
v = lambda a, b: D[a][b]["v"]; O = {"experiment": "E-542"}
# ---------- burn sums
import cantera as ct
def peak(o2, p0, T0, g_m3):
    gas = ct.Solution("gri30.yaml"); n = p0 / (8.314 * T0); m = g_m3 / 162.14            # mol a m3 of air; mol a m3 of C6H10O5
    gas.TPX = T0, p0, {"O2": o2, "N2": 1 - o2}; U_air = n * (gas.enthalpy_mole / 1000 - 8.314 * T0); U = U_air + m * v("burn", "cellulose_hf_kJ_mol") * 1000
    el = {"C": 6 * m, "H": 10 * m, "O": 5 * m + 2 * n * o2, "N": 2 * n * (1 - o2)}; mass = 12.011 * el["C"] + 1.008 * el["H"] + 15.999 * el["O"] + 14.007 * el["N"]   # g
    X = {"CO": el["C"], "H2": el["H"] / 2, "O2": max(el["O"] - el["C"], 1e-9) / 2, "N2": el["N"] / 2}; lo, hi = 400.0, 4500.0; u = U / (mass / 1000); rho = mass / 1000
    for _ in range(50):                                                                       # the temperature at which the burnt gas holds the energy of the start
        mid = (lo + hi) / 2; gas.TDX = mid, rho, X; gas.equilibrate("TV", rtol=1e-7)
        if gas.int_energy_mass > u: hi = mid
        else: lo = mid
    return gas.P, gas.T
o2, p0 = v("air", "o2"), v("air", "kPa") * 1000
def top(o, p): return max((peak(o, p, 293, g)[0], g) for g in range(100, 1601, 50))
ctrl = top(0.21, 101325); ours = top(o2, p0); full = [x + 1.013 for x in v("burn", "measured_bar")]
box, lim = v("dust", "box_m3"), v("dust", "limit_g_m3"); day = v("dust", "day_g") / box
O["burn"] = {"control_bar_abs": ctrl[0] / 1e5, "measured_bar_abs": [min(full), max(full)], "control_ok": 0.75 * min(full) <= ctrl[0] / 1e5 <= 1.25 * max(full), "ours_full_bar_abs": ours[0] / 1e5, "ours_at_g_m3": ours[1], "ours_day_dust_bar_abs": peak(o2, p0, 293, day)[0] / 1e5, "ours_at_limit_rise_bar": (peak(o2, p0, 293, lim)[0] - p0) / 1e5, "note": "all dust burnt, no heat lost: an upper end"}
# ---------- thresher
rate = max(v("dust", "rate_kg_h")) * max(v("dust", "share")) * 1000 / 3600; Q = v("dust", "flow_m3_h") / 3600; O["steady_g_m3"] = rate / Q
ALL = ["flow switch", "second air proof", "contactor", "second contactor", "bearing switch", "magnet", "lid switch", "second latch", "smoke order", "no-restart relay", "brake", "feed chute", "foot pedal", "inner guard"]
DES = {"T0 drum as drawn": dict(speed=max(v("speed", "drum_m_s")), metal=True, one_motor=False, hand=False, has=["flow switch", "contactor"], stop=max(v("stop", "drum_s"))),
 "T1 drum, every safeguard": dict(speed=max(v("speed", "drum_m_s")), metal=True, one_motor=False, hand=False, has=list(ALL), stop=max(v("stop", "drum_s"))),
 "T2 rubber belts, one motor": dict(speed=max(v("speed", "belts_m_s")), metal=False, one_motor=True, hand=False, has=["flow switch", "contactor", "bearing switch", "magnet", "lid switch", "second latch", "smoke order", "no-restart relay", "feed chute", "second contactor", "foot pedal", "inner guard"], stop=v("stop", "belts_s")),
 "T3 rubber belts, hand crank": dict(speed=max(v("speed", "belts_m_s")), metal=False, one_motor=False, hand=True, has=["flow switch", "contactor", "bearing switch", "magnet", "lid switch", "second latch", "smoke order", "no-restart relay", "feed chute", "foot pedal", "inner guard"], stop=v("stop", "belts_s")),
 "T9 decoy: steel rollers, lamp only": dict(speed=5.0, metal=True, one_motor=True, hand=False, has=["contactor", "lid switch", "second latch", "smoke order", "no-restart relay", "feed chute"], stop=v("stop", "belts_s"))}
EV = ["none", "fan stops", "filter clogs", "stone goes in", "bearing runs hot", "lid opened", "smoke", "power back", "runs with nobody", "big handful"]
def sim(d, ev, broken):
    ok = lambda a: a in d["has"] and a not in broken
    dt, t0 = 0.05, 5.0; powered = True; speed = 1.0; air = 1.0; c = rate / Q; bad = []; temp = 40.0; cut_t = None; lid_open_t = None; nip = None; cmax = c
    smoke_t = t0 if ev == "smoke" else None; hot = 0.0; stone = ev == "stone goes in" and not ok("magnet")
    power_gone = False
    for i in range(int(180 / dt)):
        t = i * dt
        if ev == "fan stops" and t >= t0: air = max(0.0, air - dt / v("stop", "fan_dies_s"))
        elif ev == "filter clogs" and t >= t0: air = max(0.1, air - dt / 60)
        elif d["one_motor"] or not d["hand"]: air = min(1.0, max(0.0, speed)) if d["one_motor"] else air
        # orders
        want_off = False
        if ok("flow switch") and air < 0.8:
            low = locals().get("low", None); low = t if low is None else low
            if t - low >= v("stop", "flow_delay_s"): want_off = True
        if ok("second air proof") and air < 0.8:
            lowb = locals().get("lowb", None); lowb = t if lowb is None else lowb
            if t - lowb >= v("stop", "flow_delay_s"): want_off = True
        if ev == "bearing runs hot" and t >= t0: temp += dt * 2.0 * (speed > 0.05)      # 2 degC a second while it turns
        if ok("bearing switch") and temp > v("bearing", "surface_ok_C") - 15: want_off = True
        if ev == "lid opened" and t >= t0:
            lid_open_t = t0 + (v("stop", "second_latch_s") if ok("second latch") else 0.0)
            if ok("lid switch"): want_off = True                                         # the first latch cuts the power
        if ev == "smoke" and (t >= t0 and ok("smoke order") or t >= t0 + v("stop", "leave_s") and ok("foot pedal")): want_off = True
        crew_there = ev not in ("runs with nobody",)
        if ev == "runs with nobody" and (ok("no-restart relay") or ok("foot pedal")): want_off = True
        if ev == "power back":
            if t0 <= t < t0 + 20: powered = False; power_gone = True
            elif power_gone and t >= t0 + 20: powered = not (ok("no-restart relay") or ok("foot pedal"))
        path = ok("contactor") or ok("second contactor")                                  # a broken contactor stays shut
        if want_off and path and ev != "power back": powered = False
        if d["hand"]: powered_belt = crew_there and not (ev in ("fan stops", "filter clogs", "smoke", "bearing runs hot", "lid opened") and t > t0 + 10 and ok("flow switch"))
        run = powered_belt if d["hand"] else powered
        stop = min(d["stop"], v("stop", "drum_brake_s")) if ok("brake") else d["stop"]
        speed = min(1.0, speed + dt / 1.0) if run else max(0.0, speed - dt / stop)
        feeding = speed > 0.3 and ev not in ("runs with nobody",)
        c += dt * ((rate if feeding else 0) - Q * air * c) / box; cmax = max(cmax, c)
        # what can light it
        spark = d["metal"] and speed * d["speed"] > v("speed", "spark_m_s") or (stone and speed * d["speed"] > v("speed", "spark_m_s")); hots = temp > v("bearing", "surface_ok_C")
        if c > lim and (spark or hots): bad.append("dust and a spark" if spark else "dust and a hot part")
        if ev == "lid opened" and lid_open_t is not None and t >= lid_open_t + v("stop", "lid_to_belts_m") / v("stop", "hand_m_s") and speed > 0.02 and not ok("inner guard"): bad.append("hand can reach moving parts")
        if ev == "smoke" and t >= t0 + 30 and powered: bad.append("power on in smoke")
        if ev == "power back" and power_gone and t > t0 + 21 and powered and not d["hand"]: bad.append("starts by itself")
        if ev == "runs with nobody" and t > t0 + 5 and speed > 0.05: bad.append("runs with nobody there")
    if not ok("feed chute") and v("stop", "chute_m"): bad.append("arm fits through the feed")
    if ok("feed chute") and v("stop", "chute_m") < v("stop", "arm_reach_m"): bad.append("arm fits through the feed")
    return sorted(set(bad)), cmax
slug = v("dust", "handful_kg") * max(v("dust", "share")) * 1000 / v("dust", "drum_m3"); O["handful_g_m3"] = slug
O["thresher"] = {}
for d in DES.values(): d["has"] = d["has"] + ([] if "feed chute" in d["has"] else ["feed chute"])   # A2: every design gets it
for n, d in DES.items():
    a1 = not (slug > lim and d["metal"] and d["speed"] > v("speed", "spark_m_s"))
    one, two, seen = [], [], 0
    for ev in EV:
        for br in [()] + [(a,) for a in d["has"] if a != "feed chute"]:          # A2: the chute is part of the welded frame
            r, cm = sim(d, ev, br); seen += 1
            if r: (one if not br else two).append([ev, br[0] if br else "nothing", r])
    kg_h = v("work", "crank_kg_h") if d["hand"] else v("work", "motor_kg_h"); mins = sorted(v("work", "crop_kg_d") / x * 60 for x in kg_h)
    O["thresher"][n] = {"A1": a1, "cases": seen, "bad_with_nothing_broken": one, "bad_with_one_broken": two, "A2": not one and not two, "minutes_a_day": mins, "A3": mins[1] <= v("work", "max_min_d"), "parts": len(d["has"])}
    x = O["thresher"][n]; x["passes"] = x["A1"] and x["A2"] and x["A3"]
ok = [n for n in O["thresher"] if O["thresher"][n]["passes"]]; O["thresher_pick"] = min(ok, key=lambda n: (O["thresher"][n]["minutes_a_day"][1], O["thresher"][n]["parts"])) if ok else None
# ---------- dryer
w, dep, hh = v("dryer", "w_d_h_m"); S = 2 * (w * dep + w * hh + dep * hh); Ta = max(v("air", "room_C")); P = v("dryer", "heater_kW") * 1000
YD = {"Y0 rods, thermostat": ("rod", ["thermostat"]), "Y1 rods, cut-out, fan proven": ("rod", ["thermostat", "cut-out", "fan proof", "smoke order", "second smoke contactor"]), "Y2 flat plates, cut-out": ("plate", ["thermostat", "cut-out", "smoke order", "second smoke contactor"]), "Y3 self-limiting, cut-out": ("ptc", ["thermostat", "cut-out", "smoke order", "second smoke contactor"])}
def dry(kind, has, ev, br):
    ok = lambda a: a in has and a not in br; fan = ev != "fan stops"; best = {"surface": 0, "crop": 0, "smoke_on": False}
    for U in v("dryer", "U_W_m2K"):
        on = ev in ("thermostat stuck on",) or True      # the crop still asks for heat at the start
        area = v("dryer", "area_plate_m2") if kind == "plate" else v("dryer", "area_rod_m2"); h = v("dryer", "h_fan") if fan else v("dryer", "h_still"); C = 60 * 500.0; Tair = float(Ta); surf = Tair
        for k in range(int(12 * 3600 / 10)):
            stuck = ev == "thermostat stuck on" or not ok("thermostat"); call = stuck or Tair < v("dryer", "crop_C"); p = P if call else 0.0
            if ok("cut-out") and Tair > v("dryer", "cutout_C"): on = False
            if ok("fan proof") and not fan and k * 10 > 10: on = False
            if ev == "smoke" and k * 10 >= 10 and (ok("smoke order") or ok("second smoke contactor")): on = False
            if ev == "power back" and k == 60: on = on
            p = p if on else 0.0
            if kind == "ptc": surf = min(Tair + p / (h * area), v("dryer", "ptc_C")); p = min(p, h * area * 8 * (surf - Tair)) if p else 0.0      # fins: eight times the bare face
            else: surf = Tair + p / (h * area)
            Tair += 10 * (p - U * S * (Tair - Ta)) / C; best["surface"] = max(best["surface"], surf); best["crop"] = max(best["crop"], Tair)
            if ev == "smoke" and k * 10 > 30 and on: best["smoke_on"] = True
    return best
O["dryer"] = {}
for n, (kind, has) in YD.items():
    worst = {"surface": 0, "crop": 0}; b1, b2 = [], []
    for ev in ("thermostat stuck on", "fan stops", "power back", "smoke"):
        for br in [()] + [(a,) for a in has]:
            r = dry(kind, has, ev, br)
            if r["surface"] > v("dryer", "surface_ok_C"): b1.append([ev, br[0] if br else "nothing", round(r["surface"])])
            if ev == "smoke" and r["smoke_on"]: b2.append([ev, br[0] if br else "nothing"])
            for k in worst: worst[k] = max(worst[k], r[k])
    O["dryer"][n] = {"B1_bad": b1, "B2_bad": b2, "worst_surface_C": worst["surface"], "worst_crop_C": worst["crop"], "parts": len(has), "passes": not b1 and not b2}
ok = [n for n in O["dryer"] if O["dryer"][n]["passes"]]; O["dryer_pick"] = min(ok, key=lambda n: O["dryer"][n]["parts"]) if ok else None; O["dryer_ties"] = ok
# ---------- root store
a, b, c_ = v("root", "box_m"); UA = 2 * (a * b + a * c_ + b * c_) * v("root", "k") / v("root", "wall_m"); O["root"] = {"UA_W_K": UA}
def hours(m, T0, T1, W):       # time from T0 to T1 with cooling W on, room at hot end or cold end
    C = m * v("root", "cp") * 1000; T, t = T0, 0.0; Troom = max(v("air", "room_C")) if W == 0 else min(v("air", "room_C"))
    while (T < T1 if T1 > T0 else T > T1) and t < 240 * 3600: T += 60 * (UA * (Troom - T) - W) / C; t += 60
    return t / 3600
for n, (has, W0) in {"R0 thermostat": ([], "cool_W"), "R1 second switch, one thermometer": (["second switch", "thermometer A"], "cool_W"), "R2 second switch, two thermometers, small cooler": (["second switch", "thermometer A", "thermometer B"], "cool_small_W")}.items():
    rows, okc = [], True
    for m in v("root", "kg"):
        for ev, W, edge in (("cooling stuck on", v("root", W0), v("root", "low_C")), ("cooling dead or power gone", 0, v("root", "high_C"))):
            for br in [None] + has:
                T = v("root", "set_C"); total = hours(m, T, edge, W); at = hours(m, T, v("root", "alarm_C")[0 if W else 1], W) if any(a.startswith("thermometer") and a != br for a in has) else None
                saved = bool(W) and "second switch" in has and br != "second switch"; lead = 999 if saved else (total - at if at is not None else 0); rows.append([m, ev, br or "nothing", round(total, 1), "cooling cut" if saved else round(lead, 1)]); okc &= lead >= 1
    O["root"][n] = {"cases": rows, "C1": bool(okc)}
json.dump(O, open(H + "/" + OUT, "w"), indent=1)
print(json.dumps({k: O[k] for k in ("burn", "steady_g_m3", "handful_g_m3", "thresher_pick", "dryer_pick", "dryer_ties")}, indent=0))
for n, x in O["thresher"].items(): print(n, "A1", x["A1"], "A2", x["A2"], "A3", x["A3"], [round(m) for m in x["minutes_a_day"]], "bad", len(x["bad_with_nothing_broken"]), len(x["bad_with_one_broken"]), x["bad_with_nothing_broken"][:4], x["bad_with_one_broken"][:6])
for n, x in O["dryer"].items(): print(n, x["passes"], round(x["worst_surface_C"]), round(x["worst_crop_C"]), x["B1_bad"][:5], x["B2_bad"])
for n in O["root"]:
    if n[0] == "R": print(n, O["root"][n])
