"""E-321 (extends E-319's validator to more than one sheet): reject walkthrough data that shows anything without a source.
Usage: python3 validate_module.py DATA.json RECORDS.json"""
import json, sys
d = json.load(open(sys.argv[1])); REC = json.load(open(sys.argv[2])); bad = []
ends = {e for r in REC["records"] for e in (r["from"], r["to"])}
for n in d["nodes"]:
    nm = n.get("name", n["id"])
    if nm not in ends and nm not in REC["out_of_scope"]: bad.append(f"node {n['id']} has no reviewed record")
for l in d["links"]:
    if not l.get("source") or not l.get("line"): bad.append(f"link {l['id']} has no source or line")
for p in d["pipes"]:
    if " Rev EG, drawing line " not in p.get("source", ""): bad.append(f"pipe {p['id']} has no drawing source")
if "Nothing here is measured" not in d.get("status", ""): bad.append("status line missing")
if "Schematic" not in d.get("layout", ""): bad.append("layout note missing")
print(json.dumps(dict(ok=not bad, problems=bad[:20], n_problems=len(bad)))); sys.exit(0 if not bad else 1)
