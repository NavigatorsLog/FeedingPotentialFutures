"""E-337 R2: in OI-239, OI-240 and OI-242 every HOLD n becomes n+1, old number struck through.
Check per pointer: the register text of n+1 shares more words with the item's phrase than that of n. No other open item changes."""
import json, re, copy, hashlib
P = "/home/claude/m2t_site2/site/assets/data/catalog.json"
reg = dict((n, t) for n, t in json.load(open("/home/claude/m2t_research/E333/E333_holds_rev_EH.json")))
c = json.load(open(P)); before = copy.deepcopy(c)
STOP = {"hold", "with", "from", "also", "the", "and"}
W = lambda s: {w for w in re.findall(r"[a-z0-9]{4,}", s.lower()) if w not in STOP}
log = []
for r in c["OpenItems"]["rows"]:
    if r[0] not in ("OI-239", "OI-240", "OI-242"): continue
    text = r[1]; out = []; last = 0
    for m in re.finditer(r"HOLD (\d+)", text):
        n = int(m.group(1)); phrase = text[max(last, m.start() - 110):m.start()]
        phrase = re.split(r"[;:]", phrase)[-1]
        so, sn = len(W(phrase) & W(reg[n])), len(W(phrase) & W(reg[n + 1]))
        log.append({"oi": r[0], "old": n, "new": n + 1, "phrase": phrase.strip()[:90], "reg_old": reg[n][:60], "reg_new": reg[n + 1][:60], "overlap_old": so, "overlap_new": sn, "ok": sn > so})
        out.append(text[last:m.start()] + f"~~HOLD {n}~~ HOLD {n + 1}"); last = m.end()
    r[1] = "".join(out) + text[last:]
    r[3] = r[3] + "; hold numbers corrected to the register (OI-436, E-337, 2026-12-08)"
bad = [x for x in log if not x["ok"]]
changed = [a[0] for a, b in zip(before["OpenItems"]["rows"], c["OpenItems"]["rows"]) if a != b]
print(len(log), "pointers;", "PASS" if not bad and sorted(changed) == ["OI-239", "OI-240", "OI-242"] else f"FAIL {bad} {changed}")
assert not bad and sorted(changed) == ["OI-239", "OI-240", "OI-242"]
json.dump(c, open(P, "w"), ensure_ascii=False, indent=1)
json.dump(log, open("pointer_fix_E337.json", "w"), indent=1, ensure_ascii=False)
for x in log: print(x["oi"], x["old"], "->", x["new"], x["overlap_old"], x["overlap_new"], "|", x["reg_new"])
