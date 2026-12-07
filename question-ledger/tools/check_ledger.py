"""Question ledger check. Run from question-ledger/:
    python3 tools/check_ledger.py projects/mars-to-table [--release ID] [--self-test]
Fails (exit 1) unless every rule passes. Rules:
 L1 every question has an answer for the current release
 L2 answer is Yes, No or N/A; maturity E0..E7; No codes from the list; stage S0..S8
 L3 a Yes states what makes it Yes, cites evidence, gives a maturity, and says what would make it No
 L4 a No gives at least one diagnostic code and a fix (an OI that exists) or 'accepted: <reason>'
 L5 an N/A gives a reason of at least 8 words
 L6 every cited ID or file exists in the evidence index or the repository
 L7 every cited standing fact holds now; if a fact or cited evidence changed since the answer, the answer is STALE
 L8 contradictions: a Yes may not cite a fix OI that is still open; E4 or above needs a recorded test run or build;
    'tested', 'measured', 'validated' or 'proven' in a Yes needs a recorded test run
 L9 every answer has an independent review whose reviewer is not the answerer and whose verdict is 'agree'
 L10 self-test: every planted decoy answer must fail at least one rule (proves the checker is not toothless)
 L11 every question ID is used once, and no retired ID is in use (added 2026-12-03 after blind review P102)"""
import json, sys, os, re, glob, hashlib
P = sys.argv[1]; ARGS = sys.argv[2:]
cfg = json.load(open(f"{P}/config.json")); R = cfg["repo_root"]
H = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]
CODES = set("ND MI ME CT MO MF TF NT IN IF SF MA PR CO TI RC CF OP CY UN".split())
STAGES = {f"S{i}" for i in range(9)}; MAT = {f"E{i}" for i in range(8)}
TEST_WORDS = re.compile(r"\b(tested|measured|validated|proven|demonstrated in hardware)\b", re.I)
Q = [json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")]
EV = json.load(open(f"{P}/evidence_index.json"))["ids"]
rel = json.load(open(os.path.join(R, cfg["release_file"])))["release"]
if "--release" in ARGS: rel = ARGS[ARGS.index("--release") + 1]
cat = json.load(open(os.path.join(R, cfg["catalog"])))
OI_STATUS = {r[0]: r[3] for r in cat["OpenItems"]["rows"]}
def oi_open(oi): s = OI_STATUS.get(oi, ""); return bool(re.search(r"\bopen\b", re.sub(r"~~.*?~~", "", s), re.I)) and not re.search(r"\b(closed|done|decided)\b", re.sub(r"~~.*?~~", "", s), re.I)
def records(f): return json.load(open(f))["records"]
def fact_value(f):
    c = f["check"]; t = c["type"]
    if t == "empty_records": r = records(c["file"]); return (len(r) == 0, H(json.dumps(r)))
    if t == "id_count": n = sum(1 for k, v in EV.items() if k.startswith(c["prefix"]) and v["kind"] == c["kind"]); return (n == c["equals"], str(n))
    if t == "id_count_min": n = sum(1 for k, v in EV.items() if k.startswith(c["prefix"]) and v["kind"] == c["kind"]); return (n >= c["min"], "ok" if n >= c["min"] else str(n))
    if t == "json_fields": d = json.load(open(c["file"])); return (all(d.get(k) for k in c["fields"]), "ok")
    if t == "regex_in_file": return (re.search(c["pattern"], open(c["file"], encoding="utf-8").read()) is not None, "ok")
    if t == "experiments_prereg":
        rows = [r for r in cat["Experiments"]["rows"] if int(r[0][2:]) >= c["from"]]
        bad = [r[0] for r in rows if not (r[2].strip() and r[3].strip())]
        return (not bad, "ok" if not bad else ",".join(bad))
    if t == "decisions_have_decider":
        D = json.load(open(os.path.join(R, cfg["decisions"])))
        bad = [x["id"] for x in D if not (x.get("decided_by") or re.search(r"[Dd]ecided by|Christopher", x["text"]))]
        return (not bad, "ok" if not bad else ",".join(bad))
    raise ValueError(t)
FACTS = {f["id"]: f for f in json.load(open(f"{P}/facts.json"))["facts"]}
FV = {k: fact_value(f) for k, f in FACTS.items()}
tp_runs = records(f"{P}/tp_runs.json"); built = records(f"{P}/hardware_built.json")
def file_ok(ref):   # P105: a reference must name a file, not be empty, a folder, or climb out of the repository
    if not isinstance(ref, str) or not ref.strip() or ref.strip() in (".", "..") or ".." in ref.replace("\\", "/").split("/"): return False
    if os.path.isabs(ref) or re.match(r"^[A-Za-z]:", ref): return False   # P106: an absolute path leaves the repository
    if "\x00" in ref: return False   # P107: a NUL character in a reference fails L6 instead of crashing
    try:
        root = os.path.realpath(R); full = os.path.realpath(os.path.join(R, ref))
        return full.startswith(root + os.sep) and os.path.isfile(full)
    except (ValueError, OSError): return False
def ev_hash(ref):
    if ref in EV: return EV[ref]["h"]
    p = os.path.join(R, ref)
    return H(open(p, encoding="utf-8", errors="replace").read()) if os.path.isfile(p) else None
NEG = set(json.load(open("ledger/polarity.json"))["negative"]) if os.path.exists("ledger/polarity.json") else set()
def check_answer(a, qids):
    e = []; orig = a
    # 2026-12-03 (blind review P103): a field present but null, or of the wrong type, fails a named rule instead of crashing the check
    a = {k: v for k, v in a.items() if v is not None}
    for k in ("basis", "reopen_if", "fix", "answer", "maturity", "stage", "qid"):
        if k in a and not isinstance(a[k], str): e.append(f"L2 field {k} must be text"); a.pop(k)
    for k in ("codes", "evidence", "facts"):
        if k in a and not (isinstance(a[k], list) and all(isinstance(x, str) for x in a[k])): e.append(f"L2 field {k} must be a list of text"); a.pop(k)
    if "evidence_hashes" in a and not isinstance(a["evidence_hashes"], dict): e.append("L2 field evidence_hashes must be a map"); a.pop("evidence_hashes")
    if "fact_values" in a and not isinstance(a["fact_values"], dict): e.append("L2 field fact_values must be a map"); a.pop("fact_values")
    if "review" in a and not isinstance(a["review"], dict): e.append("L9 review must be a record"); a.pop("review")   # P104: a review given as text crashed the check
    if a.get("qid") in NEG and a.get("answer") in ("Yes", "No"):   # a 'No' to a problem question is the satisfied answer
        a = dict(a, answer={"Yes": "No", "No": "Yes"}[a["answer"]])
    if a.get("qid") not in qids: e.append("L1 unknown question id")
    ans = a.get("answer")
    if ans not in ("Yes", "No", "N/A"): e.append("L2 answer must be Yes, No or N/A")
    if a.get("maturity") and a["maturity"] not in MAT: e.append("L2 maturity must be E0..E7")
    if any(c not in CODES for c in a.get("codes", [])): e.append("L2 unknown diagnostic code")
    if a.get("stage") and a["stage"] not in STAGES: e.append("L2 stage must be S0..S8")
    basis = a.get("basis", "")
    if ans == "Yes":
        if len(basis.split()) < 5: e.append("L3 Yes needs a basis")
        if not a.get("evidence"): e.append("L3 Yes needs evidence")
        if a.get("maturity") not in MAT: e.append("L3 Yes needs a maturity E0..E7")
        if len(a.get("reopen_if", "").split()) < 4: e.append("L3 Yes needs reopen_if (what would make it No)")
    if ans == "No":
        if not a.get("codes"): e.append("L4 No needs a diagnostic code")
        fx = a.get("fix", "")
        if not (re.fullmatch(r"OI-\d+", fx) and fx in EV) and not fx.startswith("accepted:"): e.append("L4 No needs fix = existing OI or 'accepted: reason'")
        if len(basis.split()) < 5: e.append("L4 No needs a basis")
    if ans == "N/A" and len(basis.split()) < 8: e.append("L5 N/A needs a reason of 8+ words")
    for ref in a.get("evidence", []):
        if ref not in EV and not file_ok(ref): e.append(f"L6 evidence not found: {ref}")
    for f in a.get("facts", []):
        if f not in FACTS: e.append(f"L6 unknown fact {f}")
        elif not FV[f][0]: e.append(f"L7 fact no longer holds: {f}")
    stale = False
    for ref, h in a.get("evidence_hashes", {}).items():
        if any(ref.startswith(p) for p in cfg.get("living_prefixes", [])): continue   # living registers are pinned to the release
        if ev_hash(ref) != h: stale = True
    for f, v in a.get("fact_values", {}).items():
        if f in FV and FV[f][1] != v: stale = True
    if stale: e.append("L7 STALE: cited evidence or fact changed since this answer")
    if ans == "Yes":
        fx = a.get("fix", "")
        if re.fullmatch(r"OI-\d+", fx or "") and oi_open(fx): e.append("L8 Yes cites an open fix")
        if a.get("maturity") in {"E4", "E5", "E6", "E7"} and not (tp_runs or built): e.append("L8 E4+ claimed but no test run or hardware recorded")
        if not tp_runs:
            for m in TEST_WORDS.finditer(basis):
                pre = basis[max(0, m.start() - 60):m.start()].lower()
                if pre[-1:] in ("'", '"') or re.search(r"(^|\s)['\"][^'\"]{0,40}$", pre): continue   # a quoted word is a mention, not a claim
                if not re.search(r"\b(not|never|no|nothing|none|untested|unmeasured|not yet|neither|nor|before any|until)\b", pre):
                    e.append("L8 Yes basis claims testing but no test run is recorded"); break
    rv = a.get("review")
    if not rv: e.append("L9 no independent review")
    elif rv.get("reviewer") == a.get("answered_by") or rv.get("reviewer") in cfg["answerers"]: e.append("L9 reviewer is the answerer")
    elif rv.get("verdict") != "agree": e.append(f"L9 review verdict {rv.get('verdict')}")
    elif rv.get("answer_hash") != answer_hash(dict(orig, release=orig.get("carried_from") or orig.get("release"))): e.append("L9 answer changed after review")
    return e
def _canon(k, v):   # standing facts were renamed SF-nn -> FACT-nn on 2026-12-01 (SF- is also the drawings' safety-function prefix); hash the canonical name
    return [re.sub(r"^FACT-(\d+)$", r"SF-\1", x) for x in v] if k == "facts" and v else v   # hash in the original SF- form so earlier reviews stay valid
def answer_hash(a):   # E-314: the follow_up block (DR-100) is hashed only when present, so earlier answers keep their hashes and reviews
    d = {k: _canon(k, a.get(k)) for k in ("qid", "release", "answer", "basis", "evidence", "facts", "maturity", "codes", "stage", "fix", "reopen_if")}
    if a.get("follow_up"): d["follow_up"] = a["follow_up"]
    return H(json.dumps(d, sort_keys=True, ensure_ascii=False))
MALFORMED = []
def current(files):
    out = {}
    for f in files:
        try: d = json.load(open(f, encoding="utf-8"))
        except (ValueError, UnicodeDecodeError): MALFORMED.append(os.path.basename(f)); continue
        hist = d.get("history") if isinstance(d, dict) else None
        if not isinstance(hist, list): MALFORMED.append(os.path.basename(f)); continue   # P105: a file that is not a record with a history list fails, not crashes
        for a in hist:
            if not isinstance(a, dict): MALFORMED.append(os.path.basename(f)); continue
            if a.get("release") == rel and isinstance(a.get("qid"), str): out[a["qid"]] = a   # a record with no qid cannot answer anything (P103)
    return out
def main():
    qids = {q["id"] for q in Q}
    files = sorted(glob.glob(f"{P}/answers/*.json"))
    A = current(files)
    res = {"release": rel, "questions": len(Q), "answered": 0, "passing": 0, "failing": {}, "by_answer": {"Yes": 0, "No": 0, "N/A": 0}, "facts": {k: v[0] for k, v in FV.items()}}
    for q in Q:
        a = A.get(q["id"])
        if not a: res["failing"].setdefault("L1 unanswered for this release", []).append(q["id"]); continue
        _k = a.get("answer") if isinstance(a.get("answer"), str) else "invalid"   # P106: an answer given as a list or map is counted as invalid, not a crash
        res["answered"] += 1; res["by_answer"][_k] = res["by_answer"].get(_k, 0) + 1
        errs = check_answer(a, qids)
        if errs:
            for x in errs: res["failing"].setdefault(re.sub(r":.*", "", x), []).append(q["id"])
        else: res["passing"] += 1
    for m in MALFORMED: res["failing"].setdefault("L2 malformed answer file", []).append(m)
    # L11 question IDs unique; retired IDs never reused
    _seen = {}
    for q in Q: _seen[q["id"]] = _seen.get(q["id"], 0) + 1
    try: _ret = set(json.load(open("ledger/retired_ids.json"))["retired"])
    except FileNotFoundError: _ret = set()
    for k, n in _seen.items():
        if n > 1: res["failing"].setdefault("L11 duplicate question id", []).append(k)
        if k in _ret: res["failing"].setdefault("L11 retired id reused", []).append(k)
    # L10 self-test on decoys
    dec = json.load(open(f"{P}/decoys/decoy_answers.json"))["decoys"]
    caught = [d["id"] for d in dec if any(x.startswith(d["targets"]) for x in check_answer(d["answer"], qids))]
    res["decoys"] = {"n": len(dec), "caught": len(caught), "missed": [d["id"] for d in dec if d["id"] not in caught]}
    if len(caught) < len(dec): res["failing"].setdefault("L10 decoy not caught", []).extend(res["decoys"]["missed"])
    for k, f in FV.items():
        if not f[0]: res["failing"].setdefault("L7 standing fact false", []).append(k)
    # E-314 (DR-100): count No answers that carry a follow-up branch; becomes failure L4b once cfg["require_follow_up"] is true
    _no = [a for a in A.values() if a.get("answer") == "No"]; _fu = [a for a in _no if a.get("follow_up")]
    res["follow_up"] = {"no_answers": len(_no), "with_follow_up": len(_fu)}
    if cfg.get("require_follow_up"):
        for a in _no:
            if not a.get("follow_up"): res["failing"].setdefault("L4b No needs a follow-up (DR-100)", []).append(a["qid"])
    res["verdict"] = "PASS" if not res["failing"] else "FAIL"
    out = {k: (v if k != "failing" else {kk: {"n": len(vv), "first": vv[:10]} for kk, vv in v.items()}) for k, v in res.items()}
    json.dump(out, open(f"{P}/ledger_status.json", "w"), indent=1)
    print(json.dumps(out, indent=1))
    sys.exit(0 if res["verdict"] == "PASS" else 1)
if __name__ == "__main__": main()
