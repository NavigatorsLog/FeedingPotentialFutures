"""E-521: one growth room in one model: air heat, water vapour, leaves, tray water, two coolant half loops, CO2. Usage: python3 room_E521.py OUT.json [quick]
AI safety gate not yet passed; human review required (DR-25). A lumped model: one air state for the whole room."""
import json, math, sys, itertools
T_ = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485/tables/"; J = lambda n: json.load(open(T_ + n + ".json"))
I, S, L62, W95, K5 = J("E188_in"), J("E188"), J("e062")["partA"]["modules"], J("E195")["fluids"]["W"]["by_module"], J("E188")["K5"]; G = ("G1", "G2", "G3", "G4")
P, EPS, CP, LV, R = 56.5, .61342, 1.0, 2450., .28311
ps = lambda t: .61121 * math.exp((18.678 - t / 234.5) * (t / (257.14 + t))); wsat = lambda t: EPS * ps(t) / (P - ps(t)); hum = lambda t, rh: EPS * rh * ps(t) / (P - rh * ps(t)); rel = lambda t, w: w * P / (EPS + w) / ps(t); h_ = lambda t, w: CP * t + w * (LV + 1.86 * t)
BASE = dict(lai=4., alpha=.85, water=11., lag=600., shape="curved", heat="design")
class Room:
    def __init__(s, g, **o):
        o = {**BASE, **o}; s.o = o; s.g = g; r = S["options"][S["recommend"]]["rooms"][g]; s.r = r; s.A = I["lit_area_m2"][g]; s.L0 = I["light_peak_kW"][g]; s.V = I["room_free_m3"]; s.m = r["day"]["m_kg_s"]; s.mn = r["night"]["V_m3_s"] * (P - .75 * ps(20)) / (R * 293.15)
        s.Qo = r["allowance_kW"] if o["heat"] == "design" else r["running_kW"]; s.shed = L62[g]["nonlight_target"]; s.half = I["heat_peak_kW"][g] / 2; s.M = s.V * (P - .7 * ps(23)) / (R * 296.15)
        s.cap = .3; s.w0 = r["day"]["water_kg_s"]; s.wn = I["transp_kg_d"][g] / (16 + .1 * 8) / 3600 * .1; s.Hl = .67 * .012 * 2 * o["lai"] * s.A                      # leaf to air, kW/K, both sides of the leaf at 0.012 m/s
        W = hum(23, .7); rad = o["alpha"] * (1 - s.cap) * s.L0; tl = 23 + (rad - LV * s.w0) / s.Hl; s.gd = s.w0 / (wsat(tl) - W); Wn = hum(20, .75); tn = 20 - LV * s.wn / s.Hl; s.gn = s.wn / max(1e-5, wsat(tn) - Wn)
        s.qc = r["day"]["coil_kW"] / 2; s.Cw = o["water"] * s.A * 4.19; s.Hw = .008 * 2 * s.A; s.Cs = 645.; s.Hs = 3.; s.co2up = K5[g]["peak_kg_d"] / 86400; s.co2cap = K5[g]["cap_kg_d"] / 86400
    def open_(s, x): return min(1., x) if s.o["shape"] == "linear" else 1.2 * x / (x + .2)                                       # how far the leaf pores open with light
    def coil(s, t, w, u, m, plate):
        """one coil half: air leaves saturated or dry at the surface temperature (E-188). Coolant: 4 K approach at 1.2 x half peak, 5 K to the surface at half peak, valve open u"""
        if u <= 1e-3 or m <= 0: return 0., 0., t
        def f(ts): d = max(0., w - wsat(ts)); q = m * ((CP + 1.86 * w) * (t - ts) + LV * d); return q, d, 4 + 4 * (q + plate) / (1.2 * s.half) + 5 * q / s.qc / u - ts
        a, b = 2., t
        if f(b)[2] > 0: return 0., 0., t
        for _ in range(28):
            c = (a + b) / 2
            if f(c)[2] > 0: a = c
            else: b = c
        q, d, _ = f((a + b) / 2); return q, m * d, (a + b) / 2
    def run(s, plan, hours, dt=1., rec=30, start="day"):
        """plan(t, state) -> dict(light=share of peak, other=kW, loops=(1 or 0, 1 or 0), fan=(share, share), co2=kg/s, plates=share of light on live plates)"""
        t, w = (23., hum(23, .7)) if start == "day" else (20., hum(20, .75)); tw = ts = t; op = s.open_(1. if start == "day" else 0.); c = 1200e-6; u = .6; ig = .6; out = []; n = int(hours * 3600 / dt); E = [0., 0., 0.]; u_ = 0.
        for k in range(n + 1):
            p = plan(k * dt, dict(T=t, RH=rel(t, w), c=c)); L = p["light"] * s.L0; plate = s.cap * L; rad = (1 - s.cap) * L; op += (s.open_(p["light"]) - op) * dt / s.o["lag"] if s.o["lag"] else 0.; op = s.open_(p["light"]) if not s.o["lag"] else op
            gv = s.gn + (s.gd - s.gn) * op; absb = s.o["alpha"] * rad; lo, hi = t - 15, t + 20
            for _ in range(24):
                x = (lo + hi) / 2
                if absb - s.Hl * (x - t) - LV * gv * max(0., wsat(x) - w) > 0: lo = x
                else: hi = x
            tl = (lo + hi) / 2; ev = gv * max(0., wsat(tl) - w); live = [i for i in (0, 1) if p["loops"][i]]; q = cd = 0.
            for i in live: a = s.coil(t, w, u, s.m / 2 * p["fan"][i], plate / len(live)); q += a[0]; cd += a[1]
            sens = (1 - s.o["alpha"]) * rad + p["other"] + s.Hl * (tl - t) - (q - LV * cd) - s.Hw * (t - tw) - s.Hs * (t - ts)
            if k % rec == 0: out.append([round(k * dt / 60, 2), round(t, 3), round(100 * rel(t, w), 2), round(q, 2), round(ev * 1000, 3), round(cd * 1000, 3), round(c * 1e6), round(u, 3), round(tl, 2)])
            dT = sens / (s.M * (CP + 1.86 * w)); t += dT * dt; w += (ev - cd) / s.M * dt; tw += s.Hw * (t - tw) / s.Cw * dt; ts += s.Hs * (t - ts) / s.Cs * dt
            up = s.co2up * min(1., p["light"]) if p["light"] > 0 else -.1 * s.co2up; nair = P * s.V / (.0083145 * (t + 273.15)); c += (p["co2"] - up) / .04401 / nair * dt
            set_ = p.get("set", 23.); e = t - set_; ig = min(1., max(.02, ig + e * dt / 300 * .15)); u = min(1., max(.0, ig + .15 * e)); E[0] += (ev - cd) * dt; E[1] += q * dt; E[2] += (rad + p["other"]) * dt
        s.bal = dict(vapour_kg=round(E[0] - (w - (hum(23, .7) if start == "day" else hum(20, .75))) * s.M, 6)); return out
def day(s, **k): return dict(dict(light=1., other=s.Qo, loops=(1, 1), fan=(1, 1), co2=s.co2up), **k)
def heater(x): return 12.5 * min(1., max(0., (x["RH"] * 100 - 74) / 4))                                                    # A1: HTR-Gn, on from 74% to full at 78%
def last(o, n=20): return [round(sum(r[i] for r in o[-n:]) / n, 3) for i in range(len(o[0]))]
def main():
    quick = len(sys.argv) > 2; res = dict(controls={}, rooms={}); sweeps = [{}] if quick else [{}] + [dict(lai=2.), dict(lai=6.), dict(alpha=.7), dict(alpha=1.), dict(water=5.), dict(lag=0.), dict(lag=1200.), dict(shape="linear"), dict(heat="running")]
    for g in G:
        s = Room(g); o = s.run(lambda t, x: day(s), 3); f = last(o); n = Room(g); nf = n.mn / n.m; on = n.run(lambda t, x: dict(light=0., other=n.Qo, loops=(1, 1), fan=(nf, nf), co2=0., set=20.), 3, start="night"); fn = last(on); hot = Room(g); oh = hot.run(lambda t, x: day(hot, loops=(0, 0)), .02, dt=.25, rec=4)
        hand = ((1 - hot.cap) * hot.L0 + hot.Qo - LV * hot.w0) / (hot.M * (CP + 1.86 * hum(23, .7))); rate = (oh[2][1] - oh[0][1]) / 2.
        nr = Room(g, heat="running"); nr_o = last(nr.run(lambda t, x: dict(light=0., other=nr.Qo, loops=(1, 1), fan=(nf, nf), co2=0., set=20.), 3, start="night")); s4 = Room(g); s4.co2up = 0.; o4 = s4.run(lambda t, x: day(s4, co2=s4.co2cap), 8, dt=2.); h4 = next((r[0] / 60 for r in o4 if r[6] >= 7078), None)
        res["controls"][g] = dict(night_running_T=nr_o[1], night_running_RH=nr_o[2], night_running_water_g_s=nr_o[4], C4_h=round(h4, 2) if h4 else None, C4_sheet_h=round(K5[g]["hours_to_limit"], 2), day_T=f[1], day_RH=f[2], day_coil_kW=f[3], sheet_coil_kW=round(s.r["day"]["coil_kW"], 1), day_water_g_s=f[4], sheet_water_g_s=round(1000 * s.w0, 2), valve=f[7], night_T=fn[1], night_RH=fn[2], night_water_g_s=fn[4], sheet_night_g_s=round(1000 * s.wn, 2), vapour_balance_kg=s.bal["vapour_kg"], no_cooling_K_per_s=round(rate, 4), by_hand=round(hand, 4))
        R_ = res["rooms"][g] = {}
        for sw in sweeps:
            nm = ",".join(f"{a}={b}" for a, b in sw.items()) or "middle"; q = {}
            def scen(fn, h, **k): s = Room(g, **sw); return s, s.run(fn(s), h, **k)
            peak = lambda o, i: round(max(r[i] for r in o), 2); at = lambda o, v: next((r[0] for r in o if r[1] >= v), None)
            s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 1), light=0. if t > 10 else 1., other=s.shed if t > 10 else s.Qo, co2=0. if t > 10 else s.co2up), 2, dt=.5, rec=20); q["J1 trip works"] = dict(T_max=peak(o, 1), RH_max=peak(o, 2), T_min=round(min(r[1] for r in o), 2), end=last(o)[1:4])
            s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 1), light=0. if t > 10 else 1., other=s.shed + heater(x) if t > 10 else s.Qo, co2=0. if t > 10 else s.co2up), 2, dt=.5, rec=20); q["J1 with the heater"] = dict(T_max=peak(o, 1), RH_max=peak(o, 2), T_min=round(min(r[1] for r in o), 2), end=last(o)[1:4])
            s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 1), light=(1. if t <= 10 else 0. if t < 900 else .5), other=(s.Qo if t <= 10 else s.shed + heater(x)), co2=0. if 10 < t < 900 else s.co2up / (1 if t <= 10 else 2)), 3, dt=.5, rec=20); z = [r for r in o if r[0] > 15]; q["J3 half light, shed, heater"] = dict(T_max=peak(z, 1), RH_max=peak(z, 2), end=last(o)[1:4], valve=last(o)[7], heater_kW=round(heater(dict(RH=last(o)[2] / 100)), 1))
            st = {}
            def cut(s):
                def f(t, x):
                    if x["T"] >= 27.5: st["cut"] = st.get("cut", t)
                    off = "cut" in st; return day(s, loops=(0, 1), light=0. if off else 1., other=s.shed if off else s.Qo, co2=0. if off else s.co2up)
                return f
            st.clear(); s, o = scen(cut, 2, dt=.5, rec=10); q["J4 trip fails"] = dict(T_max=peak(o, 1), RH_max=peak(o, 2), min_to_alarm_24_5=at(o, 24.5), min_to_26_5=at(o, 26.5), min_to_27_5=at(o, 27.5), end=last(o)[1:4])
            for sh, oth in (("shed", "shed"), ("no shed", "all")):
                s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 1), light=(1. if t <= 10 else 0. if t < 900 else .5), other=(s.Qo if t <= 10 or oth == "all" else s.shed), co2=0. if 10 < t < 900 else s.co2up / (1 if t <= 10 else 2)), 3, dt=.5, rec=20); z = [r for r in o if r[0] > 15]; q[f"J3 half light, {sh}"] = dict(T_max=peak(z, 1), RH_max=peak(z, 2), end=last(o)[1:4], valve=last(o)[7])
            lo, hi = 0., 1.
            for _ in range(5):
                m = (lo + hi) / 2; s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 1), light=m, other=s.shed + heater(x)), 2, dt=1.); e = last(o); (lo, hi) = (m, hi) if e[1] <= 24.0 and e[2] <= 80 else (lo, m)
            q["most light one loop could cool, shed"] = round(lo, 2)
            s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 1), light=0., other=s.Qo), 2); q["lights off only"] = dict(T_max=peak(o, 1), end=last(o)[1:4])
            s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 1), light=0., other=s.shed, co2=s.co2cap), 4, dt=2.); lim = 7078; q["J5 CO2 valve stuck at its cap, h to crew limit"] = next((round(r[0] / 60, 2) for r in o if r[6] >= lim), None)
            s, o = scen(lambda s: lambda t, x: day(s, loops=(0, 0), light=1.), .1, dt=.5, rec=2); q["decoy: both loops lost, no trip, min to 27"] = at(o, 27.)
            R_[nm] = q
    json.dump(res, open(sys.argv[1], "w"), indent=1)
if __name__ == "__main__": main()
