"""E-559: tries places for signs with the unchanged JavaScript of signs_E555.py and keeps what each place sees, so that two of a kind can be added up. AI safety gate not yet passed; human review required (DR-25)."""
import asyncio, json, sys, re
src = open("signs_E555.py").read(); ns = {}; sys.argv = ["x", "/home/claude/e553w/out_s4", "/tmp/x.json"]; exec(src[:src.index("async def main()")], ns)
async def main(T, out):
    async with ns["async_playwright"]() as p:
        b = await p.chromium.launch(executable_path="/usr/bin/google-chrome", args=["--no-sandbox", "--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader", "--allow-file-access-from-files"]); c = await b.new_page(viewport={"width": 900, "height": 600}); c.set_default_timeout(600000)
        await c.goto("file:///home/claude/e553w/out_s4/base.html?place=growth&room=G1&site=moon&shot=1", timeout=240000); await c.wait_for_function("window.__fpf&&__fpf.ready", timeout=240000); r = await c.evaluate(ns["JS"], [ns["ways"](), T]); json.dump([dict(s, try_=t) for s, t in zip(r["signs"], T)], open(out, "w")); await b.close()
T = json.load(open("try3_E559.json")); asyncio.run(main(T, "try3_out.json"))
R = json.load(open("try3_out.json")); import itertools
for k in ("head", "keep"):
    S = [s for s in R if s["sign"] == k]; S.sort(key=lambda s: -s["share"]); print(k, [(s["try_"][2:7], s["points"], s["share"]) for s in S[:5]])
    P = []
    for a, b in itertools.combinations(S, 2): F = set(a["from"]) | set(b["from"]); Z = set(a["seenAt"]) | set(b["seenAt"]); P.append((round(len(Z) / len(F), 3), len(F), a["try_"][2:7], b["try_"][2:7]))
    P.sort(key=lambda q: -q[0]); [print("   ", q) for q in P[:10]]
