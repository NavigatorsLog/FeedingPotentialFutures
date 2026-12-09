"""E-341 (OI-440): one-time backfill. For each answer's current-release entry that names an open item as its fix (OI-n) without
a pinned hash for it, add that item's current hash to evidence_hashes. Changes evidence_hashes only; the answer text, answer hash
and review are untouched. Usage: python3 backfill_fix_pins.py REPO_QUESTION_LEDGER_DIR [--dry]"""
import json, sys, os, re, glob, importlib.util
QL = sys.argv[1]; DRY = "--dry" in sys.argv; P = "projects/mars-to-table"
os.chdir(QL); sys.argv = [sys.argv[0], P]
spec = importlib.util.spec_from_file_location("cl", "tools/check_ledger.py"); cl = importlib.util.module_from_spec(spec)
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): spec.loader.exec_module(cl)
n = 0; files = 0; missing = []
for f in sorted(glob.glob(f"{P}/answers/*.json")):
    d = json.load(open(f)); ch = False
    for h in d["history"]:
        if h.get("release") != cl.rel: continue
        fx = h.get("fix") or ""
        if re.fullmatch(r"OI-\d+", fx) and fx not in h.get("evidence_hashes", {}):
            hv = cl.ev_hash(fx)
            if hv is None: missing.append((d["qid"], fx)); continue
            h.setdefault("evidence_hashes", {})[fx] = hv; n += 1; ch = True
    if ch and not DRY: json.dump(d, open(f, "w"), indent=1, ensure_ascii=False); files += 1
print(json.dumps({"release": cl.rel, "pinned": n, "files_written": files, "dry": DRY, "fix_not_in_index": missing[:20], "n_missing": len(missing)}))
