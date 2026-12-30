"""E-516: headline claims, sheet counts and older pages against the installed drawings. Usage: python3 tools/check_claims.py [--decoy]
Called by release_kit.py. AI safety gate not yet passed; human review required (DR-25)."""
import glob, html, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(ROOT, "question-ledger/projects/mars-to-table/evidence/drawings"); S = os.path.join(ROOT, "site")
def sheet(s):
    out = []
    def w(x):
        if isinstance(x, dict):
            for k, v in x.items(): out.append(v) if k == "text" and isinstance(v, str) else w(v)
        elif isinstance(x, list): [w(i) for i in x]
    w(json.load(open(os.path.join(D, s + ".json"), encoding="utf-8"))); return re.sub(r"\s+", " ", " ".join(out))
R = lambda p: open(os.path.join(S, p), encoding="utf-8").read()
def now_text(a):   # what a claim says today: struck text, "superseded" marks and labels left out
    x = re.sub(r'<s>.*?</s>|<span class="sup">.*?</span>|<span class="chip[^>]*>.*?</span>', " ", a, flags=re.S); x = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", x)))
    return re.sub(r"\s+([.,;)])", r"\1", re.search(r"maturity \d (.*?) In short:", x).group(1)).replace("( ", "(").strip()
_num = lambda s: [float(x.replace(",", "")) for x in re.findall(r"\d[\d,]*\.?\d*", s)]
def agrees(n, phrases):   # each number in n equals a number in the named sheet text, rounded as the claim rounds it
    d = len(n.split()[0].rstrip("%").split(".")[1]) if "." in n.split()[0] else 0
    return all(any(round(w, d) == v or (d == 0 and v >= 1000 and round(w, -2) == v) for q in phrases for w in _num(q)) for v in _num(n))
def claims(cfg=None, holds=None):
    """returns {claim: [what is wrong]}"""
    cfg = cfg or json.load(open(os.path.join(ROOT, "tools/claims_vs_drawings.json"))); T = {}; bad = {}; reg = sheet("D-003")
    dash = {b["id"]: b for a, b, *_ in json.load(open(os.path.join(S, "assets/data/claims_dashboard.json")))["claims"]}
    first = {b["id"]: a for a, b, *_ in json.load(open(os.path.join(S, "assets/data/claims_dashboard.json")))["claims"]}; arts = {a[4:9]: a for a in re.split(r'(?=id="PC-\d\d")', R("claims.html"))[1:]}
    for i, c in dash.items():
        e = []
        if i not in cfg["claims"] and i not in cfg["not_drawn"]: e.append("no sheet text named")
        for s, t in cfg["claims"].get(i, []):
            T.setdefault(s, sheet(s)); t in T[s] or e.append(f"{s} does not say '{t}'")
        for h in (holds or {}).get(i, c.get("holds_open", [])):
            if re.search(rf"HOLD {h} RESOLVED", reg): e.append(f"HOLD {h} is resolved on D-003")
        t = now_text(arts[i]); x = first[i]
        if x.get("now") != t: e.append("claims_dashboard.json does not hold the page's current wording")
        for n in c.get("numbers") or []:
            if n.replace(" degC", "") not in t: e.append(f"its number {n} is not in its wording")
            if i in cfg["claims"] and n not in cfg.get("number_notes", {}).get(i, {}) and not agrees(n, [q[1] for q in cfg["claims"][i]]): e.append(f"its number {n} is not on the sheets it names")
        if e: bad[i] = e
    return bad
def level(x):   # the catalog's maturity cell starts with, or names, a level
    m = re.search(r"\b([0-5])(?:\.0)?\b", str(x)); return int(m.group(1)) if m else 1
def maturity(dash=None):
    """E-518 (blind review P409): no headline claim stands above the best experiment it cites; Sourced needs a named outside source; page, table, summary and data file agree"""
    d = dash or json.loads(R("assets/data/claims_dashboard.json")); c = json.loads(R("assets/data/catalog.json")); E = {r[0]: r[7] for r in c["Experiments"]["rows"]}; K = {r[0] for r in c["Sources"]["rows"]}; t = R("claims.html"); f = []
    A = {a[4:9]: a for a in re.split(r'(?=id="PC-\d\d")', t)[1:]}; T = dict(re.findall(r'<a href="#(PC-\d\d)">PC-\d\d</a></td><td>[^<]*</td><td>[^<]*</td><td class="num">(\d)</td>', t)); W = {1: "Asserted", 2: "Sourced", 3: "Recomputed", 4: "Independently re-derived", 5: "Stress-tested"}; n = {}
    plain = lambda x: re.sub(r"\s+", " ", re.sub(r"~~.*?~~", " ", html.unescape(re.sub(r"<[^>]+>", " ", re.sub(r'<s>.*?</s>|<span class="sup">.*?</span>', " ", x, flags=re.S))))).strip()
    for _, b, *_ in d["claims"]:
        i, m = b["id"], b["maturity"]; n[m] = n.get(m, 0) + 1; src = b.get("sources") or []; miss = [x for x in b["experiments"] if x not in E] + [x for x in src if x not in K]
        if miss: f.append(f"{i} cites {miss}, not in the catalog")
        cap = max([level(E[x]) for x in b["experiments"] if x in E] + ([2] if src else []) + [1])
        if m > cap: f.append(f"{i} shows maturity {m}; what it cites supports {cap}")
        row = lambda h: plain(re.search(rf"<tr><th>{h}</th><td>(.*?)</td></tr>", A[i], re.S).group(1))
        if T.get(i) != str(m) or f"maturity {m}</summary>" not in A[i]: f.append(f"{i}: the table or the heading on claims.html does not show maturity {m}")
        for h, v in (("3 Maturity", f"{m} {W[m]}. {b['maturity_basis']}"), ("6 Failure cases", b.get("failure_case", ""))):
            if row(h) != plain(v): f.append(f"{i}: row '{h}' on claims.html and in claims_dashboard.json differ")
        if plain(re.search(r"<b>In short:</b>(.*?)</p>", A[i], re.S).group(1)) != plain(b.get("plain", "")): f.append(f"{i}: 'In short' on claims.html and in claims_dashboard.json differ")
    L = ", ".join(f"{n[k]} at level {k}" for k in sorted(n))
    if not d["summary"]["levels"].startswith(L + " ") or L not in plain(t): f.append(f"the levels are {L}; the page or the data file says otherwise")
    return f
def counts(rev, n):
    f = []; b = json.loads(R("assets/data/baseline.json"))
    if (b.get("revision"), b.get("sheets")) != (rev, n): f.append(f"baseline.json says {b.get('revision')}, {b.get('sheets')} sheets; the package is {rev}, {n}")
    for p, pat in (("index.html", r'<div class="stat">(\d+)<small>engineering drawing sheets'), ("drawings.html", r'<p class="lede">(\d+) engineering sheets')):
        for m in [re.search(pat, R(p))]:
            if not m: f.append(f"{p}: sheet count not found")
            elif int(m.group(1)) != n: f.append(f"{p} says {m.group(1)} sheets, the package has {n}")
    for q in sorted(glob.glob(os.path.join(ROOT, "site", "*.html"))):   # blind review P414 (E-522): readiness.html still gave Rev GB two revisions later
        u = re.sub(r"<s>.*?</s>", " ", open(q, encoding="utf-8").read(), flags=re.S)
        for k, v in re.findall(r"(\d+)-sheet drawing package \(?Rev ([A-Z]+)", u) + [(k, rev) for k in re.findall(r"current drawing package(?:,| \() ?(\d+) sheets", u)]:
            if (int(k), v) != (n, rev): f.append(f"{os.path.basename(q)} names a drawing package of {k} sheets, Rev {v}; it is {n} sheets, Rev {rev}")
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
    f += maturity()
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
