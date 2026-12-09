import json, glob, re
R = "/home/claude/m2t_research"; D = json.load(open("/home/claude/m2t_site2/site/assets/data/decisions.json")); LOG = {d["id"]: d for d in D}
STOP = set("a an the of and or to for in on at by with is be as from its it not but".split())
def words(t): return {w for w in re.findall(r"[a-z0-9]+", t.lower()) if w not in STOP and len(w) > 2}
out = {"files": [], "collisions": [], "missing": [], "matched": []}
for f in sorted(glob.glob(f"{R}/**/DR-*.md", recursive=True)):
    for m in re.finditer(r"^# (DR-\d+): (.+)$", open(f, errors="replace").read(), re.M):
        num, title = m.group(1), m.group(2); rec = {"file": f.replace(R + "/", ""), "id": num, "title": title}
        out["files"].append(rec)
        if num not in LOG: out["missing"].append(rec); continue
        w = words(title); ov = len(w & words(LOG[num]["title"])) / max(1, len(w))
        rec["log_title"] = LOG[num]["title"]; rec["overlap"] = round(ov, 2)
        (out["matched"] if ov >= 0.5 else out["collisions"]).append(rec)
import glob as g
cited = set()
for f in g.glob("/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers/*.json"):
    h = json.load(open(f))["history"][-1]; cited |= set(re.findall(r"DR-\d+", h["basis"] + " " + " ".join(h.get("evidence") or [])))
out["cited_not_in_log"] = sorted(c for c in cited if c not in LOG)
out["controls"] = {"E258_DR93_flagged": any(c["file"].endswith("E258/DR-93.md") for c in out["collisions"]),
                   "a_matched_file_not_flagged": bool(out["matched"])}
json.dump(out, open("results_E350_sweep.json", "w"), indent=1)
print(len(out["files"]), "files;", "collisions", [(c["file"], c["id"], c["title"][:60], c.get("log_title", "")[:50], c.get("overlap")) for c in out["collisions"]])
print("missing", [(c["file"], c["id"]) for c in out["missing"]]); print("matched", len(out["matched"]), "cited not in log", out["cited_not_in_log"], out["controls"])
