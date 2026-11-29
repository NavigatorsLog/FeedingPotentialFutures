"""Release manifest and publish gate (R-04, finding 6).

Writes site/release.json from the built site, the drawing package PDF, the research catalog and the drawing
manifests, then checks that every page agrees with it. Returns a list of failures; fpf.py refuses to finish
(exit 1) if the list is not empty, so a mismatched site is never copied to the repo.
AI safety gate not passed; human review required (DR-25).
"""
import glob, hashlib, html, json, os, re, datetime
from pypdf import PdfReader

RESEARCH = "/home/claude/m2t_research/E071"

def _text(path):
    s = open(path, encoding="utf-8").read()
    return " ".join(html.unescape(re.sub(r"<[^>]+>", " ", s)).split()), s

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
        "safety_status": "AI safety gate not passed; human review required (DR-25)",
        "approval": "not approved; concept, not for construction (DR-08)",
    }
    json.dump(man, open(os.path.join(site, "release.json"), "w"), indent=1)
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
    home, _ = _text(os.path.join(site, "index.html"))
    if not re.search(rf"\b{len(ex)}\b numbered experiments", home): fails.append("index.html: experiment count does not match the catalog")
    if holds:
        dr, _ = _text(os.path.join(site, "drawings.html"))
        for n in re.findall(r"(\d+) holds are numbered", dr):
            if int(n) != holds["numbered"]: fails.append(f"drawings.html: says {n} holds numbered, manifests have {holds['numbered']}")
        for n in re.findall(r"(\d+) are still open", dr):
            if int(n) != holds["open"]: fails.append(f"drawings.html: says {n} open holds, manifests have {holds['open']}")
    return fails
