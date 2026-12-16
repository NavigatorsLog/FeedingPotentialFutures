"""Release assumption audit (DR-136), generalised from E-403 with the same word lists and ranking. Usage: python3 assumption_audit.py catalog.json out.json
AI safety gate not yet passed; human review required (DR-25)."""
import json, os, re, sys, math, glob
ROOT = "/home/claude/m2t_research"
WEAK = ["assumed", "[cl]", "planning", "placeholder", "estimate", "typical", "rule of thumb", "no source", "unsourced", "tbd",
        "illustrative", "guess", "simulation", "simulated", "configuration", "not a design", "not measured", "stand-in", "order of magnitude"]
STRONG = ["ntrs", "doi", "table", "measured", "datasheet", "standard", "handbook", "test data", "primary"]
cat = json.load(open(sys.argv[1]))
pass  # release audit: current catalog
rows = [(sec, r) for sec in cat for r in (cat[sec]["rows"] if isinstance(cat[sec], dict) and "rows" in cat[sec] else [])]
text_of = {r[0]: " ".join(str(x) for x in r) for _, r in rows if isinstance(r, list) and r}
def load(eid):
    pat = re.compile(re.escape(eid) + r"(?![0-9])")
    return sum(1 for k, t in text_of.items() if k != eid and pat.search(t))
def grade(s):
    s2 = s.lower(); w = sum(s2.count(x) for x in WEAK); st = sum(s2.count(x) for x in STRONG)
    return max(0, w - st) + (1 if len(s.strip()) < 25 else 0)
def chase(s):
    ext = [text_of[m] for m in re.findall(r"\b(?:C|SRC|OI|E)-\d+\b", s) if m in text_of]
    return s + " || " + " || ".join(ext)
recs = []
dirs = sorted(d for d in os.listdir(ROOT) if re.fullmatch(r"E\d{3}", d))
for d in dirs:
    n = int(d[1:])
    pass
    eid = f"E-{n:03d}"; L = load(eid)
    for f in glob.glob(os.path.join(ROOT, d, "*.json")):
        b = os.path.basename(f).lower()
        if not (b.startswith(("sources", "inputs", "params")) or "_sources" in b): continue
        try: J = json.load(open(f))
        except Exception: continue
        def walk(x, path):
            if isinstance(x, dict):
                txt = next((x[k] for k in ("src", "source", "basis") if isinstance(x.get(k), str)), None)
                nums = [k for k, v in x.items() if isinstance(v, (int, float)) and not isinstance(v, bool)]
                if txt is not None and nums:
                    full = chase(txt); w = grade(full)
                    recs.append(dict(exp=eid, file=os.path.relpath(f, ROOT), path=path, keys=nums[:4], src=txt[:300], weak=w, load=L,
                                     score=w * math.log(1 + L)))
                for k, v in x.items(): walk(v, path + "/" + str(k))
            elif isinstance(x, list):
                for i, v in enumerate(x): walk(v, path + f"[{i}]")
        walk(J, "")
recs.sort(key=lambda r: (-r["score"], -r["load"]))
for i, r in enumerate(recs): r["rank"] = i + 1
pos = [r for r in recs if r["exp"] in ("E-064", "E-068") and "tray_water" in r["path"]]  # kept as a standing positive control
neg = [r for r in recs if r["exp"] == "E-068" and r["path"].strip("/").startswith("cp_water")]
med = len(recs) / 2
out = dict(n=len(recs), n_dirs=sum(1 for d in dirs if int(d[1:]) < 400),
           positive=[dict(rank=r["rank"], file=r["file"], path=r["path"], weak=r["weak"], load=r["load"]) for r in pos],
           negative=[dict(rank=r["rank"], file=r["file"], path=r["path"]) for r in neg], median_rank=med,
           PASS=bool(pos) and min(r["rank"] for r in pos) <= 10 and bool(neg) and all(r["rank"] > med for r in neg),
           top=recs[:40])
json.dump(out, open(sys.argv[2], "w"), indent=1)
print(json.dumps({k: out[k] for k in ("n", "n_dirs", "positive", "negative", "median_rank", "PASS")}, indent=1))
