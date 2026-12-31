"""E-537 A2: which repair holds the digester? python3 fix_E537.py E503_DIR OUT.json  AI safety gate not yet passed; human review required (DR-25)."""
import sys, json, io, contextlib
src = open("run_E537_A1.py").read().split("# 3 way out")[0]; out = sys.argv[2]; sys.argv = [sys.argv[0], sys.argv[1], "/dev/null"]
with contextlib.redirect_stdout(io.StringIO()): exec(src)
D = I["slices"]["digester, z 1.5"]; SITES = (("Earth", 9.81), ("Mars", 3.71), ("Moon", 1.62)); LIFT = [("no cellar", []), ("cellar full", full), ("full, back row", one)]
def runs(xp, b): return {f"{s_} | {n}": verdict(slice_(D, c, g, xp=xp, beam=b), s_) for s_, g in SITES for n, c in LIFT}
def bad(r): return [k for k, v in r.items() if v["fails"]]
plen = lambda x: math.sqrt(RC ** 2 - x * x) - A0; pkg = lambda xs: 3 * sum(plen(x) for x in xs) * post["A"] * 2700 * 1.3; W = 2 * HC; res = {}
a = runs((-3.05, -2.10, -1.075, 1.075), beam); res["a two posts, same beam"] = dict(kg=pkg((3.05, 2.10)), fails=bad(a), runs=a)
for name, xp, extra in (("b one post, stronger beam", (-2.58, -1.075, 1.075), pkg((2.58,))), ("c stronger beam only", (-1.075, 1.075), 0.)):
    for b in E.BEAMS:
        if b["h"] > .1201 or b["A"] < beam["A"]: continue
        if verdict(slice_(D, one, 9.81, xp=xp, beam=b), "Earth")["fails"] or verdict(slice_(D, one, 3.71, xp=xp, beam=b), "Mars")["fails"]: continue
        r = runs(xp, b)
        if not bad(r): res[name] = dict(kg=extra + 3 * W * 2700 * (b["A"] - beam["A"]) * 1.15, beam_mm=[round(1000 * b[k], 1) for k in ("h", "b", "tf", "tw")], fails=[], runs=r); break
    else: res[name] = dict(kg=None, fails=["none passes"])
ok = {k: v["kg"] for k, v in res.items() if not v["fails"]}; res["pick"] = min(ok, key=ok.get) if ok else None
json.dump(res, open(out, "w"), indent=1, default=lambda o: o.item() if hasattr(o, "item") else str(o))
for k, v in res.items():
    if k != "pick": print(k, v["kg"] and round(v["kg"], 1), v.get("beam_mm"), v["fails"], {n: (round(r["beam_MPa"]), round(r["ring_MPa"]), round(r["sag_mm"], 1), round(r["post_kN"], 1)) for n, r in v.get("runs", {}).items() if "Moon" not in n})
print("pick", res["pick"])
