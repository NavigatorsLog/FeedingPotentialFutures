"""E-310 sampling per prereg: 20 flagged + 20 unflagged (seed 310), 4 decoys (seed 3100), shuffled; writes the blind
review folder and a key kept outside it."""
import json, random, re, os, sys
from sklearn.feature_extraction.text import TfidfVectorizer
L = "/home/claude/feedingpotentialfutures/question-ledger"
S = json.load(open("scores_E310.json"))["answers"]
C = json.load(open("/home/claude/m2t_site2/site/assets/data/catalog.json"))["OpenItems"]["rows"]
OI = {r[0]: r[1] for r in C}
Q = {json.loads(l)["id"]: json.loads(l)["q"] for l in open(L + "/ledger/questions.jsonl")}
basis = lambda q: re.sub(r"\[[^\]]*\]", " ", json.load(open(f"{L}/projects/mars-to-table/answers/{q}.json"))["history"][-1]["basis"]).strip()
rng = random.Random(310)
fl = rng.sample(sorted([s for s in S if s["flag"]], key=lambda s: s["qid"]), 20)
un = rng.sample(sorted([s for s in S if not s["flag"]], key=lambda s: s["qid"]), 20)
used = {s["qid"] for s in fl + un}
vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True).fit(list(OI.values()))
r2 = random.Random(3100); rest = sorted([s for s in S if s["qid"] not in used], key=lambda s: s["qid"]); dec = []
for s in r2.sample(rest, 40):
    qv = set(vec.transform([Q[s["qid"]] + " " + basis(s["qid"])]).nonzero()[1])
    cands = sorted(k for k, t in OI.items() if not (qv & set(vec.transform([t]).nonzero()[1])))
    if cands: dec.append({"qid": s["qid"], "fix": r2.choice(cands), "true_fix": s["fix"]})
    if len(dec) == 4: break
items = [dict(kind="flagged", qid=s["qid"], fix=s["fix"]) for s in fl] + [dict(kind="unflagged", qid=s["qid"], fix=s["fix"]) for s in un] + [dict(kind="decoy", qid=d["qid"], fix=d["fix"]) for d in dec]
random.Random(31).shuffle(items)
os.makedirs("/tmp/e310_review", exist_ok=True)
pub, key = [], {}
for i, it in enumerate(items, 1):
    rid = f"R{i:02d}"; key[rid] = it
    pub.append({"id": rid, "question": Q[it["qid"]], "answer": "No", "reason": basis(it["qid"]), "named_fix": it["fix"], "named_fix_text": OI[it["fix"]]})
json.dump(pub, open("/tmp/e310_review/items.json", "w"), indent=1, ensure_ascii=False)
open("/tmp/e310_review/open_items.txt", "w").write("\n".join(f"{k}: {v}" for k, v in OI.items()))
json.dump(key, open("key_E310.json", "w"), indent=1)
print(len(pub), "items;", sum(1 for v in key.values() if v["kind"] == "decoy"), "decoys")
