"""E-520: which table values move with G3's water, by table and by room. AI safety gate not yet passed; human review required (DR-25)."""
import json, glob, os, sys, collections, re
A, B, CUR = "w100", "w110", "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485/tables"
def flat(o, p=""):
    if isinstance(o, dict):
        for k, v in o.items(): yield from flat(v, f"{p}/{k}")
    elif isinstance(o, list):
        for k, v in enumerate(o): yield from flat(v, f"{p}/{v['name']}" if isinstance(v, dict) and "name" in v else f"{p}/{k}")
    else: yield p, o
def T(d): return {os.path.basename(f)[:-5]: dict(flat(json.load(open(f)))) for f in sorted(glob.glob(d + "/*.json"))}
a, b, c = T(A), T(B), T(CUR); n = 0; bad = []
for t in c:
    if t not in a: continue
    for k, v in c[t].items():
        n += 1
        if a[t].get(k) != v: bad.append((t, k, v, a[t].get(k)))
print("null run: values", n, "differ", len(bad), bad[:4]); mv = collections.defaultdict(list)
for t in a:
    for k, v in a[t].items():
        w = b[t].get(k)
        if w != v: mv[t].append((k, v, w))
other = [(t, k, v, w) for t in mv for k, v, w in mv[t] if re.search(r"/G[124](/|$|\b)", k) and not re.search(r"G3", k)]
print("moved", sum(map(len, mv.values())), "in", len(mv), "tables; G1, G2, G4 alone:", len(other), other[:6])
for t in mv: print(f"{t}: {len(mv[t])}", [(k, v if not isinstance(v, float) else round(v, 4), w if not isinstance(w, float) else round(w, 4)) for k, v, w in mv[t][:int(sys.argv[1]) if len(sys.argv) > 1 else 5]])
json.dump(dict(null=[n, len(bad)], moved={t: [list(x) for x in v] for t, v in mv.items()}, others=[list(x) for x in other]), open("tables_diff_E520.json", "w"), indent=1, default=str)
