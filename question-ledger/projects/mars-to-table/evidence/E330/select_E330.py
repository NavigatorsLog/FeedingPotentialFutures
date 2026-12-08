"""E-330 held-out set: drawing-related findings from external review registers R-01 to R-10, none of which the bank cites.
Frozen before any row was read by Claude. Rule: every markdown table row whose first cell is a finding id and whose text mentions a sheet,
a drawing, a diagram, a tag, a line, a HOLD, a site plan, a walkthrough or a concept image; then at most 8 per register, drawn with seed 330.
Six planted non-drawing defects (decoys) are mixed in; reviewers must not credit any checklist with them."""
import re, glob, json, random, os
PAT = re.compile(r"D-\d{3}|drawing|sheet|P&ID|one-line|site plan|walkthrough|\btag|line id|HOLD|diagram|concept (art|image)|section|elevation", re.I)
rng = random.Random(330); rows = []
for f in sorted(glob.glob("held/R-*_external_review_register.md")):
    reg = os.path.basename(f)[:4]; cand = []
    for l in open(f, encoding="utf-8"):
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) < 3 or not re.match(r"^R?-?\d{0,2}-?[A-Z]*\d+[a-z]?$", cells[0].replace(" ", "")) : continue
        if cells[0].lower() in ("id", "#") or set(cells[0]) <= set("-:"): continue
        if PAT.search(l): cand.append(dict(register=reg, finding=cells[0], text=" | ".join(cells[1:])[:1200]))
    rows += rng.sample(cand, min(8, len(cand)))
DECOYS = [
 "The 14-day menu lists 2,100 kcal per person per day in one table and 1,950 kcal in another.",
 "The ledger CSV export repeats 40 rows after a release.",
 "Test procedure TP-12 has no numeric pass rule.",
 "The cost estimate leaves out launch insurance.",
 "The README links a report page that returns 404.",
 "Two crop yield sources disagree on lettuce yield and the model uses the higher one without saying why.",
]
items = [dict(kind="held", **r) for r in rows] + [dict(kind="decoy", register="planted", finding=f"X{i}", text=t) for i, t in enumerate(DECOYS, 1)]
rng.shuffle(items)
for i, it in enumerate(items, 1): it["item"] = i
json.dump([{k: v for k, v in it.items() if k != "kind"} for it in items], open("E330_items.json", "w"), ensure_ascii=False, indent=1)
json.dump({it["item"]: it["kind"] for it in items}, open("E330_key.json", "w"), indent=1)
print(len(items), sum(1 for i in items if i["kind"] == "held"))
