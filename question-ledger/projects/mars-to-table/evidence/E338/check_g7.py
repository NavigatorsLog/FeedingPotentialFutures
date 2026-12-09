"""E-338 G7 (amendment 1): every vessel: cylinder + 2 x head = overall, and head = D / 4, each within 0.001 m."""
import json, sys
TOL = 0.001
def check(path):
    s = json.load(open(path)); bad = []
    for o in s["objects"]:
        if o.get("kind") != "vessel" or "head" not in o: continue
        if abs(o["cyl"] + 2 * o["head"] - o["len"]) > TOL or abs(o["head"] - o["d"] / 4) > TOL:
            bad.append((o["name"], o["d"], o["len"], o["cyl"], o["head"]))
    return bad
if __name__ == "__main__":
    out = {p: check(p) for p in sys.argv[1:]}
    print(json.dumps({p: len(b) for p, b in out.items()}), "PASS" if not any(out.values()) else "FAIL")
    for p, b in out.items():
        for x in b: print(p, x)
