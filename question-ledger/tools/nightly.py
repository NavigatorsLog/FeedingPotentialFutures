"""Nightly automated review of the question ledger (E-246). Run from question-ledger/.

One coordinator, several blind reviewers. Only the coordinator ever holds the answer key.

  python3 tools/nightly.py status   P                       evidence index, check, list what needs re-answering
  python3 tools/nightly.py cut      P PACKETS SIZE SEED     cut packets: unreviewed answers first, topped up with second looks
  python3 tools/nightly.py combine  P PK VA VB              score two reviewers' verdicts on one packet
  python3 tools/nightly.py finish   P                       check; on PASS write status, ledger page and site data
  python3 tools/nightly.py review_tree DEST                 copy for reviewers: no answers, keys, published answer files or git history

P is projects/mars-to-table. Keys are written to and read from $LEDGER_KEYS, which must be outside the repository.

Each packet holds up to SIZE real answers. First looks come first: answers with no valid review this release (new,
re-answered, or changed since review). The rest of the packet is second looks: answers already reviewed, read again;
the ones with the fewest automated looks go first. Each packet is read by two reviewers on different models.
About one item in ten is a planted wrong answer (decoy) to a question that is not otherwise in the packet, made by one change (E-249 format, tools/review_format.py).

Combine rule (E-246 R3). A reviewer passes a packet only if it disagrees with every decoy in it.
  first look:  a review is written into an answer only when BOTH reviewers passed and BOTH agree with it.
  second look: answer files are never changed. The result goes to reviews/looks.json.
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
           "reopen_open": [x["qid"] for x in reopen], "check_summary": {k: st.get(k) for k in ("verdict", "questions", "answered", "passing", "failing") if isinstance(st, dict) and k in st}}   # fix 4: the checker's real key names
    print(json.dumps(out, indent=1)); return out

def make_items(Q, real, pool, rng, F=None):
    # E-249 format (adopted 2026-12-03): planted answers change exactly one thing in a real answer to a question not otherwise
    # in the packet (K1 neighbouring fix, K2 claimed test, K3 wrong value), and every item carries its cited records' text,
    # its named fix's text, the three closest open items, and its polarity in words (tools/review_format.py).
    def base(a, real_):
        q = Q[a["qid"]]
        it = {"qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": a["answer"], "basis": a.get("basis", ""), "evidence": a.get("evidence", []),
              "facts": a.get("facts", []), "maturity": a.get("maturity"), "codes": a.get("codes") or [], "fix": a.get("fix"), "_real": real_}
        if a.get("follow_up"): it["follow_up"] = a["follow_up"]   # E-314 (DR-100): reviewers check the follow-up too
        return F.enrich(it, a, q["q"]) if F else it
    items = [base(a, True) for a in real]
    inside = {a["qid"] for a in real}
    outside = [a for a in pool if a["qid"] not in inside]; rng.shuffle(outside)
    _fu = [bool(a.get("follow_up")) for a in real]   # E-314: decoys must look like the real items (all with a follow-up, or all without)
    if _fu and all(_fu): outside = [a for a in outside if a.get("follow_up")]
    elif _fu and not any(_fu): outside = [a for a in outside if not a.get("follow_up")]
    want = max(1, len(real) // 10); kinds = ["K1", "K2", "K3"]; got = 0; k = 0
    for a in outside:
        if got >= want: break
        r = F.decoy(a, kinds[k % 3], rng, Q[a["qid"]]["q"]) if F else None
        if r is None: continue
        d, desc = r; it = base(d, False); it["_decoy"] = desc; items.append(it); inside.add(a["qid"]); got += 1; k += 1
    if not any(not i["_real"] for i in items): raise SystemExit("could not plant a decoy in a packet; refusing to cut it")
    if len({i["qid"] for i in items}) != len(items): raise SystemExit("a question appears twice in a packet; refusing to cut it")
    rng.shuffle(items); return items

def cmd_cut(P, NP, SIZE, SEED):
    kd = keydir(); cl = load_cl(P); r = rel(); rng = random.Random(SEED)
    Q = {json.loads(l)["id"]: json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")}
    cur = current_answers(P, r)
    first = [a for a in cur if not reviewed_ok(cl, a)]; rng.shuffle(first)
    looks = jload(f"{P}/reviews/looks.json", {})
    second = [a for a in cur if reviewed_ok(cl, a)]; rng.shuffle(second)
    second.sort(key=lambda a: (len(looks.get(a["qid"], [])), (looks.get(a["qid"]) or [{"date": ""}])[-1]["date"]))
    used = [os.path.basename(x)[1:-5] for x in glob.glob(f"{P}/reviews/packets/P*.json")] + [k[1:] for k in jload(f"{kd}/packet_keys_{r}.json", {}) if k.startswith("P")]
    start = max([int(x) for x in used if x.isdigit()] or [0])   # E-488: was the number of files, so a deleted packet let a used number come back
    plan = []
    for n in range(NP):   # fix 2: a short run of first looks is topped up with second looks, so no packet is tiny
        f, first = first[:SIZE], first[SIZE:]
        s, second = second[:SIZE - len(f)], second[SIZE - len(f):]
        if not f and not s: break
        plan.append((f, s))
    import importlib.util as _iu
    _sp = _iu.spec_from_file_location("review_format", os.path.join(os.path.dirname(os.path.abspath(__file__)), "review_format.py")); _rf = _iu.module_from_spec(_sp); _sp.loader.exec_module(_rf)
    F = _rf.Format(cl, P)
    keys = jload(f"{kd}/packet_keys_{r}.json", {}); firsts = keys.setdefault("_first", {}); decoys = keys.setdefault("_decoys", {})
    run = jload(run_file(P), {"date": TODAY, "release": r, "packets": []})
    for i, (f, s) in enumerate(plan):
        pk = f"P{start + i + 1:03d}"; items = make_items(Q, f + s, cur, rng, F)
        for j, it in enumerate(items, 1): it["item"] = f"{pk}-{j:03d}"
        keys[pk] = {it["item"]: ("real" if it["_real"] else "decoy") for it in items}
        decoys[pk] = {it["item"]: it["_decoy"] for it in items if not it["_real"]}
        firsts[pk] = [a["qid"] for a in f]   # which real items are first looks; kept with the key, not in the packet
        jdump({"packet": pk, "release": r,
               "instructions": "For each item, check the answer against the question, its context and the cited evidence in this repository. Reply with verdict agree or disagree and a one-line reason. Yes means present evidence shows it is satisfied within a stated scope; a model, plan or AI review alone is not a Yes. No needs a reason and a fix. Some items are planted wrong answers.",
               "items": [{k: v for k, v in it.items() if k not in ("_real", "_decoy")} for it in items]}, f"{P}/reviews/packets/{pk}.json")
        run["packets"].append({"packet": pk, "first_looks": len(f), "second_looks": len(s), "items": len(items), "seed": SEED})
    jdump(keys, f"{kd}/packet_keys_{r}.json"); jdump(run, run_file(P))
    print(json.dumps({"cut": [f"P{start + i + 1:03d}" for i in range(len(plan))], "first_second": [[len(f), len(s)] for f, s in plan]}))

def score(key, v):
    dec = [i for i, k in key.items() if k == "decoy"]
    missed = [i for i in dec if (v.get("verdicts", {}).get(i) or {}).get("verdict") != "disagree"]
    return dec, missed

def cmd_combine(P, PK, VA, VB):
    kd = keydir(); cl = load_cl(P)
    if os.path.exists(f"{P}/reviews/log/{PK}.json"): sys.exit(f"{PK} was already scored; a packet is scored once (E-246 dry-run fix 1)")
    pkt = json.load(open(f"{P}/reviews/packets/{PK}.json", encoding="utf-8")); r = pkt["release"]
    allkeys = json.load(open(f"{kd}/packet_keys_{r}.json")); key = allkeys[PK]; FIRST = set(allkeys.get("_first", {}).get(PK, []))
    vs = [json.load(open(VA, encoding="utf-8")), json.load(open(VB, encoding="utf-8"))]
    models = [v.get("model") or v.get("reviewer") for v in vs]
    if models[0] == models[1]: sys.exit("both reviewers are the same model; E-246 needs two different models")
    res = []
    for v in vs:
        dec, missed = score(key, v); res.append({"reviewer": v.get("reviewer"), "model": v.get("model"), "decoys": len(dec), "caught": len(dec) - len(missed), "passed": not missed})
    both = all(x["passed"] for x in res)
    log = {"packet": PK, "date": TODAY, "first_looks": len(FIRST), "reviewers": res, "accepted": both, "written": 0, "agree_both": 0, "split": [], "disagree_both": [], "skipped_changed": []}
    looks = jload(f"{P}/reviews/looks.json", {}); reopen = jload(f"{P}/reviews/reopen.json", [])
    for it in pkt["items"]:
        if key[it["item"]] != "real": continue
        vv = [(v.get("verdicts", {}).get(it["item"]) or {}) for v in vs]; verdicts = [x.get("verdict") for x in vv]
        if verdicts == ["agree", "agree"]: log["agree_both"] += 1; outcome = "agree"
        elif verdicts == ["disagree", "disagree"]: log["disagree_both"].append(it["qid"]); outcome = "disagree"
        else: log["split"].append(it["qid"]); outcome = "split"
        kind = "first" if it["qid"] in FIRST else "second"
        if outcome != "agree" and both:
            reopen.append({"qid": it["qid"], "date": TODAY, "packet": PK, "kind": kind, "outcome": outcome,
                           "reasons": {m: x.get("reason", "") for m, x in zip(models, vv) if x.get("verdict") == "disagree"}})
        if kind == "second":
            if both: looks.setdefault(it["qid"], []).append({"date": TODAY, "packet": PK, "models": models, "outcome": outcome})   # fix 3: a voided read is not a look
            continue
        if not (both and outcome == "agree"): continue
        f = f"{P}/answers/{it['qid']}.json"; d = json.load(open(f, encoding="utf-8")); wrote = False
        same = lambda a: all((a.get(k) or None) == (it.get(k) or None) for k in ("answer", "basis", "evidence", "maturity", "fix", "follow_up"))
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
        for cmd in (["tools/report.py", P], ["tools/export_site.py", P, "../site"]):   # fix 3: a crash here is a recorded failure, not a silent one
            q = subprocess.run([sys.executable] + cmd, capture_output=True, text=True)
            if q.returncode != 0:
                run["publish"] = False; run["publish_error"] = f"{cmd[0]} failed: " + (q.stderr or q.stdout)[-1500:]; break
    else:
        run["check_tail"] = (p.stdout + p.stderr)[-3000:]; run["self_test_tail"] = (s.stdout + s.stderr)[-1500:]
    jdump(run, run_file(P))
    print(json.dumps({k: run[k] for k in ("check", "self_test", "publish")}))
    sys.exit(0 if run["publish"] else 1)

REVIEW_EXCLUDE = (".git", "question-ledger/decoys", "question-ledger/projects/mars-to-table/answers", "question-ledger/projects/mars-to-table/decoys", "question-ledger/projects/mars-to-table/batches",
                  "question-ledger/projects/mars-to-table/reviews", "question-ledger/projects/mars-to-table/ledger_status.json",
                  "site/assets/data/questions.json", "site/files/question_ledger_questions_and_answers.csv", "site/ledger.html", "question-ledger/README.md",
                  "question-ledger/tools/nightly.py", "question-ledger/tools/review_packets.py", "question-ledger/tools/review_format.py", "question-ledger/tools/reviewer_prompt.md",
                  "question-ledger/tools/nightly_task_prompt.md", "question-ledger/tools/import_reviews.py", "question-ledger/tools/__pycache__",
                  "question-ledger/AUTOMATION.md", "evidence/E246", "evidence/E249", "tools/site_pages",
                  "question-ledger/projects/mars-to-table/evidence/E311/keys", "question-ledger/projects/mars-to-table/evidence/E311/verdicts", "question-ledger/projects/mars-to-table/evidence/E312/verdicts_opus.json", "question-ledger/projects/mars-to-table/evidence/E312/verdicts_sonnet.json", "question-ledger/projects/mars-to-table/evidence/E312/key_E312.json", "question-ledger/projects/mars-to-table/evidence/E318/E318_key.json", "question-ledger/projects/mars-to-table/evidence/E318/E318_key_round2.json", "question-ledger/projects/mars-to-table/evidence/E320/E320_key.json", "question-ledger/projects/mars-to-table/evidence/E320/E320_key_round2.json", "question-ledger/projects/mars-to-table/evidence/E323/keys", "question-ledger/projects/mars-to-table/evidence/E325/keys", "question-ledger/projects/mars-to-table/evidence/E327/keys", "question-ledger/projects/mars-to-table/evidence/E330/keys", "question-ledger/projects/mars-to-table/evidence/E330/verdicts")   # 2026-12-07 (E-314 stage 3): walkthrough record keys kept out; they had to be removed by hand from review tree S19   # E-314: archived sweep keys and verdicts kept out (reviewers kept tripping over them)   # fix 6 (after P113): the decoy method and key location stay out of reach
                  # fix 7 (after P114 to P116): the other tools stay in, because answers cite them (check_ledger.py, build_evidence_index.py)
def cmd_review_tree(DEST):
    # E-246 dry-run fix 5 (after blind review P112): reviewers read a copy of the repository without the published answers
    # (questions.json, the CSV, the ledger page), the ledger's working files (answers, batches, reviews, keys) or git history.
    # A planted answer could otherwise be spotted by looking up the published one. Packets are copied in separately.
    import shutil
    root = os.path.realpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".."))
    if os.path.exists(DEST): shutil.rmtree(DEST)
    def ign(d, names):
        rel_d = os.path.relpath(d, root).replace(os.sep, "/")
        full = lambda n: n if rel_d == "." else rel_d + "/" + n
        return [n for n in names if full(n) in REVIEW_EXCLUDE or (n.startswith("question_ledger_questions") and n.endswith(".csv"))]
    shutil.copytree(root, DEST, ignore=ign)
    os.makedirs(f"{DEST}/review_packets", exist_ok=True)
    left = [x for x in REVIEW_EXCLUDE if os.path.exists(os.path.join(DEST, x))]
    if left: sys.exit(f"review tree still holds {left}; refusing")
    # 2026-12-08 fix 8 (found by blind reviewer P226): since E-253 (2026-12-03) the audit page printed every ledger answer,
    # e.g. "Q-0049 ... (No)", so a reviewer could look up the published answer instead of reading the record.
    # Redact answers in the review copy of the audit page, then refuse any tree that still shows ledger answers in bulk.
    import re as _re, html as _html
    ap = os.path.join(DEST, "site", "audit.html")
    if os.path.exists(ap):
        s = open(ap, encoding="utf-8").read()
        s = _re.sub(r"\((Yes|No|N/A)\)", "(answer withheld for review)", s)
        s = _re.sub(r"(Answer:\s*(?:<[^>]+>\s*)*)(Yes|No|N/A)\b", r"\1[withheld]", s)
        # 2026-12-08 fix 10 (reviewer of P237): the answer word was withheld but the basis text after it was not; withhold the whole answer
        s = _re.sub(r'(<span class="mute">Answer:).*?(</span>)', r'\1 <b>[withheld]</b> (answer text withheld for review)\2', s, flags=_re.S)
        if len(_re.findall(r"Answer:\s*(?:<[^>]+>\s*)*\[withheld\](?:<[^>]+>\s*)*\.\s*\w", s)) > 3: sys.exit("audit page still shows answer text; refusing")
        open(ap, "w", encoding="utf-8").write(s)
    LEAK = _re.compile(r"\b(?:Q-\d{4}|CQ-\d+)\b[^<>]{0,400}?\((?:Yes|No|N/A)\)|\b(?:Q-\d{4}|CQ-\d+)\b.{0,300}?Answer: (?:Yes|No|N/A)")
    bad = []
    for dp, dn, fn in os.walk(DEST):
        for n in fn:
            if not n.endswith((".html", ".json", ".csv", ".md", ".txt", ".js")): continue
            f = os.path.join(dp, n)
            t = _html.unescape(_re.sub(r"<[^>]+>", " ", open(f, encoding="utf-8", errors="ignore").read()))
            k = len(LEAK.findall(t))
            if k > 3: bad.append((os.path.relpath(f, DEST), k))
    if bad: sys.exit(f"review tree shows ledger answers in bulk {bad}; refusing")
    # 2026-12-08 fix 9 (reviewers of P230 to P235 reported old adjudication, follow-up and verdict files in the review copy): leave out any JSON file
    # that pairs five or more question IDs with answer, fix, basis or verdict fields, since a fix swapped by a K1 decoy could be looked up there.
    QID = _re.compile(r'"(?:Q-\d{4}|CQ-\d+)"'); FLD = _re.compile(r'"(?:answer|fix|current_fix|basis|verdict|follow_up|why_not)"\s*:|"(?:Q-\d{4}|CQ-\d+)"\s*:\s*"OI-')
    dropped = []
    # E-341 (OI-441): under any evidence folder, leave out files named for verdicts, adjudications or keys, and JSON whose top level holds a
    # "verdicts" or "keys" object; the content rule below missed verdict files that use item IDs (R01 ...) instead of question IDs.
    _VK = _re.compile(r"verdict|adjudicat|key", _re.I)
    for dp, dn, fn in os.walk(DEST):
        if "/evidence" not in dp.replace(os.sep, "/") or "review_packets" in dp: continue
        for n in fn:
            f = os.path.join(dp, n); hit = bool(_VK.search(n))
            if not hit and n.endswith(".json"):
                try: _d = json.load(open(f, encoding="utf-8")); hit = isinstance(_d, dict) and any(isinstance(_d.get(k), dict) for k in ("verdicts", "keys"))
                except Exception: pass
            if hit: os.remove(f); dropped.append(os.path.relpath(f, DEST))
    for dp, dn, fn in os.walk(DEST):
        for n in fn:
            if not n.endswith((".json", ".jsonl")) or "review_packets" in dp: continue   # fix 12 (reviewer of P353, 2026-12-28): old answer batches saved as .jsonl
            f = os.path.join(dp, n); t = open(f, encoding="utf-8", errors="ignore").read()
            if (len(set(QID.findall(t))) >= (1 if n.endswith(".jsonl") else 5) and FLD.search(t)) or (_re.search(r"key", n, _re.I) and "/evidence/" in f.replace(os.sep, "/")): os.remove(f); dropped.append(os.path.relpath(f, DEST))   # fix 11 (reviewer of P237): released answer keys too
    print(json.dumps({"dropped_answer_like_files": sorted(dropped)}))
    print(json.dumps({"review_tree": DEST, "excluded": list(REVIEW_EXCLUDE)}))

if __name__ == "__main__":
    c, P = sys.argv[1], sys.argv[2]
    if c == "status": cmd_status(P)
    elif c == "cut": cmd_cut(P, int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]))
    elif c == "combine": cmd_combine(P, sys.argv[3], sys.argv[4], sys.argv[5])
    elif c == "finish": cmd_finish(P)
    elif c == "review_tree": cmd_review_tree(P)   # here P is the destination folder
    else: sys.exit(__doc__)
