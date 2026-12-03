"""E-247 planting harness. Copies a manifest folder and plants wrong numbers in it.
Usage: python3 plant_e247.py SRC_DIR OUT_DIR SEED N_PERTURB N_CROSS candidates.json
candidates.json lists the tokens that PASS D10S in the unplanted build (from a first run); plants are drawn only from those,
so a catch cannot be explained by the token already failing.
  perturb plant: the value times 1.1, at the same decimals (times 1.2, then plus one last digit, if rounding gives it back).
  cross plant:   a value registered to a source the text does NOT cite, at the same decimals; the old D10 should still pass it.
Each plant goes in a different text. Writes OUT_DIR/plants.json."""
import json, sys, os, glob, random, shutil, re
SRC, OUT, SEED, NP, NC, CAND = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
REG = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "registry_e247.json")))["values"]
if os.path.exists(OUT): shutil.rmtree(OUT)
shutil.copytree(SRC, OUT)
rng = random.Random(SEED)
cand = json.load(open(CAND)); rng.shuffle(cand)
def fmt(x, dec): return f"{x:.{dec}f}" if dec else str(int(round(x)))
plants, used = [], set()
for c in cand:
    if len(plants) >= NP + NC: break
    key = (c["sheet"], c["ti"])
    if key in used: continue
    tok = c["tok"]
    if "," in tok: continue   # keep plants simple: no thousands separators
    dec = len(tok.split(".")[1]) if "." in tok else 0; x = float(tok)
    kind = "perturb" if sum(p["kind"] == "perturb" for p in plants) < NP else "cross"
    if kind == "perturb":
        new = None
        for f in (1.1, 1.2):
            y = fmt(x * f, dec)
            if float(y) != x: new = y; break
        if new is None: new = fmt(x + 10 ** -dec, dec)
    else:
        others = [r for r in REG if r["src"] not in c["src"] and fmt(r["v"], dec) != tok and float(fmt(r["v"], dec)) > 0]
        if not others: continue
        r = rng.choice(others); new = fmt(r["v"], dec)
        if float(new) == x: continue
    p = os.path.join(OUT, f"manifest_{c['sheet']}.json"); m = json.load(open(p))
    t = m["texts"][c["ti"]]
    # replace the token as a whole number (not inside a longer number)
    pat = r"(?<![\d.,])" + re.escape(tok) + r"(?![\d])"
    if not re.search(pat, t["text"]): continue
    t["text"] = re.sub(pat, new, t["text"], count=1)
    json.dump(m, open(p, "w"))
    used.add(key); plants.append({"kind": kind, "sheet": c["sheet"], "ti": c["ti"], "was": tok, "now": new, "src": c["src"], "text": t["text"]})
json.dump(plants, open(os.path.join(OUT, "plants.json"), "w"), indent=1)
print(json.dumps({"perturb": sum(p["kind"] == "perturb" for p in plants), "cross": sum(p["kind"] == "cross" for p in plants)}))
