import json, re, glob, sys, html
S = "/home/claude/m2t_site2/site"
def unstruck(t): return re.sub(r"~~.*?~~|<s>.*?</s>|<del>.*?</del>", lambda m: " " * len(m.group(0)), t, flags=re.S)
hits = []
for f in sorted(glob.glob(f"{S}/assets/data/*.json")) + sorted(glob.glob(f"{S}/*.html")):
    t = open(f, errors="replace").read(); u = unstruck(t)
    for m in re.finditer(r"DR-93", u):
        ctx = u[max(0, m.start() - 120): m.start() + 120]
        if re.search(r"plant|precursor|\bA2\b|lead|whole-stay", ctx, re.I):
            row = re.findall(r'"((?:E|OI|REQ|Q|CQ|DR)-\d+)"', t[max(0, m.start() - 4000): m.start()])
            hits.append({"file": f.replace(S + "/", ""), "near": row[-1] if row else None, "ctx": re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", " ", ctx)))[60:200]})
oxy = []
for q in ("Q-0507", "Q-1484", "Q-2466", "Q-1792"):
    h = json.load(open(f"/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/answers/{q}.json"))["history"][-1]["basis"]
    oxy.append(any(re.search(r"plant|precursor|\bA2\b|lead|whole-stay", unstruck(h)[max(0, m.start()-120): m.start()+120], re.I) for m in re.finditer("DR-93", unstruck(h))))
out = {"hits": hits, "n": len(hits), "oxygen_uses_flagged": oxy}
json.dump(out, open(sys.argv[1], "w"), indent=1); print(out["n"], sorted({(h["file"], h["near"]) for h in hits}), "oxy flagged:", oxy)
