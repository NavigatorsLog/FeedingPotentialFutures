"""Does the home page name the current drawing revision and the true number of sheets beside it? (2026-12-31: it still said Rev GO in the release of Rev GP; the footers were right.) Since 2027-01-01 also: does the drawings page name it in its heading and under every sheet? (A reader found 72 captions still on Rev GO in the draft of Rev GS.)
python3 tools/check_page_labels.py [ROOT]. AI safety gate not yet passed; human review required (DR-25)."""
import json, os, re, sys
R = sys.argv[1] if len(sys.argv) > 1 else "."; r = json.load(open(os.path.join(R, "site/release.json"), encoding="utf-8")); t = open(os.path.join(R, "site/index.html"), encoding="utf-8").read()
m = re.findall(r'<div class="stat">(\d+)<small>engineering drawing sheets \(Rev ([A-Z]+)\)', t); bad = [x for x in m if x != (str(r["drawing_sheets"]), r["drawing_revision"])] or ([] if len(m) == 1 else ["the line is missing or stands twice"])
d = open(os.path.join(R, "site/drawings.html"), encoding="utf-8").read(); caps = re.findall(r'<div class="cap"><b>(D-\d+) · Rev ([A-Z]+)</b>', d); heads = re.findall(r'DRAWINGS · REV ([A-Z]+)', d)
bad += [c for c in caps if c[1] != r["drawing_revision"]] + ([] if heads == [r["drawing_revision"]] else [("drawings page heading", heads)]) + ([] if len(set(c[0] for c in caps)) == r["drawing_sheets"] else [f"{len(caps)} sheet captions"])
print("page labels:", "PASS" if not bad else f"FAIL {bad}, release.json says {r['drawing_sheets']} sheets, Rev {r['drawing_revision']}"); sys.exit(bool(bad))
