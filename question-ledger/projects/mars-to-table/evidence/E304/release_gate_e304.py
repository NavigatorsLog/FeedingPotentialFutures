"""Release manifest and publish gate (R-04, finding 6).

Writes site/release.json from the built site, the drawing package PDF, the research catalog and the drawing
manifests, then checks that every page agrees with it. Returns a list of failures; fpf.py refuses to finish
(exit 1) if the list is not empty, so a mismatched site is never copied to the repo.
AI safety gate not yet passed; human review required (DR-25).
"""
import glob, hashlib, html, json, os, re, sys, datetime
from pypdf import PdfReader

RESEARCH = "/home/claude/m2t_research/E071"

def _text(path):
    s = open(path, encoding="utf-8").read()
    live = re.sub(r"<s>.*?</s>", " ", s, flags=re.S)  # E-218: struck (superseded) text is not a current claim
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", live)).split()), s

def _sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()

def _holds(rev):
    tot, res = set(), set()
    for f in ("manifest_D-003.json", "manifest_D-005.json"):
        p = os.path.join(RESEARCH, "rev" + rev, f)
        if not os.path.exists(p): return None
        t = [x.get("text", x.get("s", "")) if isinstance(x, dict) else str(x) for x in json.load(open(p))["texts"]]
        for i, s in enumerate(t):
            m = re.fullmatch(r"HOLD (\d+)", s.strip())
            if m and i + 1 < len(t):
                tot.add(int(m.group(1)))
                if t[i + 1].startswith("RESOLVED"): res.add(int(m.group(1)))
    return {"numbered": len(tot), "first": min(tot), "last": max(tot), "resolved": len(res), "open": len(tot) - len(res)}

def _hold_refs(rev, data_json):
    """E-212: every hold a sheet's plain-language text names (outside strike-through) must be labelled on that sheet
    or on a sheet the same text names, and a resolved hold may only be named as resolved."""
    d = os.path.join(RESEARCH, "rev" + rev); T = lambda x: x.get("text", "") if isinstance(x, dict) else str(x)
    if not os.path.exists(data_json) or not os.path.exists(os.path.join(d, "manifest_D-003.json")): return []
    labels, resolved = {}, set()
    for f in glob.glob(os.path.join(d, "manifest_D-*.json")):
        m = json.load(open(f)); ts = [T(x) for x in m["texts"]]
        labels[m["sheet"]] = {int(x) for t in ts for x in re.findall(r"^HOLD (\d+)$", t.strip())}
        if m["sheet"] in ("D-003", "D-005"):
            for i, t in enumerate(ts):
                k = re.fullmatch(r"HOLD (\d+)", t.strip())
                if k and i + 1 < len(ts) and ts[i + 1].startswith("RESOLVED"): resolved.add(int(k.group(1)))
    out = []
    for sh in json.load(open(data_json))["sheets"]:
        sid = sh["id"]
        if sid in ("D-003", "D-005"): continue
        txt = re.sub(r"<s>.*?</s>|~~.*?~~", " ", sh.get("open", ""))
        named = {sid} | set(re.findall(r"D-\d{3}", txt))
        for sent in re.split(r"(?<=[.;])\s", txt):
            for grp in re.findall(r"HOLDs? ([\d ,to and]+)", sent):
                ns = set()
                for a, b in re.findall(r"(\d+) to (\d+)", grp): ns |= set(range(int(a), int(b) + 1))
                ns |= {int(x) for x in re.findall(r"\d+", re.sub(r"\d+ to \d+", "", grp))}
                for n in ns:
                    if n in resolved:
                        if "resolved" not in sent.lower(): out.append(f"drawings_explained {sid}: HOLD {n} is resolved but not named as resolved")
                    elif not any(n in labels.get(x, set()) for x in named):
                        out.append(f"drawings_explained {sid}: HOLD {n} is not labelled on {sid} or on a sheet the text names")
    return out

def card_titles(name, raw):
    """E-304 T1: every sheet card (data-title="D-nnn ...") has a non-empty title. The Rev EE deploy check found an untitled D-006 card the gate had let through."""
    return [f"T1: {name}: sheet card {sid} has no title" for sid, title in re.findall(r'data-title="(D-\d{3})\s*([^"]*)"', raw) if not title.strip()]

def build_and_check(site):
    fails = []
    pk = sorted(glob.glob(os.path.join(site, "files", "Mars_to_Table_Drawing_Package_*.pdf")))
    if len(pk) != 1:
        return [f"expected exactly one drawing package in files/, found {len(pk)}"]
    rev = re.search(r"Rev([A-Z]+)\.pdf$", pk[0]).group(1)
    rd = PdfReader(pk[0]); sheets = len(rd.pages)
    sheet_revs = set()
    for p in rd.pages: sheet_revs |= set(re.findall(r"REV ([A-Z]{1,2})\b", p.extract_text() or ""))
    if sheet_revs != {rev}: fails.append(f"package {os.path.basename(pk[0])} carries sheet revisions {sorted(sheet_revs)}, not only {rev}")
    cat_path = os.path.join(site, "assets", "data", "catalog.json"); cat = json.load(open(cat_path))
    ex = [r[0] for r in cat["Experiments"]["rows"]]
    nums = [int(x[2:]) for x in ex]
    gaps = [n for n in range(1, max(nums) + 1) if n not in nums]
    holds = _holds(rev)
    man = {
        "project": "Feeding Potential Futures (Mars to Table), Navigator's Log R&D",
        "release": f"{datetime.date.today().isoformat()}-Rev{rev}-{ex[-1]}",
        "built_utc": datetime.datetime.utcnow().replace(microsecond=0).isoformat() + "Z",
        "drawing_revision": rev, "drawing_sheets": sheets,
        "package_pdf": os.path.basename(pk[0]), "package_sha256": _sha(pk[0]),
        "catalog_sha256": _sha(cat_path), "latest_experiment": ex[-1],
        "experiment_records": len(ex),
        "experiment_counting_rule": f"one per catalog row, {ex[0]} to {ex[-1]}; numbers skipped: {gaps or 'none'}; corrected and withdrawn results stay in the count",
        "holds": holds,
        "safety_status": "AI safety gate not yet passed; human review required (DR-25)",
        "approval": "not approved; concept, not for construction (DR-25: human review required before any use; reference corrected in E-223)",
    }
    import release_docs as RD   # E-295 (OI-274, Q-1225): every included document listed (D1) and reachable (D2)
    man["document_rule"] = "every file served from site/ except robots.txt, sitemap.xml, _headers, _redirects, release.json and page assets (css, js, fonts, images); each listed with size and sha256 and reachable by links from index.html (E-295)"
    man["documents"] = RD.documents(site)
    import counting_rules as CR   # E-297 (OI-274; CQ-02): written counting rule for every public count
    man["counting_rules"] = CR.compute(site, man); man["design_figures_note"] = CR.DESIGN
    try:   # E-297: every stated count must equal its rule or be listed in count_dispositions.json
        import subprocess, tempfile
        tf = tempfile.mktemp(suffix=".json"); here = os.path.dirname(os.path.abspath(__file__))
        json.dump(man, open(os.path.join(site, "release.json"), "w"), indent=1)
        subprocess.run([sys.executable, os.path.join(here, "check_counts.py"), site, "--json", tf], check=True, capture_output=True)
        allowed = json.load(open(os.path.join(here, "count_dispositions.json")))["allowed"]
        for it in json.load(open(tf))["items"]:
            if f"{it['page']}|{it['n']}|{it['noun']}" not in allowed:
                fails.append(f"C1: {it['page']} states {it['n']} {it['noun']}s; the counting rule gives {it['total']} ({it['ctx'][-90:]})")
    except Exception as err:
        fails.append(f"C1: count check could not run ({err})")
    json.dump(man, open(os.path.join(site, "release.json"), "w"), indent=1)
    fails += RD.check(site, man["documents"])
    # checks against every built page
    for f in sorted(glob.glob(os.path.join(site, "*.html"))):
        t, raw = _text(f); name = os.path.basename(f)
        if 'http-equiv="refresh"' in raw: continue
        for r, n in set(re.findall(r"Rev ([A-Z]{1,2}) \((\d+) sheets\)", t)):
            if r != rev or int(n) != sheets: fails.append(f"{name}: label Rev {r} ({n} sheets) disagrees with Rev {rev} ({sheets} sheets)")
        for r in set(re.findall(r"· Rev ([A-Z]{1,2})\b", t)):
            if r != rev: fails.append(f"{name}: sheet card label Rev {r} disagrees with Rev {rev}")
        for m in re.findall(r'href="files/(Mars_to_Table_Drawing_Package_[^"]+\.pdf)"', raw):
            if m != man["package_pdf"]: fails.append(f"{name}: links {m}, not {man['package_pdf']}")
        if re.search(r"current Rev [A-Z]{1,2} \(superseded\)", t): fails.append(f"{name}: confusing 'current Rev .. (superseded)' wording")
        fails += card_titles(name, raw)   # E-304 T1
    home, _ = _text(os.path.join(site, "index.html"))
    if not re.search(rf"\b{len(ex)}\b numbered experiments", home): fails.append("index.html: experiment count does not match the catalog")
    if holds:
        dr, _ = _text(os.path.join(site, "drawings.html"))
        for n in re.findall(r"(\d+) holds are numbered", dr):
            if int(n) != holds["numbered"]: fails.append(f"drawings.html: says {n} holds numbered, manifests have {holds['numbered']}")
        for n in re.findall(r"(\d+) are still open", dr):
            if int(n) != holds["open"]: fails.append(f"drawings.html: says {n} open holds, manifests have {holds['open']}")
    fails += _hold_refs(rev, os.path.join(os.path.dirname(site), "data", "drawings_explained.json"))
    return fails
