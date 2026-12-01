"""Shared helpers for writing answer batches. Each batch script prints JSONL for tools/answer.py."""
import json
EVD = "question-ledger/projects/mars-to-table/evidence/"
CAT = "site/assets/data/catalog.json"; DEC = "site/assets/data/decisions.json"; REL = "site/release.json"
MVR = EVD + "Master_validation_register_v2_1.csv"; HZ = EVD + "hazard_register_E079.csv"; P0 = EVD + "P0_review_packet_v1.csv"
LS = EVD + "Moon_load_shed_plan_v8.md"; TP = "site/reports/TP-V7.html"; CONOPS = EVD + "ConOps_v1_1.html"
CLAIMS = "site/claims.html"; DASH = "site/assets/data/claims_dashboard.json"; SAFETY = "site/safety.html"; ANS = "site/answers.html"
HOME = "site/index.html"; MOON = "site/moon.html"; MARS = "site/mars.html"; EARTH = "site/earth.html"; DRAW = "site/drawings.html"; LIB = "site/library.html"; ADOPT = "site/adopt.html"
R05 = "site/reports/R-05.html"; LOOP = "site/reports/R-05-loop.html"; LEDGER = "question-ledger/README.md"
OUT = []
def Y(q, basis, ev, mat="E2", reopen="If a later release or review shows the cited record is wrong or incomplete.", facts=()):
    OUT.append(dict(qid=q, answer="Yes", basis=basis, evidence=list(ev), facts=list(facts), maturity=mat, reopen_if=reopen))
def N(q, basis, codes, fix, ev=(), stage=None, facts=()):
    d = dict(qid=q, answer="No", basis=basis, codes=list(codes), fix=fix, evidence=list(ev), facts=list(facts))
    if stage: d["stage"] = stage
    OUT.append(d)
def NA(q, basis, ev=()):
    OUT.append(dict(qid=q, answer="N/A", basis=basis, evidence=list(ev)))
def emit(path):
    with open(path, "w", encoding="utf-8") as f:
        for a in OUT: f.write(json.dumps(a, ensure_ascii=False) + "\n")
    print(len(OUT), "answers written to", path)
def NEG_OK(q, basis, ev, mat="E2", reopen="If a case of the problem this question asks about is found."):
    """For a question asking whether a problem exists (ledger/polarity.json): answer No, with Yes-style fields."""
    OUT.append(dict(qid=q, answer="No", basis=basis, evidence=list(ev), facts=[], maturity=mat, reopen_if=reopen))
