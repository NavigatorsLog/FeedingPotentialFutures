"""E-337 R1: HOLD 164 final text = E-336 text with exactly the two fixes the E-336 review verified (P2, P5).
Drawn by decision DR-105, not re-reviewed (disclosed)."""
import json, re, hashlib, sys
sys.path.insert(0, "../E336")
H = json.load(open("../E336/holds_E336.json"))["164"]
F = json.loads(json.dumps(H))
F["P2"] = ("D-202's food-system rows (272.7 kW connected, C-288; 267.8 kW steady design, E-048) and its chiller and site "
           "rows and D-409 (duty 275.5 kW, three 137.8 kW chillers, E-138) are on loads from before DR-87. On the printed "
           "values two chillers carry 275.6 kW, 0.1 kW above the duty, so any rise above 0.1 kW leaves no spare chiller.")
F["P5"] = "OI-433 (new). DR-87's follow-on list (OI-262) does not yet name the Earth twin re-size."
F["status"] = ("Drawn by decision DR-105 (Christopher, 2026-12-08) after four blind rounds (E-333 to E-336) in which every "
               "derived number was recomputed correct and the text failed on attribution; P2 and P5 fixed as the E-336 review "
               "found, and this final text is not re-reviewed.")
changed = [k for k in H if H[k] != F[k]] + [k for k in F if k not in H]
assert sorted(changed) == ["P2", "P5", "status"], changed

SITE = "/home/claude/m2t_site2/site/assets/data/"
MAN = "/home/claude/m2t_research/E071/revEI/manifest_{}.json"
def has(s, p): return any(re.search(p, t["text"]) for t in json.load(open(MAN.format(s)))["texts"])
def src_of(s, val):
    for t in json.load(open(MAN.format(s)))["texts"]:
        if t["text"] == val: return t.get("src", [])
cat = json.load(open(SITE + "catalog.json")); oi262 = next(r for r in cat["OpenItems"]["rows"] if r[0] == "OI-262")
checks = [
 ("D-202 272.7 cites C-288", "C-288" in (src_of("D-202", "272.7") or [])),
 ("D-202 267.8 cites E-048", "E-048" in (src_of("D-202", "267.8") or [])),
 ("D-202 chiller 100.6 and site 388.6 cite E-138", "E-138" in (src_of("D-202", "100.6") or []) and "E-138" in (src_of("D-202", "388.6") or [])),
 ("D-409 275.5 and 137.8", has("D-409", r"275\.5") and has("D-409", r"137\.8")),
 ("OI-262 does not name the Earth twin", not re.search(r"Earth twin|D-409|chiller", oi262[1] + oi262[3], re.I)),
]
bad = [c for c, ok in checks if not ok]
print("self-check:", "PASS" if not bad else f"FAIL {bad}")
assert not bad
json.dump({"164": F}, open("hold_164_final.json", "w"), indent=1, ensure_ascii=False)
print(hashlib.sha256(open("hold_164_final.json", "rb").read()).hexdigest()[:12])
