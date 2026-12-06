"""E-310 instrument: lexical fit between a No answer and its named fix.
Usage: python3 e310_flag.py <answers_dir> <questions.jsonl> <catalog.json> <out.json>
TF-IDF (word 1-2 grams, English stop words, sublinear tf) fitted on the open-item task texts (catalog column 2).
Query = question text + answer basis with bracketed notes removed. For each No answer with a fix:
s_named = cosine(query, named item); rank = position of the named item among all items by cosine (1 = best);
s_best = best cosine. FLAG if rank > 15 and (s_named == 0 or s_best >= 2 * s_named).
Calibration labels: wherever a record's basis says "[Fix changed", the previous record's fix is a known-wrong pair
and the new record's fix a known-right pair (query uses each record's own basis)."""
import json, glob, os, re, sys
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
A, Qf, Cf, out = sys.argv[1:5]
Q = {}
for l in open(Qf):
    d = json.loads(l); Q[d["id"]] = d["q"]
C = json.load(open(Cf)); rows = C["OpenItems"]["rows"]
ids = [r[0] for r in rows]; texts = [r[1] for r in rows]
vec = TfidfVectorizer(ngram_range=(1, 2), stop_words="english", sublinear_tf=True).fit(texts)
M = vec.transform(texts)
clean = lambda b: re.sub(r"\[[^\]]*\]", " ", b or "")
def score(qid, basis, fix):
    v = vec.transform([Q.get(qid, "") + " " + clean(basis)]); s = cosine_similarity(v, M)[0]
    if fix not in ids: return None
    i = ids.index(fix); sn = float(s[i]); rank = int((s > sn).sum()) + 1; sb = float(s.max())
    return {"s_named": round(sn, 4), "rank": rank, "s_best": round(sb, 4), "best": ids[int(s.argmax())], "flag": rank > 15 and (sn == 0 or sb >= 2 * sn)}
res, labels = [], []
for f in sorted(glob.glob(os.path.join(A, "*.json"))):
    H = json.load(open(f))["history"]; h = H[-1]; qid = h["qid"]
    if h["answer"] == "No" and h.get("fix"):
        r = score(qid, h["basis"], h["fix"])
        if r: res.append(dict(qid=qid, fix=h["fix"], **r))
    for i in range(1, len(H)):
        if "[Fix changed" in (H[i].get("basis") or "") and H[i - 1].get("fix") and H[i - 1]["fix"] != H[i].get("fix"):
            w = score(qid, H[i - 1]["basis"], H[i - 1]["fix"]); ok = score(qid, H[i]["basis"], H[i]["fix"])
            if w: labels.append(dict(qid=qid, fix=H[i - 1]["fix"], label="wrong", **w))
            if ok: labels.append(dict(qid=qid, fix=H[i]["fix"], label="right", **ok))
json.dump({"answers": res, "labels": labels}, open(out, "w"), indent=1)
print(len(res), "scored;", sum(r["flag"] for r in res), "flagged;", len(labels), "labels")
