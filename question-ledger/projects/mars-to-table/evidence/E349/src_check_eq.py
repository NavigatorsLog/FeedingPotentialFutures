"""E-349 (from E-340): stricter number check for the changed power sheets (OI-271 weakness): each number in text changed from Rev EL must match a value
derived from the E-340 result files (registry_added_E349.json) or a number in the Rev EL text at the same anchor. Decoy: one planted wrong value must fail."""
import json, re, sys
E = "/home/claude/m2t_research/E349"; B = "/home/claude/m2t_research/E071"
VAL = [r["v"] for r in json.load(open(f"{E}/registry_added_E349.json"))]
NUM = re.compile(r"(?<![\w.-])\d[\d,]*(?:\.\d+)?")
def ok(tok, extra):
    x = float(tok.replace(",", "")); dec = len(tok.split(".")[1]) if "." in tok else 0
    pool = VAL + extra
    return any(abs(round(v, dec) - x) < 1e-9 or (dec == 0 and abs(v - x) <= 0.5) for v in pool)
SIZES = []
KEPT = set()   # the earlier peak, kept on purpose and labelled as earlier in the same sentence
fails = []; checked = 0
for s in ["D-205", "D-210", "D-003", "D-005", "D-001"]:
    _el = json.load(open(f"{B}/revEP/manifest_{s}.json"))["texts"]; a = {tuple(t["anchor"]): t["text"] for t in _el}; el_texts = {t["text"] for t in _el}
    for t in json.load(open(f"{B}/revEQ/manifest_{s}.json"))["texts"]:
        old = a.get(tuple(t["anchor"]))
        if old == t["text"] or t["text"] in el_texts or t.get("role") == "titleblock": continue   # unchanged or moved line
        extra = [float(n.replace(",", "")) for n in NUM.findall(old or "")] + SIZES
        for tok in NUM.findall(t["text"]):
            if re.fullmatch(r"\d{1,2}", tok): continue   # small integers (sheet refs, counts) are not load values
            checked += 1
            if (s, tok) not in KEPT and not ok(tok, extra): fails.append((s, tok, t["text"][:90]))
decoy = not ok("201.2", [])   # the old Moon total must not match E-349 values
print("checked", checked, "fails", len(fails)); [print(" ", f) for f in fails[:30]]; print("decoy 201.2 rejected:", decoy)
json.dump({"checked": checked, "fails": fails, "decoy_rejected": decoy}, open(f"{E}/src_check_eq.json", "w"), indent=1)
