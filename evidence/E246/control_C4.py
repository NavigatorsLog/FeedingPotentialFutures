"""E-246 C4 and an end-to-end positive control on a scratch copy (/tmp/scr2) of the current repository.
Run from /tmp/scr2/question-ledger with LEDGER_KEYS set."""
import json, os, subprocess, sys, hashlib, collections
P = "projects/mars-to-table"; qj = "../site/assets/data/questions.json"; KD = os.environ["LEDGER_KEYS"]
H = lambda f: hashlib.sha256(open(f, "rb").read()).hexdigest()
run = lambda *a: subprocess.run([sys.executable, "tools/nightly.py", *a], capture_output=True, text=True)
out = {}
h0 = H(qj); bad = f"{P}/answers/ZZ-PLANT.json"
json.dump({"qid": "ZZ-PLANT", "history": [{"qid": "ZZ-PLANT", "answer": "Maybe", "release": json.load(open("../site/release.json"))["release"]}]}, open(bad, "w"))
p = run("finish", P); out["C4_planted_bad_answer"] = {"exit": p.returncode, "site_data_unchanged": H(qj) == h0, "pass": p.returncode == 1 and H(qj) == h0}
os.remove(bad)
c = run("cut", P, "1", "64", "7"); cut = json.loads(c.stdout); pk = cut["cut"][0]
pkt = json.load(open(f"{P}/reviews/packets/{pk}.json")); dup = [q for q, n in collections.Counter(i["qid"] for i in pkt["items"]).items() if n > 1]
out["fix2_no_question_twice"] = {"cut": cut, "duplicates": dup, "pass": not dup}
rel = pkt["release"]; key = json.load(open(f"{KD}/packet_keys_{rel}.json"))[pk]
for m in ("opus", "sonnet"):
    json.dump({"packet": pk, "reviewer": f"control {m}", "model": m, "verdicts": {i: {"verdict": "agree" if k == "real" else "disagree", "reason": "control"} for i, k in key.items()}}, open(f"/tmp/v2_{m}.json", "w"))
cb = run("combine", P, pk, "/tmp/v2_opus.json", "/tmp/v2_sonnet.json"); r = json.loads(cb.stdout)
out["combine"] = {"result": {k: r[k] for k in ("accepted", "written", "agree_both", "first_looks")}, "pass": r["accepted"] and r["written"] == r["first_looks"] == 1}
p = run("finish", P); d = json.load(open(qj))
out["positive_end_to_end"] = {"exit": p.returncode, "stdout": p.stdout.strip(), "automation": d.get("automation"), "decoys": d.get("decoys"), "pass": p.returncode == 0 and bool(d.get("automation"))}
print(json.dumps(out, indent=1)); print("ALL PASS" if all(v["pass"] for v in out.values()) else "SOME FAILED")
