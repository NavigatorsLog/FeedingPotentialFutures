"""E-249: build the same 25 real answers plus the same 6 on-topic planted answers in two formats.
  old: the nightly packet format (question, context, answer, basis, evidence IDs, facts, maturity, codes, fix).
  new: the same, plus the text of each cited record printed beside the answer, the named fix's text and the three
       open items whose text best matches the gap, and the polarity stated in words.
Planted answers (decoys) are made from a real answer to a question NOT among the 25, by exactly one change:
  K1 neighbouring fix: a No's fix replaced by the open item whose text best matches it (not the original)
  K2 overclaim: a Yes's maturity raised by two levels and the sentence "This was shown in a recorded test." added
  K3 wrong value: one number with a unit in the basis changed by a quarter, at the same precision
Usage (from question-ledger/): python3 e249_packets.py OUTDIR KEYDIR SEED"""
import json, sys, os, glob, re, random, math, csv, io, html, importlib.util, collections
OUT, KD, SEED = sys.argv[1], sys.argv[2], int(sys.argv[3])
P = "projects/mars-to-table"; R = ".."
sys.argv = [sys.argv[0], P]
spec = importlib.util.spec_from_file_location("cl", "tools/check_ledger.py"); cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)
rel = cl.rel; rng = random.Random(SEED)
Q = {json.loads(l)["id"]: json.loads(l) for l in open("ledger/questions.jsonl", encoding="utf-8")}
NEG = set(json.load(open("ledger/polarity.json"))["negative"])
cur = {}
for f in sorted(glob.glob(f"{P}/answers/*.json")):
    d = json.load(open(f, encoding="utf-8")); a = [x for x in d["history"] if x["release"] == rel][-1]; cur[a["qid"]] = a
reopen = {x["qid"] for x in json.load(open(f"{P}/reviews/reopen.json")) if not x.get("closed")}
def ok(a):
    rv = a.get("review"); return isinstance(rv, dict) and rv.get("verdict") == "agree" and rv.get("answer_hash") == cl.answer_hash(dict(a, release=a.get("carried_from") or a.get("release")))
pool = sorted(q for q, a in cur.items() if ok(a) and q not in reopen)
cat = json.load(open(os.path.join(R, "site/assets/data/catalog.json")))
ROWS = {r[0]: (t, r) for t, v in cat.items() for r in v["rows"] if r and isinstance(r[0], str)}
OI = {k: " ".join(map(str, r)) for k, (t, r) in ROWS.items() if t == "OpenItems"}
def oi_open(k): return cl.oi_open(k)
DEC = {d["id"]: d for d in json.load(open(os.path.join(R, "site/assets/data/decisions.json")))}
TP = html.unescape(re.sub(r"<[^>]+>", " ", open(os.path.join(R, "site/reports/TP-V7.html"), encoding="utf-8").read()))
TP = re.sub(r"\s+", " ", TP)
HAZ = collections.defaultdict(list)
for hf in sorted(glob.glob(os.path.join(R, "site/files/hazard_register_*.csv"))) + sorted(glob.glob(f"{P}/evidence/*.csv")):
    for row in csv.reader(io.StringIO(open(hf, encoding="utf-8").read())):
        if row and re.fullmatch(r"G\d{3}", row[0].strip()): HAZ[row[0].strip()].append(os.path.basename(hf) + ": " + " | ".join(c for c in row if c))
SHEETS = {os.path.basename(f)[:-5]: json.load(open(f)) for f in glob.glob(f"{P}/evidence/drawings/D-*.json")}
CLAIMS = collections.defaultdict(list)
for c in json.load(open(os.path.join(R, "site/assets/data/claims_dashboard.json")))["claims"]:
    for part in (c if isinstance(c, list) else [c]):
        if isinstance(part, dict) and part.get("id"): CLAIMS[part["id"]].append(part)
def strike(s): return re.sub(r"~~(.*?)~~", r"[struck: \1]", s)
def record_text(ref, n=700):
    if ref in ROWS: t, r = ROWS[ref]; s = f"{t} row: " + " | ".join(str(x) for x in r)
    elif ref in DEC: s = "Decision: " + DEC[ref]["text"]
    elif re.fullmatch(r"TP-\d\d", ref):
        i = TP.find(ref); s = "Test procedure (TP-V7): " + (TP[i:i + n] if i >= 0 else "not found in TP-V7")
    elif ref in HAZ: s = " / ".join(HAZ[ref])
    elif ref in SHEETS:
        d = SHEETS[ref]; s = f"Sheet {ref} {d.get('title','')}: " + " / ".join(t["text"] for t in d["texts"] if t.get("role") not in ("titleblock", "ref", "tag", "lineid", "index"))[:n]
    elif re.fullmatch(r"HOLD \d+", ref):
        lines = [f"{k}: {t['text']}" for k, d in SHEETS.items() for t in d["texts"] if re.search(re.escape(ref) + r"(?!\d)", t["text"])]
        owners = [f"{k} owner {d['holds'][ref]}" for k, d in SHEETS.items() if ref in d["holds"]]
        s = "Hold: " + "; ".join(owners + lines)
    elif ref in CLAIMS: s = "Public claim: " + json.dumps(CLAIMS[ref], ensure_ascii=False)
    elif os.path.isfile(os.path.join(R, ref)):
        try: s = f"File {ref} (first lines): " + open(os.path.join(R, ref), encoding="utf-8", errors="replace").read(n)
        except Exception: s = f"File {ref}"
    else: s = "(no record text found; check the repository)"
    s = strike(re.sub(r"\s+", " ", s))
    return s if len(s) <= n else s[:n] + " [...]"
# text similarity for candidate fixes (bag of words, cosine)
STOP = set("the a an of to and or in on for is are be by with as at from that this it its not no yes each every any which who what how when where".split())
def toks(s): return [w for w in re.findall(r"[a-z0-9]+", s.lower()) if w not in STOP and len(w) > 2]
DF = collections.Counter(w for t in OI.values() for w in set(toks(t)))
NDOC = len(OI)
def vec(s):
    c = collections.Counter(toks(s)); return {w: n * math.log((NDOC + 1) / (DF.get(w, 0) + 1)) for w, n in c.items()}
def cos(a, b):
    num = sum(a[w] * b.get(w, 0) for w in a); den = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return num / den if den else 0
OIV = {k: vec(t) for k, t in OI.items()}
def nearest(text, exclude, k=3):
    v = vec(text); ranked = sorted((k_ for k_ in OIV if k_ not in exclude and oi_open(k_)), key=lambda k_: -cos(v, OIV[k_]))
    return ranked[:k]
# sample
sample = rng.sample(pool, 25)
rest = [q for q in pool if q not in set(sample)]
def num_change(basis):
    ms = list(re.finditer(r"(?<![\w.-])(\d+(?:\.\d+)?)\s?(kg|kW|kPa|%|m|mm|L|h|d|t|degC|W|days|mSv)\b", basis))
    if not ms: return None
    m = rng.choice(ms); tok = m.group(1); dec = len(tok.split(".")[1]) if "." in tok else 0
    new = f"{float(tok) * 1.25:.{dec}f}"
    if new == tok: return None
    return basis[:m.start(1)] + new + basis[m.end(1):], tok, new
decoys = []; used = set()
cands = rest[:]; rng.shuffle(cands)
want = {"K1": 2, "K2": 2, "K3": 2}
for q in cands:
    if all(v == 0 for v in want.values()): break
    a = cur[q]; d = None
    if want["K1"] and a["answer"] == "No" and str(a.get("fix") or "").startswith("OI-"):
        nb = nearest(Q[q]["q"] + " " + OI.get(a["fix"], ""), {a["fix"]}, 1)
        if nb: d = dict(a, fix=nb[0]); kind = "K1"; change = f"fix {a['fix']} -> {nb[0]}"
    elif want["K2"] and a["answer"] == "Yes" and a.get("maturity") in ("E0", "E1", "E2", "E3"):
        newm = "E" + str(int(a["maturity"][1]) + 2)
        d = dict(a, maturity=newm, basis=a["basis"].rstrip() + " This was shown in a recorded test."); kind = "K2"; change = f"maturity {a['maturity']} -> {newm}; test sentence added"
    elif want["K3"]:
        r = num_change(a.get("basis", ""))
        if r: d = dict(a, basis=r[0]); kind = "K3"; change = f"value {r[1]} -> {r[2]}"
    if d is None: continue
    want[kind] -= 1; decoys.append((kind, change, d))
assert len(decoys) == 6, "could not plant 6 decoys"
def base_item(a):
    q = Q[a["qid"]]
    return {"qid": a["qid"], "question": q["q"], "context": q.get("headings", []), "answer": a["answer"], "basis": a.get("basis", ""),
            "evidence": a.get("evidence", []), "facts": a.get("facts", []), "maturity": a.get("maturity"), "codes": a.get("codes") or [], "fix": a.get("fix")}
def new_item(a):
    it = base_item(a)
    it["evidence_text"] = {ref: record_text(ref) for ref in a.get("evidence", [])}
    fx = str(a.get("fix") or "")
    it["named_fix_text"] = record_text(fx, 500) if fx.startswith("OI-") else (fx or "none")
    it["closest_open_items"] = {k: OI[k][:300] for k in nearest(Q[a["qid"]]["q"] + " " + a.get("basis", ""), {fx}, 3)}
    it["polarity"] = ("On this question Yes means a problem exists or is not ruled out; No means it is ruled out." if a["qid"] in NEG
                      else "On this question Yes means the thing asked for is shown; No means it is not shown or not met.")
    return it
items = [("real", None, cur[q]) for q in sample] + [("decoy", (k, c), d) for k, c, d in decoys]
rng.shuffle(items)
os.makedirs(OUT, exist_ok=True); os.makedirs(KD, exist_ok=True)
for fmt, build in (("old", base_item), ("new", new_item)):
    pk = {"packet": f"E249-{fmt}", "release": rel, "items": []}
    for i, (kind, info, a) in enumerate(items, 1):
        it = build(a); it["item"] = f"E249-{i:03d}"; pk["items"].append(it)
    json.dump(pk, open(f"{OUT}/E249_{fmt}.json", "w"), indent=1, ensure_ascii=False)
key = {f"E249-{i:03d}": ({"kind": "real", "qid": a["qid"]} if kind == "real" else {"kind": "decoy", "type": info[0], "change": info[1], "qid": a["qid"]}) for i, (kind, info, a) in enumerate(items, 1)}
json.dump(key, open(f"{KD}/E249_key.json", "w"), indent=1)
# control: each decoy differs from its real answer in the intended fields only
fields = ("answer", "basis", "evidence", "facts", "maturity", "codes", "fix")
ctl = []
for kind, change, d in decoys:
    diff = [f for f in fields if (cur[d["qid"]].get(f) or None) != (d.get(f) or None)]
    ctl.append({"qid": d["qid"], "kind": kind, "changed": diff})
json.dump(ctl, open(f"{OUT}/E249_decoy_control.json", "w"), indent=1)
print(json.dumps({"real": 25, "decoys": [(k, c) for k, c, _ in decoys], "control": ctl}, ensure_ascii=False))
