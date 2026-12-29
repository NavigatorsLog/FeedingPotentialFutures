"""E-516: headline claims, sheet counts and older pages against the installed drawings. Usage: python3 tools/check_claims.py [--decoy]
Called by release_kit.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence/drawings"); S = os.path.join(ROOT, "site")
def sheet(s):
    out = []
    def w(x):
        if isinstance(x, dict):
            for k, v in x.items(): out.append(v) if k == "text" and isinstance(v, str) else w(v)
        elif isinstance(x, list): [w(i) for i in x]
    w(json.load(open(os.path.join(D, s + ".json"), encoding="utf-8"))); return re.sub(r"\s+", " ", " ".join(out))
R = lambda p: open(os.path.join(S, p), encoding="utf-8").read()
def claims(cfg=None, holds=None):
    """returns {claim: [what is wrong]}"""
    cfg = cfg or json.load(open(os.path.join(ROOT, "tools/claims_vs_drawings.json"))); T = {}; bad = {}; reg = sheet("D-003")
    dash = {b["id"]: b for a, b, *_ in json.load(open(os.path.join(S, "assets/data/claims_dashboard.json")))["claims"]}
    for i, c in dash.items():
        e = []
        if i not in cfg["claims"] and i not in cfg["not_drawn"]: e.append("no sheet text named")
        for s, t in cfg["claims"].get(i, []):
            T.setdefault(s, sheet(s)); t in T[s] or e.append(f"{s} does not say '{t}'")
        for h in (holds or {}).get(i, c.get("holds_open", [])):
            if re.search(rf"HOLD {h} RESOLVED", reg): e.append(f"HOLD {h} is resolved on D-003")
        if e: bad[i] = e
    return bad
def counts(rev, n):
    f = []; b = json.loads(R("assets/data/baseline.json"))
    if (b.get("revision"), b.get("sheets")) != (rev, n): f.append(f"baseline.json says {b.get('revision')}, {b.get('sheets')} sheets; the package is {rev}, {n}")
    for p, pat in (("index.html", r'<div class="stat">(\d+)<small>engineering drawing sheets'), ("drawings.html", r'<p class="lede">(\d+) engineering sheets')):
        for m in [re.search(pat, R(p))]:
            if not m: f.append(f"{p}: sheet count not found")
            elif int(m.group(1)) != n: f.append(f"{p} says {m.group(1)} sheets, the package has {n}")
    if f"Compared with Rev {rev}" not in R("claims.html"): f.append(f"claims.html is not compared with Rev {rev}")
    t = R("claims.html"); rows = {}   # the count of corrected claims against the labels in the table
    for x in re.findall(r"<tr>.*?</tr>", t, re.S):
        k = re.search(r"PC-\d\d", x)
        if k: rows.setdefault(k.group(0), re.sub(r"<[^>]+>", "|", x).strip("|\n ").split("|")[-1].strip())
    lab = sum(v == "corrected" for v in rows.values()); st = re.search(r'<div class="stat">(?:<s>\d+</s> )?(\d+)<small>claims were wrong', t)
    if not st or int(st.group(1)) != lab: f.append(f"claims.html says {st and st.group(1)} claims were corrected; its table marks {lab}")
    n = json.loads(R("assets/data/claims_dashboard.json"))["summary"]["corrected"]
    if n != lab: f.append(f"claims_dashboard.json says {n} claims were corrected; the table on claims.html marks {lab}")
    k = {m[4:9] for m in re.split(r'(?=id="PC-\d\d")', t)[1:] if re.search(r"\bcorrected\b", re.sub(r"<[^>]+>", " ", m))}; miss = sorted(k - {i for i, v in rows.items() if v == "corrected"})
    if miss: f.append(f"claims.html: {miss} say they were corrected but the table does not mark them")
    for m in ("module1", "module2"):
        if f"The current set is Rev {rev}" not in json.loads(R(f"walkthrough/data/{m}.json"))["status"]: f.append(f"walkthrough {m} does not name the current set")
    return f
if __name__ == "__main__":
    if "--decoy" in sys.argv:
        c = json.load(open(os.path.join(ROOT, "tools/claims_vs_drawings.json"))); c["claims"]["PC-08"][0] = ["D-300", "Total 2,340"]
        rel = json.load(open(os.path.join(S, "release.json"))); r = dict(wrong_number_caught="PC-08" in claims(c), settled_hold_caught="PC-13" in claims(None, {"PC-13": [84]}), wrong_count_caught=any("sheets" in x for x in counts(rel["drawing_revision"], 53)))
        print(json.dumps(r)); sys.exit(0 if all(r.values()) else 1)
    rel = json.load(open(os.path.join(S, "release.json"))); import glob
    b = claims(); c = counts(rel["drawing_revision"], len(glob.glob(D + "/D-*.json"))); print(json.dumps(dict(claims=b, counts=c), indent=1)); sys.exit(1 if b or c else 0)
