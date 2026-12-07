"""E-322 B2 and B3: every exception names parts present in the module and cites OI-417; every cross reference points to a part in its target module."""
import json, sys
W = "/home/claude/m2t_site2/site/walkthrough/data"
d = json.load(open(sys.argv[1])); bad = []
ids = {n["id"] for n in d["nodes"]}
for e in d.get("exceptions", []):
    if e.get("oi") != "OI-417" or "OI-417" not in e.get("item", ""): bad.append(f"exception without OI-417: {e.get('item')}")
    for p in e.get("parts", []):
        if p not in ids: bad.append(f"exception part not in module: {p}")
for src, (m, tgt) in d.get("xref", {}).items():
    if src not in ids: bad.append(f"xref source not in module: {src}")
    if tgt not in {n["id"] for n in json.load(open(f"{W}/module{m}.json"))["nodes"]}: bad.append(f"xref target not in module {m}: {tgt}")
print(json.dumps(dict(ok=not bad, problems=bad))); sys.exit(0 if not bad else 1)
