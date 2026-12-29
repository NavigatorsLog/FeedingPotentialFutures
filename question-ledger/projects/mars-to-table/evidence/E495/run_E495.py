"""E-495: the last hours on the Moon. Usage: python3 run_E495.py out.json"""
import json, sys, os, io, contextlib
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(os.path.join(H, "../E494")); s = open("run_E494.py", encoding="utf-8").read(); N = {"__file__": os.path.abspath("run_E494.py")}
with contextlib.redirect_stdout(io.StringIO()): exec(s[:s.index("DAYS = ")], N)
os.chdir(H); G, W, J, RU, aged = N["G"], N["W"], N["J"], N["RU"], N["aged"]; sim = G["sim"]; G["world"](-170); G["k"], G["rc"] = J["moon"]["soil_k"]["pess"], J["moon"]["soil_rc"]["pess"]; FILM = G["MET"] * .5 / .9; U0 = G["U0"]; base = dict(W); sl = RU["slip_share"]
def parts(shields, slip=0.):
    u = U0 * 30 / shields; p = G["moon"](0, 1, slip); p = [(a, b, c, d, e, (u if f else None)) for a, b, c, d, e, f in p]
    if slip: p[-1] = (slip, FILM, 0, 0, 0, None)
    return p
def tests(room, extra, shields):
    N["wl"] = room; W[room] = base[room] + extra
    r = dict(settled_h=round(sim(W[room], parts(shields)), 1), slip_h=round(sim(W[room], parts(shields, sl)), 1), day90_h=aged(parts(shields), -170, 90)[0]); W[room] = base[room]
    r["PASS"] = r["settled_h"] >= 100 and r["slip_h"] >= RU["slip_h"] and r["day90_h"] >= 100; return r
out = {"W": {}, "T": {}}
for g in base:
    x = 0
    while not tests(g, x, 30)["PASS"] and x < 3000: x += 50
    out["W"][g] = dict(extra_L=x, **tests(g, x, 30)); out["T"][g] = tests(g, 0, 60)
A = N["A"]; out["W_mass_t"] = round(sum(v["extra_L"] for v in out["W"].values()) / 1000, 2); out["T_mass_t"] = [round(.937 * a * .75 * (1 + .5 / 3.85) / 1000, 1) for a in (1837, 3069)]
out["W_PASS"] = all(v["PASS"] for v in out["W"].values()); out["T_PASS"] = all(v["PASS"] for v in out["T"].values())
c = tests("G1", 0, 30); half = [(a, (b / 2 if (b and i > 0) else b), cc, d, e, f) for i, (a, b, cc, d, e, f) in enumerate(G["moon"](1, 0))]; dec = round(sim(base["G1"], half), 1)
out["controls"] = dict(G1_as_E494=[c["day90_h"], c["settled_h"], c["slip_h"]], C1=abs(c["day90_h"] - 96.2) <= .15 and abs(c["settled_h"] - 104.6) <= .15 and abs(c["slip_h"] - 9.8) <= .15, decoy_under_bags_h=dec, decoy=dec < 100); out["controls"]["all_pass"] = out["controls"]["C1"] and out["controls"]["decoy"]
json.dump(out, open(sys.argv[1], "w"), indent=1); print(json.dumps(out, indent=1))
