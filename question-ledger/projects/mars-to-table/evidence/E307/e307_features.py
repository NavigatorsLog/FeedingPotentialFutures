"""E-307 instrument part 1: code each written test procedure from TP-V7 by frozen keyword rules, and count
ledger answers that cite it. Output features_E307.json. No weights or ranking here."""
import re, json, glob, os, sys
TP = sys.argv[1]; LEDGER = sys.argv[2]
s = open(TP).read()
secs = {}
for p in re.split(r"<h[23][^>]*>", s):
    m = re.match(r"((?:TP-\d{2})|(?:P\d))\b", p)
    if not m: continue
    t = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", p))
    secs.setdefault(m.group(1), t)
ROOM = ["VC-E-01", "true-pressure room", "Earth twin", "Earth-twin", "ordinary-air room", "all 36 dishes", "every room", "shared cell", "grow-out", "true-room chamber"]
feat = {}
for k, t in secs.items():
    title = t.split(" | ")[0][:160] if " | " in t else t[:160]
    head = t[:400]
    f = {"title": t[:140],
         "oh_closes": sorted(set(re.findall(r"closes (OH-0\d)", head))),
         "oh_part": sorted(set(re.findall(r"part of (OH-0\d)", head))),
         "holds": sorted(set(re.findall(r"HOLDs? (\d+)", head))),
         "headline": sorted(set(re.findall(r"\b(PC-\d+|REQ-\d+)", head))),
         "blocked": bool(re.search(r"cannot run until", head)),
         "scale": ("desk" if re.search(r"desk first|rig design", head) else
                   "room" if any(w in t for w in ROOM) else
                   "maker" if re.search(r"maker", head) else "bench")}
    feat[k] = f
# ledger: answers whose latest record cites the procedure id as a whole word in basis, evidence or fix, split by answer
cnt = {k: {"No": 0, "Yes": 0, "N/A": 0} for k in feat}
for fn in glob.glob(os.path.join(LEDGER, "answers", "Q-*.json")):
    h = json.load(open(fn))["history"][-1]
    blob = " ".join([h.get("basis", ""), " ".join(h.get("evidence") or []), str(h.get("fix") or "")])
    for k in feat:
        if re.search(r"(?<![\w-])" + re.escape(k) + r"(?![\w])", blob):
            cnt[k][h["answer"]] = cnt[k].get(h["answer"], 0) + 1
for k in feat: feat[k]["ledger"] = cnt[k]
json.dump(feat, open("features_E307.json", "w"), indent=1)
print(len(feat), "procedures coded")
