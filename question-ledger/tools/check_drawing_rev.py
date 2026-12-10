"""Drawing revision check (E-360, outside review R-13).
FAIL if any evidence drawing copy (evidence/drawings/D-*.json) is not at the published package's revision.
WARN for each walkthrough model built from an older revision; says whether that sheet's wording changed, when a superseded copy of the older revision is kept.
Usage: python3 check_drawing_rev.py REPO_ROOT -> JSON; exit 1 on FAIL."""
import json, glob, os, re, sys
R = sys.argv[1]; DR = f"{R}/question-ledger/projects/mars-to-table/evidence/drawings"
pk = sorted(glob.glob(f"{R}/site/files/Mars_to_Table_Drawing_Package_*_Rev*.pdf"))
cur = re.search(r"_Rev([A-Z]{2})\.pdf$", pk[-1]).group(1) if pk else None
norm = lambda t: re.sub(r"\s+", " ", re.sub(r"\bRev ?E[A-Z]\b|\bREV E[A-Z]\b|\b20\d\d-\d\d-\d\d\b", "", t)).strip()
words = lambda d: {norm(x["text"]) for x in d.get("texts", [])}
bad = []
for f in sorted(glob.glob(f"{DR}/D-*.json")):
    d = json.load(open(f)); rv = (d.get("title_block") or {}).get("rev")
    if rv != cur: bad.append([os.path.basename(f), rv])
warn = []
for f in sorted(glob.glob(f"{R}/site/walkthrough/data/module*.json")):
    m = json.load(open(f)); rv = m.get("rev"); sheets = m.get("sheets") or [m.get("sheet")]
    if rv and cur and rv != cur:
        for s in sheets:
            old = f"{DR}/superseded_Rev{rv}/{s}.json"; new = f"{DR}/{s}.json"
            if os.path.exists(old) and os.path.exists(new):
                changed = words(json.load(open(old))) != words(json.load(open(new)))
                warn.append([os.path.basename(f), s, rv, "wording changed since" if changed else "wording unchanged"])
            else: warn.append([os.path.basename(f), s, rv, "cannot compare (no superseded copy)"])
out = {"package_rev": cur, "verdict": "FAIL" if bad or not cur else "PASS", "stale_evidence_copies": len(bad), "first": bad[:5], "walkthrough_warnings": warn}
print(json.dumps(out)); sys.exit(1 if out["verdict"] == "FAIL" else 0)
