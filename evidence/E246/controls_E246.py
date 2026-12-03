"""E-246 controls C1 to C4 on a scratch copy (/tmp/scr). Run from /tmp/scr/question-ledger with LEDGER_KEYS set."""
import json, os, subprocess, sys, hashlib, glob
P = "projects/mars-to-table"; KD = os.environ["LEDGER_KEYS"]
rel = json.load(open("../site/release.json"))["release"]; keys = json.load(open(f"{KD}/packet_keys_{rel}.json"))
def verd(pk, model, miss_decoy=False, split_item=None):
    k = keys[pk]; v = {}
    missed = False
    for it, kind in sorted(k.items()):
        if kind == "decoy":
            if miss_decoy and not missed: v[it] = {"verdict": "agree", "reason": "planted miss"}; missed = True
            else: v[it] = {"verdict": "disagree", "reason": "control"}
        else:
            v[it] = {"verdict": "disagree" if it == split_item else "agree", "reason": "control"}
    f = f"/tmp/v_{pk}_{model}.json"; json.dump({"packet": pk, "reviewer": f"control {model}", "model": model, "verdicts": v}, open(f, "w")); return f
def comb(pk, a, b):
    p = subprocess.run([sys.executable, "tools/nightly.py", "combine", P, pk, a, b], capture_output=True, text=True)
    return p.returncode, (json.loads(p.stdout) if p.returncode == 0 else p.stderr.strip()[-200:])
def tree_hash(pat):
    h = hashlib.sha256()
    for f in sorted(glob.glob(pat)): h.update(open(f, "rb").read())
    return h.hexdigest()[:16]
out = {}
# C1: one model misses one decoy -> no review written
rc, r = comb("P112", verd("P112", "opus"), verd("P112", "sonnet", miss_decoy=True))
out["C1"] = {"result": r, "pass": rc == 0 and r["accepted"] is False and r["written"] == 0}
# C2: both pass decoys, split on one real item -> that item not written, reopened; the rest written
real = sorted(i for i, k in keys["P111"].items() if k == "real"); split = real[0]
rc, r = comb("P111", verd("P111", "opus"), verd("P111", "sonnet", split_item=split))
reopen = json.load(open(f"{P}/reviews/reopen.json"))
pk = json.load(open(f"{P}/reviews/packets/P111.json")); split_qid = [i["qid"] for i in pk["items"] if i["item"] == split][0]
out["C2"] = {"result": r, "pass": rc == 0 and r["accepted"] and r["written"] == r["first_looks"] - 1 and r["split"] == 1 and any(x["qid"] == split_qid for x in reopen)}
# C3: same model twice -> refused (on the unscored P113, before it is scored)
rc, r = comb("P113", verd("P113", "opus"), verd("P113", "opus"))
out["C3"] = {"result": r, "pass": rc != 0}
# fix 1: a packet is scored once
rc, r = comb("P112", verd("P112", "opus"), verd("P112", "sonnet")); out["fix1_rescore_refused"] = {"result": r, "pass": rc != 0}
# positive: P113 both perfect (second look, answer files untouched)
before = tree_hash(f"{P}/answers/*.json")
rc, r = comb("P113", verd("P113", "opus"), verd("P113", "sonnet")); after = tree_hash(f"{P}/answers/*.json")
looks = json.load(open(f"{P}/reviews/looks.json"))
out["second_look"] = {"result": r, "pass": rc == 0 and before == after and sum(1 for v in looks.values() for x in v if x["packet"] == "P113") == r["agree_both"] and not any(x["packet"] == "P112" for v in looks.values() for x in v)}
# finish should now FAIL (split item and C1 packet left unreviewed) (L9 no review): C4-like natural case, site data untouched
qj = "../site/assets/data/questions.json"; h0 = hashlib.sha256(open(qj, "rb").read()).hexdigest()
p = subprocess.run([sys.executable, "tools/nightly.py", "finish", P], capture_output=True, text=True)
out["C4_natural"] = {"exit": p.returncode, "pass": p.returncode == 1 and hashlib.sha256(open(qj, "rb").read()).hexdigest() == h0}
print(json.dumps(out, indent=1))
print("ALL PASS" if all(v.get("pass", True) for v in out.values() if isinstance(v, dict) and "pass" in v) else "SOME FAILED")
