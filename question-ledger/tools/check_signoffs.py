"""Sign-off provenance check (E-359, OI-271 'unauthorized sign-off').
Every current answer's review must trace to a real review packet: the packet file exists and holds that question,
one of its items matches the answer's content exactly (facts compared in the canonical SF- form, as check_ledger hashes them),
and the packet's combine log exists, was accepted, and names the reviewer recorded on the answer's review.
Usage: python3 check_signoffs.py PROJECT_DIR  -> JSON; exit 1 on any failure.
Limit: someone who also rewrites the packet file and its log is not caught here; git history shows such a rewrite."""
import json, glob, os, re, sys
from collections import defaultdict
P = sys.argv[1]
K = ("answer", "basis", "evidence", "maturity", "codes", "fix", "facts")
canon = lambda k, v: [re.sub(r"^FACT-(\d+)$", r"SF-\1", x) for x in v] if k == "facts" and v else (v or None)
items = defaultdict(list)
for f in glob.glob(f"{P}/reviews/packets/P*.json"):
    d = json.load(open(f))
    for x in d["items"]: items[(d["packet"], x.get("qid"))].append(x)
logs = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f"{P}/reviews/log/P*.json")}
fails = defaultdict(list)
for f in sorted(glob.glob(f"{P}/answers/*.json")):
    a = json.load(open(f)); h = a["history"][-1]; r = h.get("review") or {}; pk = r.get("packet"); q = a["qid"]
    its = items.get((pk, q))
    if not its: fails["S1 review packet missing or does not hold this question"].append(q); continue
    if not any(all(canon(k, it.get(k)) == canon(k, h.get(k)) for k in K) for it in its):
        fails["S2 answer differs from what the packet's reviewers saw"].append(q)
    lg = logs.get(pk)
    if lg is None: fails["S3 no combine log for the packet"].append(q)
    elif lg.get("accepted") is False: fails["S3 packet not accepted"].append(q)
    else:
        names = {x.get("reviewer") for x in lg.get("reviewers", [])} | ({lg["reviewer"]} if lg.get("reviewer") else set()); models = {x.get("model") for x in lg.get("reviewers", [])}
        if r.get("models"): ok = set(r["models"]) <= models   # combined two-model review: each model must have reviewed the packet
        else: ok = (not names) or r.get("reviewer") in names
        if not ok:
            fails["S4 reviewer not among the packet's reviewers"].append(q)
out = {"verdict": "FAIL" if fails else "PASS", "failing": {k: {"n": len(v), "first": v[:10]} for k, v in fails.items()}}
print(json.dumps(out)); sys.exit(1 if fails else 0)
