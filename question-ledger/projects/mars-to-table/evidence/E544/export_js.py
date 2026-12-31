"""E-544, E-545: turns the judged layout into services.json for the walkthrough. Millimetres; corridor in world place (heights from the room floor), rooms in their own frame. AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, re
import numpy as np
sys.path.insert(0, "/home/claude/e544w"); from lib544 import VES
P = json.load(open(sys.argv[1])); out = {"sp": [], "G1": [], "G2": [], "G3": [], "G4": [], "C1": []}; mm = lambda p: [[int(round(c * 1000)) for c in q] for q in p]
def local(r, p): X, Z = VES[r]; s = 1 if Z > 0 else -1; return [[s * (q[0] - X), q[1], s * (q[2] - Z)] for q in p]
def look(k):   # part, material
    if k.startswith("WM-"): return "WM-SP", "red"
    if re.match(r"(XV|DMP)-", k): return "XV", None
    if k.startswith("A-SP-0"): return "A-SP", "duct"
    if k.startswith("A-"): return "A-BR", "duct"
    if k.startswith("E-"): return "SV-E", "black"
    if k.startswith("TR-"): return "SV-E", "alu"
    if k.startswith("CW-EM") or k.endswith(("-13", "-14")): return "SV-EM", "purple"
    if k.startswith("CW-"): return "SV-CW", "blue" if k in ("CW-SP-01",) or k.endswith("-03") else "teal"
    return "SV-W", "steel" if k.startswith(("W-", "CD-")) else "orange" if k.startswith("WW") else "green" if k.startswith("NS") else "yellow"
V = {t["id"] for t in P["things"] if t.get("kind") == "valve"}
for t in P["things"]:
    k = t["id"]
    if k.startswith(("deck", "lamp")): continue
    part, mat = look(k); sp = t.get("space", "SP"); where = "sp" if sp == "SP" and "room" not in t or sp == "SP" else sp
    if t["shape"] == "round":
        kind = "valve" if t.get("kind") == "valve" else "damper" if t.get("kind") == "damper" else "rod" if k.endswith("r") and k[:-1] in V else "duct" if t.get("kind") == "duct" else "pipe"
        r = round((t["d"] / 2 + t.get("foam", 0)) * 1000, 1); pts = t["pts"]
        if "plate" in t and t["plate"] >= 0 and "room" in t:   # split at the wall: the corridor piece ends on the plate, the room piece starts there
            n = next(i for i, q in enumerate(pts) if abs(q[2]) > 1.93); a, b = pts[n - 1], pts[n]; f = (1.929 - abs(a[2])) / (abs(b[2]) - abs(a[2])); w = [a[i] + (b[i] - a[i]) * f for i in range(3)]
            out["sp"].append([k, kind, part, mat, r, mm(pts[:n] + [w])]); out[t["room"]].append([k, kind, part, mat, r, mm(local(t["room"], [w] + pts[n:]))])
        else: out[where].append([k, kind, part, mat, r, mm(pts if where == "sp" else local(where, pts))])
    elif t["shape"] == "flat": out[where].append([k, "flat", part, mat, [int(t["w"] * 1000), int(t["h"] * 1000)], mm(t["pts"])])
    else:
        c = t["c"] if where == "sp" else local(where, [t["c"]])[0]; kind = "tray" if k.startswith("TR-") else "drive" if part == "XV" else k if k in ("FCU-C1", "TK-WW-C1") else "stub"; out[where].append([k, kind, k if k in ("FCU-C1", "TK-WW-C1") else part, mat, [int(round(q * 1000)) for q in t["s"]], mm([c])])
out["lamps"] = [t["c"][0] for t in P["things"] if t["id"].startswith("lamp")]; dk = sorted((round(t["c"][0] - t["s"][0] / 2, 3), round(t["c"][0] + t["s"][0] / 2, 3), 1 if t["c"][2] > 0 else -1) for t in P["things"] if re.match(r"deck-?\d", t["id"]))
sl = []
for s in (1, -1):
    d = [q for q in dk if q[2] == s]
    for a, b in zip(d, d[1:]): sl.append([a[1], b[0], s])
bl = []   # where pipes and cables stand above the deck, beside the doors: a visitor walks round them (x from, x to, nearest to the middle, side), metres
for x0, x1, sd in sl:
    q = [(p, t[4]) for t in out["sp"] if t[1] == "pipe" for p in t[5] if 225 < p[1] < 1950 and abs(p[2]) < 1900 and x0 - .3 < p[0] / 1000 < x1 + .3 and sd * p[2] > 0]
    if q: r = [v if isinstance(v, (int, float)) else max(v) for _, v in q]; bl.append([round(min(p[0] - k for (p, _), k in zip(q, r)) / 1000, 3), round(max(p[0] + k for (p, _), k in zip(q, r)) / 1000, 3), round(min(abs(p[2]) - k for (p, _), k in zip(q, r)) / 1000, 3), sd])
out["blocks"] = bl; out["slots"] = sl; json.dump(out, open(sys.argv[2], "w"), separators=(",", ":")); print({k: len(v) for k, v in out.items()}, sl)
