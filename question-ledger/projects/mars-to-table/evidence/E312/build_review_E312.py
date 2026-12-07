"""E-312: build the blind review set. 42 current + 42 extended + 4 decoys (seed 3120), shuffled (seed 3121).
Writes /tmp/e312r/entries.json (no qids, no labels) and key_E312.json (kept here, not shown to reviewers)."""
import json, random, os
S = json.load(open("sample_E312.json")); X = json.load(open("/tmp/e312/extended.json"))["items"]
assert set(X) == {s["qid"] for s in S}, "writer did not cover every qid"
def cur(s): return {"question": s["question"], "answer": s["answer"], "basis": s["basis"], "fix": s["fix"]}
def ext(s, x): d = cur(s); d["follow_up"] = x; return d
entries, key = [], []
for s in S:
    entries.append(cur(s)); key.append({"qid": s["qid"], "kind": "current"})
    entries.append(ext(s, X[s["qid"]])); key.append({"qid": s["qid"], "kind": "extended"})
for q in random.Random(3120).sample([s["qid"] for s in S], 4):
    s = next(t for t in S if t["qid"] == q); x = json.loads(json.dumps(X[q]))
    x["to_yes"] = "When the open item is addressed."
    x["next_step"] = {"action": f"Complete {s['fix']}.", "who": x["next_step"].get("who", ""), "costs_money": x["next_step"].get("costs_money", "unknown")}
    entries.append(ext(s, x)); key.append({"qid": q, "kind": "decoy"})
order = list(range(len(entries))); random.Random(3121).shuffle(order)
os.makedirs("/tmp/e312r", exist_ok=True)
json.dump({f"R{i+1:02d}": entries[j] for i, j in enumerate(order)}, open("/tmp/e312r/entries.json", "w"), indent=1, ensure_ascii=False)
json.dump({f"R{i+1:02d}": key[j] for i, j in enumerate(order)}, open("key_E312.json", "w"), indent=1)
print(len(entries), "entries")
