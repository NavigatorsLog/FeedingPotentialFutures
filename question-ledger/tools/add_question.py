"""Add a question discovered during the work to the ledger.

Usage (run from question-ledger/):
  python3 tools/add_question.py --q "Question text ending in ?" --topic "Short topic" --origin "E-245" [--by "Claude"]

What it does:
- gives the question the next free AQ-nnnn ID (added questions never reuse Q- numbers, which belong to the source texts);
- records it in ledger/added_questions.json (the list kept for rebuilds) and appends it to ledger/questions.jsonl;
- refuses a question that repeats an existing one (same words after normalising, or word overlap 0.6 or more, the rule used
  to de-duplicate the source texts).

A new question makes the ledger check fail (L1: not answered) until it is answered for the current release and has passed
blind review. That is intended: the list grows only with questions that get answered.
AI safety gate not yet passed; human review required (DR-25)."""
import argparse, datetime, json, re

STOP = set("the a an of to and or is are be does do can was were for in on by with that this it its as at from which what whether any all each every than there their have has been not no".split())
def norm(s): return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
def stem(w): return w[:-1] if len(w) > 4 and w.endswith("s") and not w.endswith("ss") else w   # plural and singular count as one word
def toks(s): return {stem(w) for w in norm(s).split() if w not in STOP and len(w) > 2}

ap = argparse.ArgumentParser()
ap.add_argument("--q", required=True); ap.add_argument("--topic", required=True); ap.add_argument("--origin", required=True)
ap.add_argument("--by", default="Claude"); ap.add_argument("--date", default=datetime.date.today().isoformat())
a = ap.parse_args()
q = " ".join(a.q.split())
if not q.endswith("?"): raise SystemExit("A question must end with a question mark.")
Q = [json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")]
for o in Q:
    t1, t2 = toks(q), toks(o["q"])
    if norm(q) == norm(o["q"]) or (t1 and t2 and len(t1 & t2) / len(t1 | t2) >= 0.6):
        raise SystemExit(f"Repeats {o['id']}: {o['q']}")
try: added = json.load(open("ledger/added_questions.json", encoding="utf-8"))
except FileNotFoundError: added = []
try: retired = set(json.load(open("ledger/retired_ids.json"))["retired"])
except FileNotFoundError: retired = set()
used = {o["id"] for o in Q} | {x["id"] for x in added} | retired
n = max([int(i[3:]) for i in used if i.startswith("AQ-")] or [0]) + 1   # next AQ number over every ID the ledger has used
if f"AQ-{n:04d}" in used: raise SystemExit("ID clash; refusing")
rec = {"id": f"AQ-{n:04d}", "src": "ADDED", "line": None, "headings": [a.topic], "q": q, "also_at": [],
       "added": {"date": a.date, "by": a.by, "origin": a.origin}}
added.append(rec)
json.dump(added, open("ledger/added_questions.json", "w", encoding="utf-8"), indent=1, ensure_ascii=False)
with open("ledger/questions.jsonl", "a", encoding="utf-8") as f: f.write(json.dumps(rec, ensure_ascii=False) + "\n")
print(rec["id"], q)
