"""E-317 instrument v3: extract components and connections for D-300, D-310, D-320 and D-330 from the Rev EG generator.
Usage: python3 extract_E316.py OUTDIR [GENERATOR]. Generator output goes to OUTDIR/gen; nothing is written in E071."""
import json, os, re, sys, runpy, math, collections
GEN_DIR = "/home/claude/m2t_research/E071"; PUB = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings"
OUT = os.path.abspath(sys.argv[1]); GEN = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(GEN_DIR, "draw_eg.py")
os.makedirs(OUT, exist_ok=True); TOL, JTOL, LTOL = 0.15, 0.03, 0.3; SHEETS = ("D-300", "D-310", "D-320", "D-330")
sys.path.insert(0, GEN_DIR); os.chdir(GEN_DIR)
import lib_draw
REC = collections.defaultdict(lambda: {"symbols": [], "lines": [], "texts": []})
_sym, _line, _t = lib_draw.Sheet.sym, lib_draw.Sheet.line, lib_draw.Sheet.t
def sym(self, typ, x, y, *a, **kw):
    n0 = len(self.m["symbols"]); r = _sym(self, typ, x, y, *a, **kw)
    for s in self.m["symbols"][n0:]: REC[self.m["sheet"]]["symbols"].append(dict(type=s["type"], tag=s.get("tag"), bbox=[round(v, 4) for v in s["bbox"]]))
    return r
def line(self, kind, pts, lid=None, *a, **kw):
    REC[self.m["sheet"]]["lines"].append(dict(kind=kind, id=lid or "", pts=[[round(p[0], 4), round(p[1], 4)] for p in pts]))
    return _line(self, kind, pts, lid, *a, **kw)
def t(self, x, y, s, *a, **kw):
    REC[self.m["sheet"]]["texts"].append(dict(text=str(s), role=kw.get("role", "label"), at=[round(x, 4), round(y, 4)]))
    return _t(self, x, y, s, *a, **kw)
lib_draw.Sheet.sym, lib_draw.Sheet.line, lib_draw.Sheet.t = sym, line, t
sys.argv = [GEN, os.path.join(OUT, "gen")]
try: runpy.run_path(GEN, run_name="__main__")
except SystemExit: pass
def dbox(p, b): return math.hypot(max(b[0] - p[0], 0, p[0] - b[2]), max(b[1] - p[1], 0, p[1] - b[3]))
def dseg(p, a, b):
    L2 = (b[0] - a[0]) ** 2 + (b[1] - a[1]) ** 2
    u = 0 if L2 == 0 else max(0, min(1, ((p[0] - a[0]) * (b[0] - a[0]) + (p[1] - a[1]) * (b[1] - a[1])) / L2))
    return math.hypot(p[0] - a[0] - u * (b[0] - a[0]), p[1] - a[1] - u * (b[1] - a[1]))
def norm(x):
    m = re.match(r"\s*([A-Z][A-Z0-9]*(?:-[A-Za-z0-9]+)+)", x); return m.group(1) if m else x.strip()
def build(R):
    syms = [s for s in R["symbols"] if s["tag"]]; L = R["lines"]; adj = collections.defaultdict(set); loose = []; added = []
    def link(a, b): adj[a].add(b); adj[b].add(a)
    inside = lambda o, b: o[0] <= b[0] and o[1] <= b[1] and o[2] >= b[2] and o[3] >= b[3]
    container = {j for j, s in enumerate(syms) if any(k != j and inside(s["bbox"], o["bbox"]) and s["bbox"] != o["bbox"] for k, o in enumerate(syms))}
    area = lambda b: (b[2] - b[0]) * (b[3] - b[1])
    tagidx = {s["tag"]: j for j, s in enumerate(syms)}
    labels = [(tx, re.search(r"(?:^|\s)to (\S+)$", tx["text"].strip())) for tx in R["texts"] if tx["role"] == "ref"]
    labels = [(tx, m.group(1)) for tx, m in labels if m and m.group(1) in tagidx]
    for i, l in enumerate(L):
        for end in (l["pts"][0], l["pts"][-1]):
            lab = [x for tx, x in labels if math.hypot(tx["at"][0] - end[0], tx["at"][1] - end[1]) <= LTOL]
            if lab:
                link(("L", i), ("S", tagidx[lab[0]])); added.append(dict(rule="label", line=L[i]["id"], a=i, to=lab[0])); continue
            cand = [(dbox(end, s["bbox"]), j) for j, s in enumerate(syms) if j not in container and dbox(end, s["bbox"]) <= TOL]
            if cand:
                d0 = min(c[0] for c in cand); best = min((area(syms[j]["bbox"]), j) for d, j in cand if d <= d0 + 0.01)[1]
                link(("L", i), ("S", best)); continue
            hit = [k for k, m in enumerate(L) if k != i and any(dseg(end, m["pts"][q], m["pts"][q + 1]) <= JTOL for q in range(len(m["pts"]) - 1))]
            for k in hit: link(("L", i), ("L", k))
            if not hit: loose.append((i, end))
    loose_ids = {i for i, _ in loose}
    for i, end in loose:  # rule 3: shared id
        if L[i]["id"]:
            for k in loose_ids:
                if k != i and L[k]["id"] == L[i]["id"] and ("L", k) not in adj[("L", i)]:
                    link(("L", i), ("L", k)); added.append(dict(rule="shared id", line=L[i]["id"], a=i, b=k))
    def edges(kinds=None, ids=None):
        ok = lambda n: (kinds is None or L[n[1]]["kind"] in kinds) and (ids is None or L[n[1]]["id"] in ids)
        E = collections.defaultdict(set)
        for j in range(len(syms)):
            seen = set(); stack = [n for n in adj[("S", j)] if ok(n)]
            while stack:
                n = stack.pop()
                if n in seen: continue
                seen.add(n)
                for m in adj[n]:
                    if m[0] == "S" and m[1] != j: E[j].add(m[1])
                    elif m[0] == "L" and ok(m): stack.append(m)
        return E
    def path(src, dst, via=None, kinds=None, ids=None):
        E = edges(kinds, ids)
        for s0 in [j for j, s in enumerate(syms) if s["tag"] == src]:
            stack = [(s0, [src])]
            while stack:
                j, p = stack.pop()
                for b in E[j]:
                    tg = syms[b]["tag"]
                    if tg in p: continue
                    if tg == dst and (via is None or via in p): return p + [tg]
                    if tg != dst: stack.append((b, p + [tg]))
        return None
    E = edges()
    pairs = sorted({tuple(sorted((syms[a]["tag"], syms[b]["tag"]))) for a in E for b in E[a]})
    return dict(syms=syms, adj=adj, loose=loose, added=added, pairs=pairs, path=path)
G = {s: build(REC[s]) for s in SHEETS}
cov = {}
for s in SHEETS:
    pub = json.load(open(f"{PUB}/{s}.json"))
    want = sorted({norm(x["text"]) for x in pub["texts"] if x.get("role") == "tag" and not re.fullmatch(r"[A-Z]{1,4}|\d+", x["text"].strip())})
    have = {norm(x["tag"]) for x in G[s]["syms"]}
    cov[s] = dict(wanted=len(want), missing=[w for w in want if w not in have])
a, b = G["D-300"]["path"], G["D-310"]["path"]
K = dict(K1=a("P-CD-Gn", "TK-NS-Gn", "UV-CD-Gn", ids={"CD-Gn-02"}), K2=a("LCV-SP-208", "TK-W-RES"),
         K3=[a("P-W-RES", "CV-W-RES"), any(REC["D-300"]["lines"][n[1]]["kind"] == "W" for j, x in enumerate(G["D-300"]["syms"]) if x["tag"] == "CV-W-RES" for n in G["D-300"]["adj"][("S", j)])],
         F1=b("FN-Gn-A", "BDD-Gn-A"), F2=b("FN-Gn-B", "BDD-Gn-B"), F3=[b("FN-Gn-A", "HX-Gn", kinds={"A"}), b("FN-Gn-B", "HX-Gn", kinds={"A"})],
         G1=G["D-320"]["path"]("PSV-Gn-306", "TK-CT-Gn"), G2=G["D-320"]["path"]("PSV-Gn-316", "TK-CT-Gn"), G3=G["D-330"]["path"]("TCV-EM-506", "HX-EM-01"))
okK = bool(K["K1"] and K["K2"] and all(K["K3"]) and K["F1"] and K["F2"] and all(K["F3"]) and K["G1"] and K["G2"] and K["G3"])
rules = dict(R1=dict(pass_=all(not c["missing"] for c in cov.values()), coverage=cov), R2=dict(pass_=okK, truths=K),
             R4={s: dict(added=G[s]["added"], loose=len(G[s]["loose"]), connections=len(G[s]["pairs"])) for s in SHEETS})
for s in SHEETS:
    R = REC[s]; g = G[s]
    json.dump(dict(sheet=s, rev="EG", rules_used="E-317 v3", note="Every connection is derived from drawing geometry, not reviewed.",
                   components=[dict(tag=x["tag"], type=x["type"], bbox=x["bbox"]) for x in g["syms"]], lines=R["lines"],
                   texts=[x for x in R["texts"] if x["role"] in ("ref", "lineid", "tag")],
                   connections=[dict(a=p[0], b=p[1], status="derived from drawing geometry, not reviewed") for p in g["pairs"]],
                   joins_added=g["added"], loose_ends=[dict(line=i, id=R["lines"][i]["id"], kind=R["lines"][i]["kind"], end=e) for i, e in g["loose"]]),
              open(os.path.join(OUT, f"register_{s}.json"), "w"), indent=1)
json.dump(rules, open(os.path.join(OUT, "rules.json"), "w"), indent=1, default=str)
print(json.dumps(dict(R1=rules["R1"]["pass_"], R2=okK, R4={s: (len(G[s]["added"]), len(G[s]["loose"])) for s in SHEETS})))
