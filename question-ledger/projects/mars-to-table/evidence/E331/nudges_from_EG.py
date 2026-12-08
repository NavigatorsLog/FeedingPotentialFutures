"""E-331: rebuild the label nudges from the stored Rev EG sheet records, as E-245 did from Rev DZ. lib_draw keys a nudge by sheet|text|x|y of the call, and records anchor = the call point (before the nudge)."""
import json, glob, os, sys
src = sys.argv[1]; N = {}
for f in sorted(glob.glob(os.path.join(src, "manifest_*.json"))):
    m = json.load(open(f))
    if m.get("decoy"): continue
    for t in m.get("texts", []):
        nd = t.get("nudge")
        if nd: N[f"{m['sheet']}|{t['text']}|{t["anchor"][0]:.3f}|{t["anchor"][1]:.3f}"] = nd
json.dump(N, open("nudges_from_EG.json", "w"), indent=0); print(len(N))
