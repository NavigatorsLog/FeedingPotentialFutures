"""E-565 rule 3: every lamp head as a box against the triangles of its space. What holds it may touch; everything else 10 mm. And the robot: its carriage reaches 2.76 m. python3 heads565.py DUMP LAMPSPOTS.js OUT.json   AI safety gate not yet passed; human review required (DR-25)."""
import sys; A_ = sys.argv[:]; sys.argv = ["x"]; exec(open("ray565.py").read().split("if __name__")[0]); src = open("/home/claude/e563w/judge563.py").read(); exec(src[src.index("def dist("):src.index("def near(")]); DL, f, out = A_[1:4]; R = []; ROB = (1.30, 2.77)
SC = {}
for l in lamps(f):
    s = l[0]
    if s == "LOCK": continue
    if s not in SC: SC[s] = scene(DL, s)
    S, W, T = SC[s]; c = np.array(l[1:4]); k = ((T.min(1) < c + [.13, .05, .13]) & (T.max(1) > c - [.13, .09, .13])).all(1); w = np.array([x.split("|")[0] for x in W[k]]); t = T[k].astype(float); u = [np.linspace(a, b, n) for a, b, n in ((c[0] - .085, c[0] + .085, 15), (c[1] - .046, c[1], 5), (c[2] - .045, c[2] + .045, 9))]; G = np.stack(np.meshgrid(*u, indexing="ij"), -1).reshape(-1, 3); d = {p: round(float(dist(G, t[w == p]).min()) * 1000, 1) for p in set(w)}
    host = min(d, key=d.get) if d else None; near = {p: v for p, v in d.items() if p != host and v < 9.8}; rob = s[0] == "G" and abs(c[2]) < ROB[0] + .045 and c[1] - .046 < ROB[1] and c[1] > 2.3
    R.append(dict(lamp=l, host=host, host_mm=d.get(host), near=near, in_robot_space=bool(rob)))
    if near or rob or not d or d[host] > 2: print(l, host, d.get(host), near, "ROBOT" if rob else "")
json.dump(R, open(out, "w"), indent=1); print(len(R), "heads;", sum(bool(r["near"]) for r in R), "too near,", sum(r["in_robot_space"] for r in R), "in the robot's space,", sum(r["host"] is None or r["host_mm"] > 2 for r in R), "touch nothing")
