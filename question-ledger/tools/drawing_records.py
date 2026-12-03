"""Copy a drawing revision's content records into the repository (E-248, OI-318).
Keeps what a drawing says (texts with role and sources, symbol tags, line ids, holds, title block) and drops geometry,
so a sheet's evidence hash changes when its content changes, not when a label moves.
Usage: python3 tools/drawing_records.py MANIFEST_DIR projects/mars-to-table   (decoy sheets are skipped)"""
import json, sys, os, glob
SRC, P = sys.argv[1], sys.argv[2]
OUT = f"{P}/evidence/drawings"; os.makedirs(OUT, exist_ok=True)
n = 0; rev = set()
for f in sorted(glob.glob(os.path.join(SRC, "manifest_*.json"))):
    m = json.load(open(f))
    if m.get("decoy"): continue
    r = {"sheet": m["sheet"], "title": m.get("title"), "title_block": m.get("title_block", {}),
         "texts": [{"text": t["text"], "role": t.get("role"), "src": t.get("src") or []} for t in m.get("texts", [])],
         "symbols": sorted({(s.get("type"), s.get("tag") or "") for s in m.get("symbols", [])}),
         "lines": sorted({(l.get("id") or "", l.get("kind") or "") for l in m.get("lines", [])}),
         "holds": m.get("holds", {}), "hold_refs": sorted(m.get("hold_refs", []))}
    json.dump(r, open(f"{OUT}/{m['sheet']}.json", "w"), indent=0, ensure_ascii=False); n += 1
    rev.add(m.get("title_block", {}).get("rev"))
print(json.dumps({"sheets": n, "revisions": sorted(x for x in rev if x)}))
