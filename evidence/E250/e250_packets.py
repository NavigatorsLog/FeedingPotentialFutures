"""E-250: the same 24 real answers plus 6 planted answers in two orders, both in the adopted E-249 format.
  A (random): items shuffled, as nightly packets are now.
  B (grouped): items clustered into 3 topic groups by text similarity, each group headed by its top words, related
     answers next to each other.
Planted answers use tools/review_format.py (K1 rank band 6 to 20 after P120, K2, K3), two of each.
Usage (from question-ledger/): python3 e250_packets.py OUTDIR KEYDIR SEED"""
import json, sys, os, glob, random, importlib.util, collections
OUT, KD, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3])
P = "projects/mars-to-table"; sys.argv = [sys.argv[0], P]
spec = importlib.util.spec_from_file_location("cl", "tools/check_ledger.py"); cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)
spec2 = importlib.util.spec_from_file_location("rf", "tools/review_format.py"); rf = importlib.util.module_from_spec(spec2); spec2.loader.exec_module(rf)
F = rf.Format(cl, P); rel = cl.rel; rng = random.Random(SEED)
Q = {json.loads(l)["id"]: json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")}
cur = {}
for f in sorted(glob.glob(f"{P}/answers/*.json")):
    d = json.load(open(f, encoding="utf-8")); a = [x for x in d["history"] if x["release"] == rel][-1]; cur[a["qid"]] = a
reopen = {x["qid"] for x in json.load(open(f"{P}/reviews/reopen.json")) if not x.get("closed")}
def ok(a):
    rv = a.get("review"); return isinstance(rv, dict) and rv.get("verdict") == "agree" and rv.get("answer_hash") == cl.answer_hash(dict(a, release=a.get("carried_from") or a.get("release")))
# exclude answers already read in E-249 so this is a fresh sample
seen = {k["qid"] for k in json.load(open("../evidence/E249/E249_key_released_after_scoring.json")).values()}
pool = sorted(q for q, a in cur.items() if ok(a) and q not in reopen and q not in seen)
sample = rng.sample(pool, 24)
rest = [q for q in pool if q not in set(sample)]; rng.shuffle(rest)
decoys = []; need = collections.Counter({"K1": 2, "K2": 2, "K3": 2})
for q in rest:
    if sum(need.values()) == 0: break
    for kind in [k for k in ("K1", "K2", "K3") if need[k] > 0]:
        r = F.decoy(cur[q], kind, rng, Q[q]["q"])
        if r: decoys.append((kind, r[1], r[0])); need[kind] -= 1; break
assert len(decoys) == 6, decoys
def item(a):
    q = Q[a["qid"]]
    it = {"qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": a["answer"], "basis": a.get("basis", ""), "evidence": a.get("evidence", []),
          "facts": a.get("facts", []), "maturity": a.get("maturity"), "codes": a.get("codes") or [], "fix": a.get("fix")}
    return F.enrich(it, a, q["q"])
entries = [("real", None, cur[q]) for q in sample] + [("decoy", (k, c), d) for k, c, d in decoys]
rng.shuffle(entries)
ids = {id(e): f"E250-{i:03d}" for i, e in enumerate(entries, 1)}
# topic groups: farthest-first seeds, then nearest seed by cosine over question, context and basis
vecs = [F.vec(Q[a["qid"]]["q"] + " " + " ".join(Q[a["qid"]].get("headings", [])) + " " + a.get("basis", "")) for _, _, a in entries]
seeds = [rng.randrange(len(entries))]
while len(seeds) < 3:
    seeds.append(max(range(len(entries)), key=lambda i: min(1 - F.cos(vecs[i], vecs[s]) for s in seeds)))
grp = [max(range(3), key=lambda g: F.cos(vecs[i], vecs[seeds[g]])) for i in range(len(entries))]
def label(g):
    c = collections.Counter(w for i in range(len(entries)) if grp[i] == g for w in set(F.toks(Q[entries[i][2]["qid"]]["q"])))
    return ", ".join(w for w, _ in c.most_common(4))
os.makedirs(OUT, exist_ok=True); os.makedirs(KD, exist_ok=True)
A = {"packet": "E250-A", "release": rel, "items": []}
for e in entries: it = item(e[2]); it["item"] = ids[id(e)]; A["items"].append(it)
B = {"packet": "E250-B", "release": rel, "groups": []}
for g in range(3):
    members = [i for i in range(len(entries)) if grp[i] == g]
    members.sort(key=lambda i: -F.cos(vecs[i], vecs[seeds[g]]))
    its = []
    for i in members: it = item(entries[i][2]); it["item"] = ids[id(entries[i])]; its.append(it)
    B["groups"].append({"group": f"Group {g + 1}: {label(g)}", "items": its})
json.dump(A, open(f"{OUT}/E250_A.json", "w"), indent=1, ensure_ascii=False)
json.dump(B, open(f"{OUT}/E250_B.json", "w"), indent=1, ensure_ascii=False)
key = {ids[id(e)]: ({"kind": "real", "qid": e[2]["qid"]} if e[0] == "real" else {"kind": "decoy", "type": e[1][0], "change": e[1][1], "qid": e[2]["qid"]}) for e in entries}
json.dump(key, open(f"{KD}/E250_key.json", "w"), indent=1)
fields = ("answer", "basis", "evidence", "facts", "maturity", "codes", "fix")
ctl = [{"qid": d["qid"], "kind": k, "changed": [f for f in fields if (cur[d["qid"]].get(f) or None) != (d.get(f) or None)]} for k, c, d in decoys]
json.dump(ctl, open(f"{OUT}/E250_decoy_control.json", "w"), indent=1)
print(json.dumps({"real": 24, "decoys": [(k, c) for k, c, _ in decoys], "groups": [len(g["items"]) for g in B["groups"]], "labels": [g["group"] for g in B["groups"]], "control": ctl}, ensure_ascii=False))
