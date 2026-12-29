"""E-509: grid checks of four decision models. Usage: python3 run_E509.py out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, os, sys, io, contextlib, importlib.util
EV = os.environ.get("M2T_EVIDENCE", "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence"); H = os.getcwd(); OUT = os.path.join(H, sys.argv[1]); R = {}
def load(folder, stop):
    os.chdir(f"{EV}/{folder}"); f = f"run_{folder}.py"; s = open(f, encoding="utf-8").read(); ns = {"__file__": os.path.abspath(f), "__name__": "x"}
    with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index(stop)] if stop else s, ns)
    return ns
def judge(name, used, vals, tol, rule=None):
    k = list(vals); v = [vals[x] for x in k]; d = [abs(b / a - 1) for a, b in zip(v, v[1:])]; settles = all(d[i + 1] <= d[i] or d[i + 1] < .001 for i in range(len(d) - 1)); err = vals[used] / v[-1] - 1; s = [b - a for a, b in zip(v, v[1:])]
    R[name] = dict(grids={str(a): round(b, 4) for a, b in vals.items()}, used=str(used), step_changes_pct=[round(100 * x, 3) for x in d], settles=settles, one_way=all(x >= -1e-9 for x in s) or all(x <= 1e-9 for x in s), error_pct=round(100 * err, 3), good_enough=abs(err) <= tol, side_kept=None if rule is None else (vals[used] >= rule) == (v[-1] >= rule), finest=round(v[-1], 4), rule=rule); print(name, R[name], flush=True)
a = load("E491", "# ---- controls"); J, I, w = a["Ma"], a["I"], a["W"][a["wl"]]; f = lambda n: a["sim"](w, J["sink_C"], a["U"](50), J["soil_k"]["pess"], J["soil_rc"]["pess"], I["soil_m"]["pess"], a["Ub"], I["bare"]["pess"], n)
judge("E-491 hours, soil slices", 40, {n: f(n) for n in (10, 20, 40, 80, 160)}, .01, 11.51); two = f(2)
b = load("E499", 'if __name__ == "__main__":'); b["BED"] = 6.; S = b["tring"](.0045)
def shell(N, M): r = b["respond"](S, "Mars", "S", b["L0"], 1., N, M); return 1000 * float(abs(r["w"]).max()), float(r["sig"].max()) / 1e6
g = {(N, M): shell(N, M) for N, M in ((20, 5), (40, 9), (80, 18), (160, 36), (320, 72))}; judge("E-499 movement mm, waves", (80, 18), {k: v[0] for k, v in g.items()}, .03); judge("E-499 stress MPa, waves", (80, 18), {k: v[1] for k, v in g.items()}, .03)
c = load("E503", None) if False else None; os.chdir(f"{EV}/E503"); sys.path.insert(0, os.getcwd()); import run_E503 as c
F = json.load(open("results_E503.json"))["floor_layouts"]["two posts"]; B = c.ibeam(*[x / 1000 for x in F["beam_mm"]]); P = c.tube(*[x / 1000 for x in F["post_mm"]]); q = {n: c.slice_model(c.ring_sec(.0045), B, P, [-1.075, 1.075], "arrive", "middle", n) for n in (120, 240, 480, 960)}
judge("E-503 beam stress MPa, ring pieces", 240, {n: v["beam_MPa"] for n, v in q.items()}, .03); judge("E-503 ring stress MPa, ring pieces", 240, {n: v["ring_MPa"] for n, v in q.items()}, .03)
os.chdir(f"{EV}/E507"); sys.path.insert(0, os.getcwd()); import model_E507 as m
PT = (.85, .85, .85)
def h(world, soil, dt=60., n=40, lim="raw"):
    keep = m.Soil; tr = []
    class S2(keep):
        def __init__(s, U, k, rc, L, sink, d): keep.__init__(s, U, k, rc, L, sink, d, n)
    m.Soil = S2
    try: m.hold(world, *m.split(world, soil, "pess", "G2"), "G2", PT, loop=2., dt=dt, trace=tr)
    finally: m.Soil = keep
    last = [0., *[20.] * 8]
    for x in tr:
        if x[6] <= 5: return last[0] + (x[0] - last[0]) * (last[6] - 5) / (last[6] - x[6])
        last = x
src = open("model_E507.py", encoding="utf-8").read(); assert "trace.append([t / 3600] + [round(v, 2)" in src
m2 = src.replace("[round(v, 2) for v in T]", "[float(v) for v in T]"); os.chdir(f"{EV}/E507"); exec(compile(m2, "model_E507.py", "exec"), m.__dict__)
judge("E-507 Mars before soil hours, time step s", 60, {d: h("mars", False, float(d)) for d in (240, 120, 60, 30, 15)}, .01, 6.12); judge("E-507 Mars with soil hours, time step s", 60, {d: h("mars", True, float(d)) for d in (240, 120, 60, 30, 15)}, .01, 11.51); judge("E-507 Mars with soil hours, soil slices", 40, {n: h("mars", True, 60., n) for n in (10, 20, 40, 80)}, .01, 11.51)
judge("E-507 Moon with soil hours, time step s", 60, {d: h("moon", True, float(d)) for d in (240, 120, 60, 30)}, .01, 100.); judge("E-507 Moon with soil hours, soil slices", 40, {n: h("moon", True, 60., n) for n in (10, 20, 40, 80)}, .01, 100.)
pub = {"E-491 hours, soil slices": (12.1, .06), "E-507 Mars before soil hours, time step s": (6.2, .06), "E-507 Mars with soil hours, time step s": (12.9, .06), "E-507 Moon with soil hours, time step s": (155.8, .06)}
C = dict(published={k: [R[k]["grids"][R[k]["used"]], v[0]] for k, v in pub.items()}, ok=all(abs(R[k]["grids"][R[k]["used"]] - v[0]) <= v[1] for k, v in pub.items()), decoy_two_slices_pct=round(100 * (two / R["E-491 hours, soil slices"]["finest"] - 1), 2)); C["decoy_ok"] = abs(C["decoy_two_slices_pct"]) > 1; C["all_pass"] = C["ok"] and C["decoy_ok"]
out = dict(models=R, all_settle=all(v["settles"] for v in R.values()), all_good_enough=all(v["good_enough"] for v in R.values()), all_same_side=all(v["side_kept"] in (None, True) for v in R.values()), controls=C); print({k: v for k, v in out.items() if k != "models"}); json.dump(out, open(OUT, "w"), indent=1, default=lambda o: o.item())
