"""Build projects/<p>/evidence_index.json: every ID an answer may cite, with a hash of its current content.
Evidence must live in this repository so the check can be rerun by anyone (and by GitHub Actions).
Usage: python3 tools/build_evidence_index.py projects/mars-to-table"""
import json, hashlib, re, sys, os, glob
P = sys.argv[1]; cfg = json.load(open(f"{P}/config.json")); R = cfg["repo_root"]
H = lambda s: hashlib.sha256(s.encode("utf-8")).hexdigest()[:16]
idx = {}
cat = json.load(open(os.path.join(R, cfg["catalog"])))
for table, v in cat.items():
    for row in v["rows"]:
        if row and isinstance(row[0], str) and re.match(r"^[A-Z]+-\d", row[0]):
            idx[row[0]] = {"kind": table, "h": H(json.dumps(row, ensure_ascii=False)), "where": cfg["catalog"]}
for d in json.load(open(os.path.join(R, cfg["decisions"]))):
    idx[d["id"]] = {"kind": "Decision", "h": H(json.dumps(d, ensure_ascii=False)), "where": cfg["decisions"]}
tp = open(os.path.join(R, cfg["test_procedures"]), encoding="utf-8").read()
for m in sorted(set(re.findall(r"TP-\d\d", tp))):
    i = tp.find(m); idx[m] = {"kind": "TestProcedure", "h": H(tp[i:i + 4000]), "where": cfg["test_procedures"]}
site_txt = ""
for f in sorted(glob.glob(os.path.join(R, cfg["site_dir"], "*.html"))):
    site_txt += open(f, encoding="utf-8").read()
for m in sorted(set(re.findall(r"HOLD (\d+)", site_txt)), key=int):
    idx[f"HOLD {m}"] = {"kind": "Hold", "h": "present", "where": cfg["site_dir"]}
for m in sorted(set(re.findall(r"\b(D-\d{3})\b", site_txt))):
    idx[m] = {"kind": "Sheet", "h": "present", "where": cfg["site_dir"]}
for m in sorted(set(re.findall(r"\b(OH-0\d)\b", site_txt))):
    idx[m] = {"kind": "OccupancyHold", "h": "present", "where": cfg["site_dir"]}
for m in sorted(set(re.findall(r"\b(PC-\d\d)\b", site_txt))):
    idx[m] = {"kind": "PublicClaim", "h": "present", "where": cfg["site_dir"]}
for m in sorted(set(re.findall(r"\b(G\d{3})\b", site_txt))):
    idx[m] = {"kind": "HazardGroup", "h": "present", "where": cfg["site_dir"]}
for f in sorted(glob.glob(os.path.join(os.path.dirname(P) if False else P, "evidence", "*.csv"))):
    t = open(f, encoding="utf-8").read()
    for m in sorted(set(re.findall(r"\b(G\d{3})\b", t))):
        idx.setdefault(m, {"kind": "HazardGroup", "h": "present", "where": os.path.relpath(f, R)})
json.dump({"n": len(idx), "ids": idx}, open(f"{P}/evidence_index.json", "w"), indent=0, sort_keys=True)
print("evidence ids", len(idx))
