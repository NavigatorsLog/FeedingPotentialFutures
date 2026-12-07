"""E-313 challenge. Builds a scratch site with 20 planted stale statements and 20 tolerated or look-alike near-misses (seed 313),
runs the hunter on it, and counts catches and false alarms against the hunter's run on the unplanted scratch copy."""
import json, random, os, shutil, subprocess, sys, glob
ROOT, WORK = sys.argv[1], sys.argv[2]
HERE = os.path.dirname(os.path.abspath(__file__))
if os.path.exists(WORK): shutil.rmtree(WORK)
os.makedirs(os.path.join(WORK, "site", "drawings")); os.makedirs(os.path.join(WORK, "site", "assets", "data"))
os.makedirs(os.path.join(WORK, "question-ledger", "projects", "mars-to-table", "answers"))
pages = sorted(f for f in glob.glob(os.path.join(ROOT, "site", "*.html")))
for f in pages: shutil.copy(f, os.path.join(WORK, "site"))
json.dump({"X": {"rows": []}}, open(os.path.join(WORK, "site", "assets", "data", "catalog.json"), "w"))
rng = random.Random(313)
POS = ["The growing area is 339.9 m2 across four rooms.", "Lit area: 339.9&nbsp;m&sup2; in total.", "a total of 339.9 m² of racks", "Crop lights draw 118.2 kW on average.", "lighting 118.2kW", "LED load of 118.2 kW, steady",
       "design load 267.8 kW for growth", "The growth system is sized at 267.8 kW.", "the headline claim has a yield margin of only 1.4%", "a 1.4 % margin on yield", "margin is about 1.4% once EVA days count",
       "Area per room: 339.9 m2 / 4.", "118.2 kW of light", "267.8 kW continuous", "with 339.9 m2 lit", "yield margin (1.4%)", "Lights: 118.2 kW.", "Load: 267.8 kW design.", "339.9 m2 growing area", "margin of 1.4% on the half-calorie claim"]
NEG = ["The growing area is about 355 m2.", "Crop lights draw 127.1 kW on average.", "design load 283.4 kW", "the yield margin is about 4.8%", "<s>339.9 m2</s> 355 m2", "<s>118.2 kW</s> 127.1 kW",
       "~~267.8 kW~~ 283.4 kW", "stored mass 339.9 kg of grain", "a 339.9 mm pipe run", "118.2 kWh per sol of heat", "267.8 kWh in the battery", "1.4% of the water is lost", "salt is 1.4 % of the dish",
       "<s>a yield margin of only 1.4%</s> about 4.8%", "355.3 m2 (P10)", "127.10 kW", "the margin rose from 2.5 points", "1.4 m wide door", "339.95 kg bin", "SUPERSEDED_FILE"]
assert len(POS) == 20 and len(NEG) == 20
plants = [("pos", i, s) for i, s in enumerate(POS)] + [("neg", i, s) for i, s in enumerate(NEG)]
rng.shuffle(plants); key = []
for n, (kind, i, s) in enumerate(plants):
    tag = f"CHAL{n:02d}"
    if s == "SUPERSEDED_FILE":
        os.makedirs(os.path.join(WORK, "site", "superseded"), exist_ok=True)
        open(os.path.join(WORK, "site", "superseded", "old.html"), "w").write(f"<p>{tag} The lit area was 339.9 m2.</p>"); key.append({"tag": tag, "kind": kind, "text": s, "page": "site/superseded/old.html"}); continue
    f = rng.choice(pages); dst = os.path.join(WORK, "site", os.path.basename(f)); t = open(dst, errors="ignore").read()
    j = t.find("</p>", rng.randrange(len(t) // 3, max(len(t) // 3 + 1, len(t) - 10)))
    j = j if j > 0 else t.rfind("</body>")
    t = t[:j] + f" {tag} . {s} . " + t[j:]; open(dst, "w").write(t)
    key.append({"tag": tag, "kind": kind, "text": s, "page": "site/" + os.path.basename(f)})
json.dump(key, open(os.path.join(HERE, "challenge_key_E313.json"), "w"), indent=1)
subprocess.run([sys.executable, os.path.join(HERE, "hunt_E313.py"), WORK, os.path.join(HERE, "challenge_hits_E313.json")], check=True, capture_output=True)
H = json.load(open(os.path.join(HERE, "challenge_hits_E313.json")))["hits"]
def flagged(tag): return any(tag in h["window"] and h["class"] in ("live", "disclosed") for h in H)
pos = [k for k in key if k["kind"] == "pos"]; neg = [k for k in key if k["kind"] == "neg"]
caught = [k["tag"] for k in pos if flagged(k["tag"])]; fa = [k for k in neg if flagged(k["tag"])]
res = {"planted_stale": len(pos), "caught": len(caught), "missed": [k["text"] for k in pos if k["tag"] not in caught], "near_misses": len(neg), "false_alarms": len(fa), "false_alarm_texts": [k["text"] for k in fa]}
json.dump(res, open(os.path.join(HERE, "challenge_result_E313.json"), "w"), indent=1); print(json.dumps(res))
