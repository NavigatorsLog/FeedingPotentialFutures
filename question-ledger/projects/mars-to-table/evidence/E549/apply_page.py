"""E-549: puts the judged layout into the walkthrough's source. python3 apply_page.py final_3.json     AI safety gate not yet passed; human review required (DR-25)."""
import json, sys, shutil
S = "/home/claude/e502_walk/src/"; B = "/home/claude/e502_walk/src_before_E549/"; VES = {"C1": (4.35, -10.08), "G1": (4.35, 10.58), "G2": (13.05, -10.58), "G3": (13.05, 10.58), "G4": (21.75, -10.58)}
P = json.load(open(sys.argv[1])); L = json.load(open(B + "services.json")); mm = lambda p: [[int(round(c * 1000)) for c in q] for q in p]
def local(r, p): X, Z = VES[r]; s = 1 if Z > 0 else -1; return [[s * (q[0] - X), q[1], s * (q[2] - Z)] for q in p]
sp = []
for q in L["sp"]:
    if q[0] in ("WM-setG1", "WM-setG4"): continue
    if q[0].startswith("WM-") and q[0].endswith("c"): q = q[:5] + [q[5][:-1]]      # ends at the tee behind the hand valve
    if q[0] == "WM-setG4b": i = next(i for i, p in enumerate(q[5]) if p[1] == 495); q = q[:5] + [q[5][i:]]   # the set now joins the riser beside the door
    sp.append(q)
tee = lambda p, k: ["tee", "stub", k, "steel", [46, 46, 46], mm([p])]; seen = set()
for t in P["things"]:
    if t.get("as_before"): continue
    p = t["pts"]; r = t["room"]; part = "WM-Gn" if r != "C1" else "WM-C1-03" if t["id"].endswith("04") else "WM-C1-02"; R = round(t["d"] * 500, 2)
    if "plate" in t:
        n = t["plate"] + 1; w = [p[n][0], p[n][1], 1.929 * (1 if p[n][2] > 0 else -1)]; sp.append([t["id"], "pipe", "WM-SP", "red", R, mm(p[:n] + [w])]); L[r].append([t["id"], "pipe", part, "red", R, mm(local(r, [w] + p[n:]))]); sp.append(tee(p[0], "WM-SP"))
    else: L[r].append([t["id"], "pipe", part, "red", R, mm(local(r, p))]); L[r].append(tee(local(r, [p[0]])[0], part))
    if t["id"][-2:] in ("01", "03"): L[r].append(tee(local(r, [p[-1]])[0], part))
L["sp"] = sp; json.dump(L, open(S + "services.json", "w"), separators=(",", ":"))
def edit(f, pairs):
    s = open(B + f).read()
    for a, b in pairs: assert s.count(a) == 1, (f, s.count(a), a[:70]); s = s.replace(a, b)
    open(S + f, "w").write(s)
edit("room.js", [
 ("b.pipe([[2.30, 2.830, wzm(2.30, 2.830)], [2.30, 2.830, 6.36]], .0127, \"red\", w, .05).pipe([[2.30, 2.830, ZX], [-2.30, 2.830, ZX], [-2.30, 2.830, 6.36]], r, \"red\", w, .05)",
  "const XE = name === \"G1\" || name === \"G3\" ? -1.14 : 1.14;   /* E-549: the branch from the doorway meets the cross line here; from here to the side line it is the bigger pipe */ b.pipe([[XE, 2.830, ZX], [2.30, 2.830, ZX], [2.30, 2.830, 6.36]], .0127, \"red\", w, .05).pipe([[XE, 2.830, ZX], [-2.30, 2.830, ZX], [-2.30, 2.830, 6.36]], r, \"red\", w, .05)"),
 ("b.pipe([[s * 1.65, 2.830, ZX], [s * 1.65, 3.94, ZX], [s * 1.65, 3.94, 5.45]], r, \"red\", w, .05).pipe([[s * 1.65, 3.94, ZX], [s * 1.65, 4.28, ZX], [s * 1.05, 4.60, ZX], [s * 1.05, 4.60, 5.45]], r, \"red\", w, .05);",
  "b.pipe([[s * 1.65, 2.830, ZX], [s * 1.65, 4.28, ZX], [s * 1.05, 4.60, ZX], [s * 1.05, 4.60, 5.45]], r, \"red\", w, .05).pipe([[s * 1.65, 3.94, ZX], [s * 1.65, 3.94, 5.45]], r, \"red\", w, .05);"),
 ("u.pipe([[.80, -.52, wzm(.80, -.52)], [.80, -.52, 3.1]", "u.pipe([[.80, -.52, -6.40], [.80, -.52, 3.1]"),
 ("[.30, -.64, -6.62], [.75, -.64, -7.0], [.75, -.64, wz0(.75, -.64)]], .0127", "[.30, -.64, -6.62]], .0127")])
edit("commons.js", [
 (".pipe([[0, -.163, -2.8], [1.5, -.163, -2.8], [1.5, -.163, -(C.L / 2 + (G.HEAD - .1) * Math.sqrt(1 - (1.5 ** 2 + (.163 + G.AXIS) ** 2) / G.LINER ** 2)) - .01]], .0095, \"red\", w, .05)", ""),
 ("b.pipe([[X, Y, zw], [X, Y, 5.85]], .0127, \"red\", w, .05).pipe([[X, Y, -5.95], [-X, Y, -5.95], [-X, Y, 5.85]], r, \"red\", w, .05)", "b.pipe([[-X, Y, -5.95], [X, Y, -5.95], [X, Y, 5.85]], .0127, \"red\", w, .05).pipe([[-X, Y, -5.95], [-X, Y, 5.85]], r, \"red\", w, .05)"),
 ("[2.53, 1.99, 3.2], [2.87, 1.99, 3.2]], r, \"red\", \"WM-C1\", .03);", "[2.53, 1.99, 3.2], [2.915, 1.99, 3.2]], r, \"red\", \"WM-C1\", .03).pipe([[2.915, 1.99, 2.515], [2.915, 1.99, 3.915]], r, \"red\", \"WM-C1\", .03);")])
