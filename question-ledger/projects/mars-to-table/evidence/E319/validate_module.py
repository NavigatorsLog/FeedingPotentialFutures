"""E-319 A5: reject walkthrough data that shows anything without a source. Usage: python3 validate_module.py module1.json"""
import json, sys
d = json.load(open(sys.argv[1])); bad = []
REC = json.load(open("/home/claude/m2t_research/E318/connections_D300.json"))
ends = {e for r in REC["records"] for e in (r["from"], r["to"])}
for n in d["nodes"]:
    if n["id"] not in ends and n["id"] not in REC["out_of_scope"]: bad.append(f"node {n['id']} has no reviewed record")
for l in d["links"]:
    if not l.get("source") or not l.get("line"): bad.append(f"link {l['id']} has no source or line")
    if not any(r["from"] == l["from"] and r["to"] == l["to"] and r["line"] == l["line"] for r in REC["records"]): bad.append(f"link {l['id']} not in E-318 records")
for p in d["pipes"]:
    if not p.get("source", "").startswith("D-300"): bad.append(f"pipe {p['id']} has no drawing source")
if "Nothing here is measured" not in d.get("status", ""): bad.append("status line missing")
if "Schematic" not in d.get("layout", ""): bad.append("layout note missing")
print(json.dumps(dict(ok=not bad, problems=bad[:20], n_problems=len(bad))))
sys.exit(0 if not bad else 1)
