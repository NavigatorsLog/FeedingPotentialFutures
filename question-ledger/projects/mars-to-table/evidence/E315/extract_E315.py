"""E-315 instrument: extract D-300 components and connections from the Rev EG generator.
Usage: python3 extract_E315.py OUTDIR [GENERATOR]   (GENERATOR defaults to E071/draw_eg.py; the decoy passes a modified copy)
Writes OUTDIR/register_D300.json and OUTDIR/rules.json. All generator output goes to OUTDIR/gen (nothing written in E071)."""
import json, os, re, sys, runpy, math, collections
GEN_DIR = "/home/claude/m2t_research/E071"
OUT = os.path.abspath(sys.argv[1]); GEN = os.path.abspath(sys.argv[2]) if len(sys.argv) > 2 else os.path.join(GEN_DIR, "draw_eg.py")
os.makedirs(OUT, exist_ok=True); TOL = 0.15; JTOL = 0.03
sys.path.insert(0, GEN_DIR); os.chdir(GEN_DIR)
import lib_draw
REC = collections.defaultdict(lambda: {"symbols": [], "lines": []})
_sym, _line = lib_draw.Sheet.sym, lib_draw.Sheet.line
def sym(self, typ, x, y, *a, **kw):
    n0 = len(self.m["symbols"]); r = _sym(self, typ, x, y, *a, **kw)
    for s in self.m["symbols"][n0:]:
        REC[self.m["sheet"]]["symbols"].append(dict(type=s["type"], tag=s.get("tag"), bbox=[round(v, 4) for v in s["bbox"]]))
    return r
def line(self, kind, pts, lid=None, *a, **kw):
    REC[self.m["sheet"]]["lines"].append(dict(kind=kind, id=lid or "", pts=[[round(p[0], 4), round(p[1], 4)] for p in pts]))
    return _line(self, kind, pts, lid, *a, **kw)
lib_draw.Sheet.sym, lib_draw.Sheet.line = sym, line
sys.argv = [GEN, os.path.join(OUT, "gen")]
try:
    runpy.run_path(GEN, run_name="__main__")
except SystemExit:
    pass
R = REC["D-300"]
def dbox(p, b):
    dx = max(b[0] - p[0], 0, p[0] - b[2]); dy = max(b[1] - p[1], 0, p[1] - b[3]); return math.hypot(dx, dy)
def dseg(p, a, b):
    ax, ay = a; bx, by = b; L2 = (bx - ax) ** 2 + (by - ay) ** 2
    t = 0 if L2 == 0 else max(0, min(1, ((p[0] - ax) * (bx - ax) + (p[1] - ay) * (by - ay)) / L2))
    return math.hypot(p[0] - ax - t * (bx - ax), p[1] - ay - t * (by - ay))
syms = [s for s in R["symbols"] if s["tag"]]
adj = collections.defaultdict(set); dangling = []
for i, l in enumerate(R["lines"]):
    for end in (l["pts"][0], l["pts"][-1]):
        best = min(((dbox(end, s["bbox"]), j) for j, s in enumerate(syms)), default=(9, None))
        if best[0] <= TOL:
            adj[("L", i)].add(("S", best[1])); adj[("S", best[1])].add(("L", i))
        else:
            hit = False
            for k, m in enumerate(R["lines"]):
                if k == i: continue
                if any(dseg(end, m["pts"][q], m["pts"][q + 1]) <= JTOL for q in range(len(m["pts"]) - 1)):
                    adj[("L", i)].add(("L", k)); adj[("L", k)].add(("L", i)); hit = True
            if not hit: dangling.append(dict(line=i, id=l["id"], kind=l["kind"], end=end))
def sym_edges(only_ids=None):
    """symbol pairs joined through line nodes only (no other symbol between)."""
    E = collections.defaultdict(set)
    for j in range(len(syms)):
        seen = set(); stack = [n for n in adj[("S", j)] if only_ids is None or R["lines"][n[1]]["id"] in only_ids]
        while stack:
            n = stack.pop()
            if n in seen: continue
            seen.add(n)
            for m in adj[n]:
                if m[0] == "S" and m[1] != j: E[j].add((m[1], R["lines"][n[1]]["id"], R["lines"][n[1]]["kind"]))
                elif m[0] == "L" and (only_ids is None or R["lines"][m[1]]["id"] in only_ids): stack.append(m)
    return E
E = sym_edges()
tag = lambda j: syms[j]["tag"]
edges = sorted({tuple(sorted((tag(a), tag(b)))) + (lid, kind) for a in E for (b, lid, kind) in E[a]})
def path_through(src, dst, via, only_ids=None):
    Ex = sym_edges(only_ids) if only_ids else E
    idx = collections.defaultdict(list)
    for j, s in enumerate(syms): idx[s["tag"]].append(j)
    for s0 in idx[src]:
        stack = [(s0, [src])]
        while stack:
            j, p = stack.pop()
            for (b, lid, kind) in Ex[j]:
                t = tag(b)
                if t in p: continue
                if t == dst and (via is None or via in p): return p + [t]
                if t != dst: stack.append((b, p + [t]))
    return None
# R1 coverage against the published record
pub = json.load(open("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/D-300.json"))
def norm(t): return re.sub(r"\s*(\(.*?\)|FC|trace heat)\s*", " ", t).strip()
want = sorted({norm(t["text"]) for t in pub["texts"] if t.get("role") == "tag" and not re.fullmatch(r"[A-Z]{1,4}|\d+", t["text"].strip())})
have = {norm(s["tag"]) for s in syms}
missing = [w for w in want if w not in have]
k1 = path_through("P-CD-Gn", "TK-NS-Gn", "UV-CD-Gn", only_ids={"CD-Gn-02"})
k2 = path_through("LCV-SP-208", "TK-W-RES", None)
k3a = path_through("P-W-RES", "CV-W-RES", None)
k3b = any(R["lines"][n[1]]["kind"] == "W" for j, s in enumerate(syms) if s["tag"] == "CV-W-RES" for n in adj[("S", j)])
rules = dict(R1=dict(pass_=not missing, wanted=len(want), missing=missing),
             R2=dict(pass_=bool(k1 and k2 and k3a and k3b), K1=k1, K2=k2, K3=[k3a, k3b]),
             R4=dict(dangling=len(dangling), edges=len(edges)))
reg = dict(sheet="D-300", rev="EG", generator=GEN, tolerance_in=TOL, note="Every edge is derived from drawing geometry, not reviewed.",
           components=[dict(tag=s["tag"], type=s["type"], bbox=s["bbox"]) for s in syms],
           lines=R["lines"], edges=[dict(a=a, b=b, line=lid, kind=k, status="derived from drawing geometry, not reviewed") for a, b, lid, k in edges],
           dangling=dangling)
json.dump(reg, open(os.path.join(OUT, "register_D300.json"), "w"), indent=1)
json.dump(rules, open(os.path.join(OUT, "rules.json"), "w"), indent=1, default=str)
print(json.dumps({k: (v.get("pass_") if "pass_" in v else v) for k, v in rules.items()}))
