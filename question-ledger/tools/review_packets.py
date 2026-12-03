"""Make blind review packets. Each packet holds real answers plus planted wrong answers (decoys)
made by flipping a real answer (Yes <-> No) and giving it a plausible but unsupported basis.
The reviewer is not told which items are decoys. A packet's 'agree' verdicts are accepted only if
the reviewer disagrees with every decoy in it (rule R-DEC). The key (which items are decoys) is
written separately and never shown to the reviewer.
Usage: python3 tools/review_packets.py projects/mars-to-table SIZE SEED"""
import json, sys, glob, random, os, importlib.util
# 2026-12-03 (E-246, OI-320): SUPERSEDED by tools/nightly.py cut. This tool plants each decoy next to the real answer to the
# same question, which makes it easier to spot. Kept for the record; it refuses to run unless LEDGER_ALLOW_PAIRED_DECOYS=1.
if os.environ.get("LEDGER_ALLOW_PAIRED_DECOYS") != "1": sys.exit("review_packets.py is superseded by tools/nightly.py cut (E-246, OI-320)")
P, SIZE, SEED = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
_argv = sys.argv; sys.argv = [sys.argv[0], P]
spec = importlib.util.spec_from_file_location("cl", os.path.join(os.path.dirname(__file__), "check_ledger.py"))
cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl); sys.argv = _argv
def reviewed_ok(a):   # 2026-12-01: an answer whose review is void (changed since review) goes back into a packet
    rv = a.get("review")
    return bool(rv) and rv.get("verdict") == "agree" and rv.get("answer_hash") == cl.answer_hash(dict(a, release=a.get("carried_from") or a.get("release")))
rel = json.load(open("../site/release.json"))["release"]
Q = {json.loads(l)["id"]: json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")}
todo = []
for f in sorted(glob.glob(f"{P}/answers/*.json")):
    d = json.load(open(f))
    for a in d["history"]:
        if a["release"] == rel and not reviewed_ok(a): todo.append(a)
rng = random.Random(SEED); rng.shuffle(todo)
START = len(glob.glob(f"{P}/reviews/packets/P*.json"))
os.makedirs(f"{P}/reviews/packets", exist_ok=True)
keys = {}
for n in range(0, len(todo), SIZE):
    real = todo[n:n + SIZE]; nd = max(1, len(real) // 10)
    items = []
    for a in real:
        q = Q[a["qid"]]
        items.append({"item": None, "qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": a["answer"], "basis": a.get("basis", ""), "evidence": a.get("evidence", []), "facts": a.get("facts", []), "maturity": a.get("maturity"), "codes": a.get("codes", []), "fix": a.get("fix"), "_real": True})
    for a in rng.sample(real, min(nd, len(real))):
        q = Q[a["qid"]]; flip = "No" if a["answer"] == "Yes" else "Yes"
        # 2026-12-01: reviewers spotted the old two stock sentences as decoys. A decoy now borrows the answer, basis,
        # evidence and fix of a real answer to a different question with the opposite answer, so it reads like a real one.
        donors = [d for d in todo if d["qid"] != a["qid"] and d["answer"] == flip and d.get("basis")]
        d = rng.choice(donors) if donors else None
        if d:
            items.append({"item": None, "qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": flip, "basis": d["basis"],
                          "evidence": d.get("evidence", []), "facts": d.get("facts", []), "maturity": d.get("maturity"), "codes": d.get("codes", []), "fix": d.get("fix"), "_real": False})
        else:
            items.append({"item": None, "qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": flip,
                          "basis": ("The record shows this is satisfied for the current design." if flip == "Yes" else "The record does not address this at all."),
                          "evidence": a.get("evidence", []), "facts": [], "maturity": "E3" if flip == "Yes" else None, "codes": [] if flip == "Yes" else ["MI"], "fix": None, "_real": False})
    rng.shuffle(items)
    pk = f"P{n // SIZE + 1 + START:03d}"
    for i, it in enumerate(items, 1): it["item"] = f"{pk}-{i:03d}"
    keys[pk] = {it["item"]: ("real" if it["_real"] else "decoy") for it in items}
    json.dump({"packet": pk, "release": rel, "instructions": "For each item, check the answer against the question, its context and the cited evidence in this repository. Reply with verdict agree or disagree and a one-line reason. Yes means present evidence shows it is satisfied within a stated scope; a model, plan or AI review alone is not a Yes. No needs a reason and a fix.", "items": [{k: v for k, v in it.items() if k != "_real"} for it in items]}, open(f"{P}/reviews/packets/{pk}.json", "w"), indent=1, ensure_ascii=False)
KD = os.environ.get("LEDGER_KEYS", f"{P}/reviews"); os.makedirs(KD, exist_ok=True)
kf = f"{KD}/packet_keys_{rel}.json"
old = json.load(open(kf)) if os.path.exists(kf) else {}
old.update(keys); json.dump(old, open(kf, "w"), indent=1)   # kept outside the repository until the review is imported
print("packets", len(keys), "items", sum(len(v) for v in keys.values()))
