"""E-311 sweep preparation. Population: every No answer with a named fix at release 2026-12-06-RevEG-E-310.
Shuffle with seed 311; batches of 80; each batch gets 6 decoys (a real answer from the same batch's neighbours is
NOT used: decoys are drawn from the population with seed 3110 and their fix replaced by an open item sharing no
TF-IDF term with the question and reason). Items in a batch are shuffled with seed 311 + batch number.
Writes /tmp/sweep/Bnn/items.json, /tmp/sweep/open_items.txt, /tmp/sweep/INSTRUCTIONS.md and keys to ./keys/."""
import json, random, re, os, glob
from sklearn.feature_extraction.text import TfidfVectorizer
L = "/home/claude/feedingpotentialfutures/question-ledger"; A = L + "/projects/mars-to-table/answers"
Q = {json.loads(l)["id"]: json.loads(l)["q"] for l in open(L + "/ledger/questions.jsonl")}
OI = {r[0]: r[1] for r in json.load(open("/home/claude/m2t_site2/site/assets/data/catalog.json"))["OpenItems"]["rows"]}
clean = lambda b: re.sub(r"\[[^\]]*\]", " ", b or "").strip()
pop = []
for f in sorted(glob.glob(A + "/*.json")):
    h = json.load(open(f))["history"][-1]
    if h["answer"] == "No" and h.get("fix") in OI: pop.append({"qid": h["qid"], "fix": h["fix"], "reason": clean(h["basis"])})
random.Random(311).shuffle(pop)
vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True).fit(list(OI.values()))
oi_terms = {k: set(vec.transform([t]).nonzero()[1]) for k, t in OI.items()}
r2 = random.Random(3110); os.makedirs("/tmp/sweep", exist_ok=True); os.makedirs("keys", exist_ok=True)
open("/tmp/sweep/open_items.txt", "w").write("\n".join(f"{k}: {v}" for k, v in OI.items()))
nb = 0
for i in range(0, len(pop), 80):
    nb += 1; chunk = pop[i:i + 80]; items = [dict(kind="real", **c) for c in chunk]
    for _ in range(6):
        while True:
            d = r2.choice(pop); qv = set(vec.transform([Q[d["qid"]] + " " + d["reason"]]).nonzero()[1])
            cands = sorted(k for k, t in oi_terms.items() if not (qv & t))
            if cands: items.append({"kind": "decoy", "qid": d["qid"], "fix": r2.choice(cands), "reason": d["reason"], "true_fix": d["fix"]}); break
    random.Random(311 + nb).shuffle(items)
    os.makedirs(f"/tmp/sweep/B{nb:02d}", exist_ok=True); pub, key = [], {}
    for j, it in enumerate(items, 1):
        rid = f"B{nb:02d}-{j:03d}"; key[rid] = it
        pub.append({"id": rid, "question": Q[it["qid"]], "answer": "No", "reason": it["reason"], "named_fix": it["fix"], "named_fix_text": OI[it["fix"]]})
    json.dump(pub, open(f"/tmp/sweep/B{nb:02d}/items.json", "w"), indent=1, ensure_ascii=False)
    json.dump(key, open(f"keys/key_B{nb:02d}.json", "w"), indent=1)
print(len(pop), "answers in", nb, "batches")
