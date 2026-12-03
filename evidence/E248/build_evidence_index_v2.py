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
# E-248 (OI-318): sheets, holds, occupancy holds, public claims and hazard groups are hashed from their own records,
# no longer marked 'present'. Living registers under site/ stay pinned to the release as whole files (they are rebuilt
# every release, so a file hash would make every answer stale each time), but each record inside them is hashed here.
import csv, io
DR = f"{P}/evidence/drawings"
sheets = {}
for f in sorted(glob.glob(os.path.join(DR, "D-*.json"))):
    d = json.load(open(f)); sheets[d["sheet"]] = d
def sheet_content(d):   # what the sheet says; the title block (revision letter, date, checker) is left out so a re-issue alone changes nothing
    return {"title": d.get("title"), "texts": sorted([t["text"], t.get("role") or "", sorted(t.get("src") or [])] for t in d["texts"] if t.get("role") != "titleblock"),
            "symbols": d["symbols"], "lines": d["lines"], "holds": d["holds"], "hold_refs": d["hold_refs"]}
for k, d in sheets.items():
    idx[k] = {"kind": "Sheet", "h": H(json.dumps(sheet_content(d), sort_keys=True, ensure_ascii=False)), "where": os.path.relpath(f"{DR}/{k}.json", R)}
holds = {}
for k, d in sheets.items():
    for h, oi in d["holds"].items(): holds.setdefault(h, []).append(["owner", k, oi])
    for t in d["texts"]:
        for h in re.findall(r"HOLD \d+", t["text"]):
            # E-248 v2 (post hoc, after C1): "HOLD 133 to 161" is a range heading, not a statement about HOLD 133
            if re.search(re.escape(h) + r"\s*(to|-|\u2013)\s*\d", t["text"]): continue
            holds.setdefault(h, []).append(["text", k, t["text"]])
for h, rows in holds.items():
    idx[h] = {"kind": "Hold", "h": H(json.dumps(sorted(rows), ensure_ascii=False)), "where": os.path.relpath(DR, R)}
haz_files = [os.path.join(R, cfg["site_dir"], "files", f) for f in ("hazard_register_status_rev_AE.csv", "hazard_register_addendum_A1.csv")]
# E-248 v2 (post hoc, after R2 failed): the full register (E-079, G001 to G178), the master validation register and the other
# register copies in the project's evidence folder are records of hazard groups too; v1 read only the two site files.
haz_files += sorted(glob.glob(f"{P}/evidence/*.csv"))
haz, occ = {}, {}
for hf in haz_files:
    for row in csv.reader(io.StringIO(open(hf, encoding="utf-8").read())):
        if row and re.fullmatch(r"G\d{3}", row[0].strip()): haz.setdefault(row[0].strip(), []).append([os.path.basename(hf)] + row)
        if "Master_validation_register" in hf or "P0_review_packet" in hf: continue   # v2: occupancy holds come from the hazard registers and drawings, not from every register row that mentions one
        for o in set(re.findall(r"\bOH-0\d\b", ",".join(row))): occ.setdefault(o, []).append([os.path.basename(hf)] + row)
for k, d in sheets.items():
    for t in d["texts"]:
        for o in set(re.findall(r"\bOH-0\d\b", t["text"])): occ.setdefault(o, []).append(["sheet", k, t["text"]])
for g, rows in haz.items(): idx[g] = {"kind": "HazardGroup", "h": H(json.dumps(rows, ensure_ascii=False)), "where": "site/files (hazard registers)"}
for o, rows in occ.items(): idx[o] = {"kind": "OccupancyHold", "h": H(json.dumps(sorted(rows), ensure_ascii=False)), "where": "site/files and drawings"}
cl = json.load(open(os.path.join(R, cfg["site_dir"], "assets/data/claims_dashboard.json")))["claims"]
pcs = {}
for c in cl:
    for part in (c if isinstance(c, list) else [c]):
        if isinstance(part, dict) and part.get("id"): pcs.setdefault(part["id"], []).append(part)
for pc, parts in pcs.items(): idx[pc] = {"kind": "PublicClaim", "h": H(json.dumps(parts, sort_keys=True, ensure_ascii=False)), "where": "site/assets/data/claims_dashboard.json"}
# An ID mentioned on the site with no record of its own is listed, never given a placeholder (it fails L6 if cited).
site_txt = ""
for f in sorted(glob.glob(os.path.join(R, cfg["site_dir"], "*.html"))): site_txt += open(f, encoding="utf-8").read()
unrecorded = sorted({m for pat in (r"HOLD \d+", r"\bD-\d{3}\b", r"\bOH-0\d\b", r"\bPC-\d\d\b", r"\bG\d{3}\b") for m in re.findall(pat, site_txt)} - set(idx))
json.dump(unrecorded, open(f"{P}/evidence_unrecorded.json", "w"), indent=0)
json.dump({"n": len(idx), "ids": idx}, open(f"{P}/evidence_index.json", "w"), indent=0, sort_keys=True)
print("evidence ids", len(idx), "unrecorded mentions", len(unrecorded))
