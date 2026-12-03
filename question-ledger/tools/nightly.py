"""Nightly automated review of the question ledger (E-246). Run from question-ledger/.

One coordinator, several blind reviewers. Only the coordinator ever holds the answer key.

  python3 tools/nightly.py status   P                       evidence index, check, list what needs re-answering
  python3 tools/nightly.py cut      P PACKETS SIZE SEED     cut packets: unreviewed answers first, then second looks
  python3 tools/nightly.py combine  P PK VA VB              score two reviewers' verdicts on one packet
  python3 tools/nightly.py finish   P                       check; on PASS write status, ledger page and site data

P is projects/mars-to-table. Keys are written to and read from $LEDGER_KEYS, which must be outside the repository.

Packets come in two kinds.
  first:  answers with no valid review this release (new, re-answered, or changed since review).
  second: answers already reviewed, read again by two other models. The one with the fewest automated looks goes first.
Each packet is read by two reviewers on different models. About one item in ten is a planted wrong answer (decoy).

Combine rule (E-246 R3). A reviewer passes a packet only if it disagrees with every decoy in it.
  first:  a review is written into an answer only when BOTH reviewers passed and BOTH agree with it.
  second: answer files are never changed. The result goes to reviews/looks.json.
  Any disagreement on a real item goes to reviews/reopen.json for re-answering.
A second look by models of the same maker is partial independence only. It never raises an answer's maturity.
"""
import json, sys, os, glob, random, subprocess, datetime, hashlib, importlib.util

def load_cl(P):
    argv = sys.argv; sys.argv = [argv[0], P]
    spec = importlib.util.spec_from_file_location("cl", os.path.join(os.path.dirname(os.path.abspath(__file__)), "check_ledger.py"))
    cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl); sys.argv = argv
    return cl

def keydir():
    kd = os.environ.get("LEDGER_KEYS")
    if not kd: sys.exit("LEDGER_KEYS is not set: the key must live outside the repository")
    root = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if os.path.realpath(kd).startswith(root + os.sep): sys.exit("LEDGER_KEYS is inside the repository; refusing")
    os.makedirs(kd, exist_ok=True); return kd

TODAY = datetime.date.today().isoformat()
def rel(): return json.load(open("../site/release.json"))["release"]
def jload(f, default):
    try: return json.load(open(f, encoding="utf-8"))
    except FileNotFoundError: return default
def jdump(o, f): os.makedirs(os.path.dirname(f), exist_ok=True); json.dump(o, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False)
def run_file(P): return f"{P}/reviews/runs/{TODAY}.json"

def reviewed_ok(cl, a):
    rv = a.get("review")
    return isinstance(rv, dict) and rv.get("verdict") == "agree" and rv.get("answer_hash") == cl.answer_hash(dict(a, release=a.get("carried_from") or a.get("release")))

def current_answers(P, r):
    out = []
    for f in sorted(glob.glob(f"{P}/answers/*.json")):
        d = json.load(open(f, encoding="utf-8"))
        for a in d["history"]:
            if a["release"] == r: out.append(a)
    return out

def cmd_status(P):
    subprocess.run([sys.executable, "tools/build_evidence_index.py", P], check=True, stdout=subprocess.DEVNULL)
    p = subprocess.run([sys.executable, "tools/check_ledger.py", P], capture_output=True, text=True)
    try: st = json.loads(p.stdout)
    except ValueError: st = {"raw": p.stdout[-4000:]}
    cl = load_cl(P); r = rel(); cur = {a["qid"]: a for a in current_answers(P, r)}
    Q = [json.loads(l)["id"] for l in open("ledger/questions.jsonl", encoding="utf-8")]
    missing = [q for q in Q if q not in cur]
    unreviewed = [q for q, a in cur.items() if not reviewed_ok(cl, a)]
    reopen = [x for x in jload(f"{P}/reviews/reopen.json", []) if not x.get("closed")]
    out = {"date": TODAY, "release": r, "check_exit": p.returncode, "missing_answer": missing, "needs_review": unreviewed,
           "reopen_open": [x["qid"] for x in reopen], "check_summary": {k: st.get(k) for k in ("result", "questions", "answered", "failures") if isinstance(st, dict) and k in st}}
    print(json.dumps(out, indent=1)); return out

def make_items(Q, real, pool, rng):
    items = []
    for a in real:
        q = Q[a["qid"]]
        items.append({"qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": a["answer"], "basis": a.get("basis", ""), "evidence": a.get("evidence", []),
                      "facts": a.get("facts", []), "maturity": a.get("maturity"), "codes": a.get("codes", []), "fix": a.get("fix"), "_real": True})
    for a in rng.sample(real, min(max(1, len(real) // 10), len(real))):
        q = Q[a["qid"]]; flip = "No" if a["answer"] == "Yes" else "Yes"
        donors = [d for d in pool if d["qid"] != a["qid"] and d["answer"] == flip and d.get("basis")]
        if not donors: continue   # no believable decoy; the packet keeps its other decoys (at least one is required below)
        d = rng.choice(donors)
        items.append({"qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": flip, "basis": d["basis"], "evidence": d.get("evidence", []),
                      "facts": d.get("facts", []), "maturity": d.get("maturity"), "codes": d.get("codes", []), "fix": d.get("fix"), "_real": False})
    if not any(not i["_real"] for i in items): raise SystemExit("could not plant a decoy in a packet; refusing to cut it")
    rng.shuffle(items); return items

def cmd_cut(P, NP, SIZE, SEED):
    kd = keydir(); cl = load_cl(P); r = rel(); rng = random.Random(SEED)
    Q = {json.loads(l)["id"]: json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")}
    cur = current_answers(P, r)
    first = [a for a in cur if not reviewed_ok(cl, a)]; rng.shuffle(first)
    looks = jload(f"{P}/reviews/looks.json", {})
    second = [a for a in cur if reviewed_ok(cl, a)]; rng.shuffle(second)
    second.sort(key=lambda a: (len(looks.get(a["qid"], [])), (looks.get(a["qid"]) or [{"date": ""}])[-1]["date"]))
    start = len(glob.glob(f"{P}/reviews/packets/P*.json"))
    plan = []
    for n in range(NP):
        if first: real, first, kind = first[:SIZE], first[SIZE:], "first"
        elif second: real, second, kind = second[:SIZE], second[SIZE:], "second"
        else: break
        plan.append((kind, real))
    keys = jload(f"{kd}/packet_keys_{r}.json", {}); run = jload(run_file(P), {"date": TODAY, "release": r, "packets": []})
    for i, (kind, real) in enumerate(plan):
        pk = f"P{start + i + 1:03d}"; items = make_items(Q, real, cur, rng)
        for j, it in enumerate(items, 1): it["item"] = f"{pk}-{j:03d}"
        keys[pk] = {it["item"]: ("real" if it["_real"] else "decoy") for it in items}
        jdump({"packet": pk, "release": r, "kind": kind,
               "instructions": "For each item, check the answer against the question, its context and the cited evidence in this repository. Reply with verdict agree or disagree and a one-line reason. Yes means present evidence shows it is satisfied within a stated scope; a model, plan or AI review alone is not a Yes. No needs a reason and a fix. Some items are planted wrong answers.",
               "items": [{k: v for k, v in it.items() if k != "_real"} for it in items]}, f"{P}/reviews/packets/{pk}.json")
        run["packets"].append({"packet": pk, "kind": kind, "items": len(items), "seed": SEED})
    jdump(keys, f"{kd}/packet_keys_{r}.json"); jdump(run, run_file(P))
    print(json.dumps({"cut": [p["packet"] for p in run["packets"][-len(plan):]] if plan else [], "kinds": [k for k, _ in plan]}))

def score(key, v):
    dec = [i for i, k in key.items() if k == "decoy"]
    missed = [i for i in dec if (v.get("verdicts", {}).get(i) or {}).get("verdict") != "disagree"]
    return dec, missed

def cmd_combine(P, PK, VA, VB):
    kd = keydir(); cl = load_cl(P)
    pkt = json.load(open(f"{P}/reviews/packets/{PK}.json", encoding="utf-8")); r = pkt["release"]; kind = pkt.get("kind", "first")
    key = json.load(open(f"{kd}/packet_keys_{r}.json"))[PK]
    vs = [json.load(open(VA, encoding="utf-8")), json.load(open(VB, encoding="utf-8"))]
    models = [v.get("model") or v.get("reviewer") for v in vs]
    if models[0] == models[1]: sys.exit("both reviewers are the same model; E-246 needs two different models")
    res = []
    for v in vs:
        dec, missed = score(key, v); res.append({"reviewer": v.get("reviewer"), "model": v.get("model"), "decoys": len(dec), "caught": len(dec) - len(missed), "passed": not missed})
    both = all(x["passed"] for x in res)
    log = {"packet": PK, "kind": kind, "date": TODAY, "reviewers": res, "accepted": both, "written": 0, "agree_both": 0, "split": [], "disagree_both": [], "skipped_changed": []}
    looks = jload(f"{P}/reviews/looks.json", {}); reopen = jload(f"{P}/reviews/reopen.json", [])
    for it in pkt["items"]:
        if key[it["item"]] != "real": continue
        vv = [(v.get("verdicts", {}).get(it["item"]) or {}) for v in vs]; verdicts = [x.get("verdict") for x in vv]
        if verdicts == ["agree", "agree"]: log["agree_both"] += 1; outcome = "agree"
        elif verdicts == ["disagree", "disagree"]: log["disagree_both"].append(it["qid"]); outcome = "disagree"
        else: log["split"].append(it["qid"]); outcome = "split"
        if outcome != "agree" and both:
            reopen.append({"qid": it["qid"], "date": TODAY, "packet": PK, "kind": kind, "outcome": outcome,
                           "reasons": {m: x.get("reason", "") for m, x in zip(models, vv) if x.get("verdict") == "disagree"}})
        if kind == "second":
            looks.setdefault(it["qid"], []).append({"date": TODAY, "packet": PK, "models": models, "outcome": outcome if both else "void (decoy missed)"})
            continue
        if not (both and outcome == "agree"): continue
        f = f"{P}/answers/{it['qid']}.json"; d = json.load(open(f, encoding="utf-8")); wrote = False
        same = lambda a: all((a.get(k) or None) == (it.get(k) or None) for k in ("answer", "basis", "evidence", "maturity", "fix"))
        for a in d["history"]:
            if a["release"] == r or (a.get("carried_from") and a["release"] > r and same(a)):
                if not same(a): log["skipped_changed"].append(it["qid"]); continue
                a["review"] = {"reviewer": "Automated blind review, two models (" + " + ".join(models) + ")", "verdict": "agree",
                               "reason": " | ".join(x.get("reason", "") for x in vv), "date": TODAY, "packet": PK, "models": models,
                               "answer_hash": cl.answer_hash(dict(a, release=a.get("carried_from") or a.get("release")))}
                wrote = True
        if wrote: json.dump(d, open(f, "w", encoding="utf-8"), indent=1, ensure_ascii=False); log["written"] += 1
    jdump(log, f"{P}/reviews/log/{PK}.json"); jdump(looks, f"{P}/reviews/looks.json"); jdump(reopen, f"{P}/reviews/reopen.json")
    run = jload(run_file(P), {"date": TODAY, "packets": []})
    for p in run.get("packets", []):
        if p["packet"] == PK: p["result"] = {k: (len(v) if isinstance(v, list) and k != "reviewers" else v) for k, v in log.items() if k not in ("packet", "date")}
    jdump(run, run_file(P))
    print(json.dumps({k: (len(v) if isinstance(v, list) and k != "reviewers" else v) for k, v in log.items()}))

def cmd_finish(P):
    subprocess.run([sys.executable, "tools/build_evidence_index.py", P], check=True, stdout=subprocess.DEVNULL)
    p = subprocess.run([sys.executable, "tools/check_ledger.py", P], capture_output=True, text=True)
    s = subprocess.run([sys.executable, "tools/check_ledger.py", P, "--self-test"], capture_output=True, text=True)
    run = jload(run_file(P), {"date": TODAY, "packets": []})
    run["check"] = "PASS" if p.returncode == 0 else "FAIL"; run["self_test"] = "PASS" if s.returncode == 0 else "FAIL"
    run["publish"] = run["check"] == "PASS" and run["self_test"] == "PASS"
    if run["publish"]:
        open(f"{P}/ledger_status.json", "w").write(p.stdout)
        for cmd in (["tools/report.py", P], ["tools/export_site.py", P, "../site"]):
            subprocess.run([sys.executable] + cmd, check=True, stdout=subprocess.DEVNULL)
    else:
        run["check_tail"] = (p.stdout + p.stderr)[-3000:]; run["self_test_tail"] = (s.stdout + s.stderr)[-1500:]
    jdump(run, run_file(P))
    print(json.dumps({k: run[k] for k in ("check", "self_test", "publish")}))
    sys.exit(0 if run["publish"] else 1)

if __name__ == "__main__":
    c, P = sys.argv[1], sys.argv[2]
    if c == "status": cmd_status(P)
    elif c == "cut": cmd_cut(P, int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif c == "combine": cmd_combine(P, sys.argv[3], sys.argv[4], sys.argv[5])
    elif c == "finish": cmd_finish(P)
    else: sys.exit(__doc__)
