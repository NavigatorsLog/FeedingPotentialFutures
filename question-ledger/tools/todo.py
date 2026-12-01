"""List questions still unanswered for the current release, in ledger order. Usage: python3 tools/todo.py projects/mars-to-table N"""
import json, sys, glob, os
P, N = sys.argv[1], int(sys.argv[2])
rel = json.load(open("../site/release.json"))["release"]
done = set()
for f in glob.glob(f"{P}/answers/*.json"):
    d = json.load(open(f))
    if any(h["release"] == rel for h in d["history"]): done.add(d["qid"])
last = None; n = 0
for l in open("ledger/questions.jsonl", encoding="utf-8"):
    q = json.loads(l)
    if q["id"] in done: continue
    h = " > ".join(q["headings"][-2:])[:80]
    if h != last: print("##", h); last = h
    print(q["id"], q["q"]); n += 1
    if n >= N: break
