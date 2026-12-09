"""E-338 fixes 4 and 5 (OI-431 F6, F7) on data/concept_images.json.
F7 rule (prereg): the checking experiment is the latest experiment cited in the image's check text [CL];
its revision is the latest D-001 revision whose entry cites an experiment not later than it. No experiment cited: 'not recorded'."""
import json, re, ast
P = "/home/claude/m2t_site2/data/concept_images.json"
src = open("/home/claude/m2t_research/E071/draw_ek.py").read()
REVS = [(m.group(1), m.group(2), m.group(3)) for m in re.finditer(r'\("([A-Z]{1,2})", "(\d{4}-\d\d-\d\d)", "([^"]*)"\)', src)]
def rev_at(n):
    best = None
    for rev, date, text in REVS:            # REVS is in revision order
        ids = [int(x) for x in re.findall(r"E-(\d{3})", text)]
        if ids and max(ids) <= n: best = rev
    return best
imgs = json.load(open(P)); log = []
for d in imgs:
    # Replacement rule after the hand check (the preregistered 'latest experiment cited' took later correction notes for the check):
    # read only the first sentence, the 'Checked against ...' clause; a revision named there wins; else an experiment cited there; else not recorded.
    first = re.split(r"(?<=[.)])\s", re.sub(r"<s>.*?</s>", "", d.get("check", "")), maxsplit=1)[0]
    named = re.findall(r"Rev ([A-Z]{1,2})\b", first); ids = [int(x) for x in re.findall(r"E-(\d{3})", first)]
    if named: d["checked"] = {"by": (f"E-{ids[0]:03d}" if ids else None), "rev": named[0]}
    elif ids: d["checked"] = {"by": f"E-{ids[0]:03d}", "rev": rev_at(ids[0])}
    else: d["checked"] = {"by": None, "rev": None}
    log.append((d["id"], d["checked"]["by"], d["checked"]["rev"]))
    if d["id"] == "EA-03":
        old = d["check"]; add = (" It also shows about 9 stiffening rings, spaced wider than D-407's T rings every 1.0 m on the "
                                 "13.7 m cylinder (about 14) (E-332).")
        if "stiffening rings" not in old: d["check"] = old + add
json.dump(imgs, open(P, "w"), indent=1, ensure_ascii=False)
json.dump({"revs_used": len(REVS), "map": log}, open("/home/claude/m2t_research/E338/images_f7_log.json", "w"), indent=1)
for x in log: print(x)
