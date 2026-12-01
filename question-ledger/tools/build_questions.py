"""Build ledger/questions.jsonl from the source texts.
Every line ending in '?' in a source becomes a question, de-duplicated across sources by
normalized text (exact) and then by word overlap (Jaccard >= 0.6, same rule as R-05 bank v1).
Each question keeps its source, line number and heading chain, so it can be answered in context.
Lines under the 'Required answer record' rules (If YES / If NO) are answer-record fields, not
questions; they are kept with kind='answer_field' and are built into the answer schema instead.
Usage: python3 tools/build_questions.py  (run from question-ledger/)"""
import re, json, hashlib
SRC = [("DN-174028", "sources/notes_174028_iteration6_review.txt"),
       ("CG-EVAL1", "sources/012bd33e-Website_analysis_evaluation_1.txt"),
       ("CG-EVAL2", "sources/89608722-Website_analysis_evaluation_2.txt"),
       ("DN-174939", "sources/notes_174939_iter8_model_assurance.txt"),
       ("DN-174526", "sources/notes_174526_exec_validation_layer.txt")]
STOP = set("the a an of to and or is are be does do can was were for in on by with that this it its as at from which what whether any all each every than there their have has been not no".split())
GENERIC = {"questions", "scenarios", "checklist", "questions to answer", "key questions"}
TOP = re.compile(r"^(SECTION \d+|PART [IVX]+|Iteration \d+|Feeding Potential Futures|Deep Engineering|\d+\.\s+(Trade|Work package)|Work package|Trade [A-Z])", re.I)
def clean(s):
    s = s.strip().replace("\\[", "[").replace("\\]", "]").replace("\\.", ".").replace("\\_", "_").replace("\\#", "#")
    s = re.sub(r"^(•|-|\*)\s*", "", s); s = re.sub(r"^Yes\s*\[\s*\]\s*No\s*[—-]\s*", "", s)
    for a, b in (("ﬁ", "fi"), ("ﬂ", "fl"), ("ﬀ", "ff"), ("ﬃ", "ffi"), ("ﬄ", "ffl")): s = s.replace(a, b)
    return re.sub(r"\s+", " ", s).strip()
def norm(s): return re.sub(r"[^a-z0-9]+", " ", s.lower()).strip()
def toks(s): return {w for w in norm(s).split() if w not in STOP and len(w) > 2}
def is_heading(l):
    l = clean(l)
    if not l or l.endswith("?") or len(l) > 110: return False
    if re.match(r"^\d+\.\s", l) and len(l) < 100: return True
    if TOP.match(l) or re.match(r"^[A-H]\.\s", l) or re.match(r"^[A-Z]{1,3}-\d{2,4}\b", l): return True
    return len(l) < 80 and not l.endswith((".", ",", ";", ":")) and l[:1].isupper() and len(l.split()) <= 12
def chain(L, i):
    out, field = [], False
    for j in range(i - 1, max(-1, i - 400), -1):
        l = clean(L[j])
        if l in ("If YES", "If NO") or l.startswith("Required answer record") or "RULES FOR ANSWERING" in l.upper(): field = field or (len(out) == 0 or True)
        if is_heading(L[j]) and norm(l) not in GENERIC and l not in [o for o in out]:
            out.append(l)
            if TOP.match(l) or len(out) >= 3: break
    return list(reversed(out)), field
Q, seen = [], {}
for sid, path in SRC:
    L = open(path, encoding="utf-8").read().replace("\f", "\n").split("\n")
    for i, raw in enumerate(L):
        if not raw.rstrip().endswith("?"): continue
        q = clean(raw)
        q = re.sub(r"^\d+\.\s*", "", q)
        if len(q.split()) < 4: continue
        k = norm(q)
        if k in seen: seen[k]["also_at"].append(f"{sid}:{i+1}"); continue
        hc, _ = chain(L, i)
        # answer-record fields: directly under 'If YES' / 'If NO' within 25 lines
        near = [clean(x) for x in L[max(0, i - 25):i]]
        field = any(x in ("If YES", "If NO") for x in near) and not any(TOP.match(x) for x in near[[n for n, x in enumerate(near) if x in ("If YES", "If NO")][-1]:] if any(x in ("If YES", "If NO") for x in near))
        rec = {"src": sid, "line": i + 1, "q": q, "headings": hc, "kind": "answer_field" if field else "question", "also_at": []}
        seen[k] = rec; Q.append(rec)
# near-duplicate merge (Jaccard 0.6), keeping the first as the parent
kept = []
for r in Q:
    t = toks(r["q"]); hit = None
    for p in kept[-3000:]:
        u = p["_t"]
        if t and u and len(t & u) / len(t | u) >= 0.6 and p["kind"] == r["kind"]: hit = p; break
    if hit: hit["also_at"].append(f'{r["src"]}:{r["line"]}'); hit.setdefault("variants", []).append(r["q"])
    else: r["_t"] = t; kept.append(r)
qs = [r for r in kept if r["kind"] == "question"]; fs = [r for r in kept if r["kind"] == "answer_field"]
with open("ledger/questions.jsonl", "w", encoding="utf-8") as f:
    for n, r in enumerate(qs, 1):
        r.pop("_t"); r["id"] = f"Q-{n:04d}"
        f.write(json.dumps({k: r[k] for k in ("id", "src", "line", "headings", "q", "also_at") } | ({"variants": r["variants"]} if r.get("variants") else {}), ensure_ascii=False) + "\n")
with open("ledger/answer_fields.jsonl", "w", encoding="utf-8") as f:
    for r in fs:
        r.pop("_t"); f.write(json.dumps({k: r[k] for k in ("src", "line", "q", "headings")}, ensure_ascii=False) + "\n")
print("questions", len(qs), "answer_fields", len(fs))
# Append the R-05 core questions (written for Mars to Table, 2026-12-01) unchanged.
core = json.load(open("ledger/core_questions.json", encoding="utf-8"))
with open("ledger/questions.jsonl", "a", encoding="utf-8") as f:
    for r in core: f.write(json.dumps(r, ensure_ascii=False) + "\n")
print("core questions", len(core))
