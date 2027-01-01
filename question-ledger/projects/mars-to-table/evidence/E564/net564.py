"""E-564 rules 4, 5 and 6 on the pipes as they lie: flow in every piece, loss on the way to every lamp, water in every half loop. python3 net564.py OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import json, math, sys, collections, numpy as np
import importlib.util
def load(n, p): s = importlib.util.spec_from_file_location(n, p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
FR = load("frame564", "frame564.py"); sys.argv = ["heat564_A4.py", "inputs_E564_A4.json", "/tmp/_h.json"]; H = load("heat", "heat564_A4.py"); V = H.V
CW = dict(A=[[[.75, .37, 7.21], [.75, -.275, 7.21], [2.33, -.275, 7.21], [2.33, -.275, .34], [2.33, -1.30, .34], [1.0, -1.30, .34], [1.0, -1.30, .02]], [[1.0, -1.12, -.03], [1.0, -.95, -.03], [1.0, -.95, .28], [1.25, -.95, .28], [1.25, -.95, .78], [1.25, -1.15, .78]], [[1.25, -1.15, .92], [1.25, -.85, .92], [2.235, -.85, .92], [2.235, -.275, .92], [2.235, -.275, 7.115], [.95, -.275, 7.115], [.95, .37, 7.115]]],
          B=[[[-.35, .37, 7.40], [-.35, -.275, 7.40], [2.52, -.275, 7.40], [2.52, -.275, .24], [2.52, -1.10, .24], [1.4, -1.10, .24], [1.4, -1.30, .24], [1.4, -1.30, .02]], [[1.4, -1.12, -.03], [1.4, -.95, -.03], [1.55, -.95, -.03], [1.55, -.95, .78], [1.55, -1.15, .78]], [[1.55, -1.15, .92], [1.55, -1.0, .92], [2.425, -1.0, .92], [2.425, -.275, .92], [2.425, -.275, 7.305], [-.15, -.275, 7.305], [-.15, .37, 7.305]]])   # room.js, the same in all rooms
plen = lambda P: float(np.linalg.norm(np.diff(np.array(P), axis=0), axis=1).sum()); R = {}
lamps = json.load(open("lamps.json"))
for g in H.G:
    Y = json.load(open(f"lay_{g}.json")); A = V("area_m2")[g]; s = A["shelf1"] + A["shelf2"] + A["top"]; hi = 1 - V("umol_J") / V("umol_per_J_light")[1] - V("driver_loss")[0]; Kq = hi * V("plate_takes")[1]; cab = V("cabinet_takes")[1] * (V("lamp_kW")[g] * V("driver_loss")[1] + 2 * V("converters_kW")[g]); cp = V("cp") / 1000 * V("rise_K"); o = {}
    TU, X, EL, G, node = FR.build(Y); wall = lambda t: FR.WALL.get(round(2 * t["r"], 4), .71)
    for half in "AB":
        ends = {}   # every lamp of this half: its two pipe ends, its share of the heat
        for t in Y["tubes"]:
            if t["id"].startswith(half) and t["r"] < .005: ends.setdefault(t["id"].rsplit(" ", 1)[0], {})[t["id"].rsplit(" ", 1)[1]] = node(t["P"][-1])
        area = {}
        for k in ends:   # the lamp nearest to the end of its feed
            p = np.array(X[ends[k]["feed"]]); f = min(lamps[g], key=lambda q: float(np.linalg.norm(np.clip(p, q[0], q[1]) - p))); area[k] = ((f[1][0] - f[0][0]) * (f[1][2] - f[0][2]), max(f[1][0] - f[0][0], f[1][2] - f[0][2]))
        m = {k: V("lamp_kW")[g] * a / s * Kq / cp for k, (a, _) in area.items()}
        for t in Y["tubes"]:
            if half == "A" and "cabinet" in t["id"]: ends.setdefault("cabinet " + t["id"].split()[2], {})[t["id"].rsplit(" ", 1)[1]] = node(t["P"][-1]); share = (V("lamp_kW")[g] * V("driver_loss")[1] + V("converters_kW")[g], V("converters_kW")[g]); m["cabinet right"], m["cabinet left"] = (V("cabinet_takes")[1] * q / cp for q in share)
        adj = collections.defaultdict(list)
        for t, i, j in EL:
            if t.get("jet") and "link" in t["id"]: continue
            L = float(np.linalg.norm(np.array(X[i]) - X[j])); adj[i].append((j, t, L)); adj[j].append((i, t, L))
        jt = next(q for q in Y["jets"] if q["id"].endswith(half)); roots = dict(feed=node([jt["x"], jt["y"], jt["z1"]]), back=node([jt["to"], jt["y"], (jt["z0"] + jt["z1"]) / 2])); loss = {k: {} for k in ends}; top = collections.defaultdict(float); worst = {}
        for side in ("feed", "back"):
            par = {roots[side]: None}; order = [roots[side]]
            for i in order:
                for j, t, L in adj[i]:
                    if j not in par and not t.get("jet"): par[j] = (i, t, L); order.append(j)
            flow = collections.defaultdict(float)
            for k in ends:
                i = ends[k][side]; assert i in par, (g, half, k, side, len(par), roots, [X[q] for q in list(par)[:3]], len(adj[roots[side]]), [np.round(X[q],3).tolist() for q in order[-2:]])
                while par[i]: flow[i] += m[k]; i = par[i][0]
            for k in ends:
                i = ends[k][side]; d = 0.
                while par[i]: q, t, L = par[i]; z = H.dp(flow[i], 2000 * t["r"], wall(t), L * V("bends_extra")); d += z[0]; top[t["id"].split(" ")[1]] = max(top[t["id"].split(" ")[1]], z[1]); i = q
                loss[k][side] = d
        for k in ends:
            if "cabinet" in k: loss[k]["lamp"] = 1.5
            else: lb = area[k][1]; loss[k]["lamp"] = H.dp(m[k] / 2, *V("tube")["outer"], lb * V("bends_extra"))[0] + H.dp(m[k], *V("middle")[g], lb * V("bends_extra"))[0]
        tot = {k: sum(v.values()) + 2 * V("joint_kPa") + V("riser_valves_kPa") for k, v in loss.items()}; kw = max(tot, key=tot.get); mh = sum(m.values()); M = (V("T_plate_min") - V("T_back")) / V("rise_K"); N, Rj = H.best(M, V("jet_K")); lift = N / (1 + N) * V("drive_kPa"); dl = H.dp(mh / (1 + M), 25.4, .5, (plen([p for t in Y["tubes"] if t["id"] == f"{half} drive 1" for p in t["P"]]) + .9) * 1.5)
        lift = N / (1 + N) * (V("drive_kPa") - dl[0]); ar = lambda D, w: math.pi * (D - 2 * w) ** 2 / 4 / 1000; new = sum(ar(2000 * t["r"], wall(t)) * plen(t["P"]) for t in Y["tubes"] if t["id"].startswith(half)) + sum((2 * ar(*V("tube")["outer"]) + ar(*V("middle")[g])) * area[k][1] for k in area); old = V("loop_pipe_mm")[g] ** 2 * math.pi / 4 / 1000 * sum(plen(P) for P in CW[half]) + V("loop_other_L")
        o[half] = dict(lamps=len(area), kg_s=round(mh, 3), loss_kPa=round(tot[kw], 2), worst=kw, least_loss_kPa=round(min(tot.values()), 2), drive_loss_kPa=round(dl[0], 2), lift_kPa=round(lift, 1), margin=round(lift / tot[kw], 2), nozzle_mm=round(math.sqrt(4 * mh / (1 + M) / V("rho") / math.sqrt(2 * (V("drive_kPa") - dl[0]) * 1000 / V("rho") / (1 + V("jet_K")["nozzle"])) / math.pi) * 1000, 2), speed_m_s={k: round(v, 2) for k, v in top.items()}, water_new_L=round(new, 1), water_old_L=round(old, 1), water_L=round(new + old, 1), allowed_L=V("loop_L")[g], pump_extra_kW=round(mh / (1 + M) / V("rho") * 160 / V("pump_eta"), 3))
    o["pipe_m"] = {}
    for t in Y["tubes"]: k = f"{2000 * t['r']:.1f}"; o["pipe_m"][k] = round(o["pipe_m"].get(k, 0) + plen(t["P"]), 2)
    R[g] = o; print(g, {h: {k: o[h][k] for k in ("lamps", "kg_s", "loss_kPa", "worst", "margin", "nozzle_mm", "water_new_L", "water_L", "allowed_L")} for h in "AB"}, max(max(o[h]["speed_m_s"].values()) for h in "AB"), o["pipe_m"])
json.dump(R, open("net_E564.json", "w"), indent=1)
