"""Import a reviewer's verdicts for one packet: verdicts.json = {"reviewer": NAME, "verdicts": {item: {"verdict": "agree"|"disagree", "reason": "..."}}}
A packet is accepted only if every decoy got 'disagree'. Accepted 'agree' verdicts are written into the answers
with the answer's hash, so any later edit voids the review. Disagreements are listed for re-answering.
Usage: python3 tools/import_reviews.py projects/mars-to-table PACKET verdicts.json"""
import json, sys, os, importlib.util, datetime
P, PK, V = sys.argv[1], sys.argv[2], sys.argv[3]
sys.argv = [sys.argv[0], P]
spec = importlib.util.spec_from_file_location("cl", os.path.join(os.path.dirname(__file__), "check_ledger.py"))
cl = importlib.util.module_from_spec(spec); spec.loader.exec_module(cl)
pkt = json.load(open(f"{P}/reviews/packets/{PK}.json")); KD = os.environ.get("LEDGER_KEYS", f"{P}/reviews"); key = json.load(open(f"{KD}/packet_keys_{pkt['release']}.json"))[PK]
v = json.load(open(V)); who = v["reviewer"]
dec = [i for i, k in key.items() if k == "decoy"]
missed = [i for i in dec if v["verdicts"].get(i, {}).get("verdict") != "disagree"]
log = {"packet": PK, "reviewer": who, "date": datetime.date.today().isoformat(), "decoys": len(dec), "decoys_caught": len(dec) - len(missed), "accepted": not missed, "disagree": [], "agree": 0}
for it in pkt["items"]:
    if key[it["item"]] != "real": continue
    vd = v["verdicts"].get(it["item"], {})
    if vd.get("verdict") == "disagree": log["disagree"].append({"qid": it["qid"], "reason": vd.get("reason", "")})
    if not missed and vd.get("verdict") == "agree":
        f = f"{P}/answers/{it['qid']}.json"; d = json.load(open(f))
        same = lambda a: all((a.get(k) or None) == (it.get(k) or None) for k in ("answer", "basis", "evidence", "maturity", "fix"))
        for a in d["history"]:
            if a["release"] == pkt["release"] or (a.get("carried_from") and a["release"] > pkt["release"] and same(a)):   # also the carried copy in a later release (same content)
                if not same(a):   # the answer was changed after the packet was cut: the reviewer never saw this version
                    log.setdefault("skipped_changed", []).append(it["qid"]); continue
                a["review"] = {"reviewer": who, "verdict": "agree", "reason": vd.get("reason", ""), "date": log["date"], "packet": PK,
                               "answer_hash": cl.answer_hash(dict(a, release=a.get("carried_from") or a.get("release")))}
        json.dump(d, open(f, "w"), indent=1, ensure_ascii=False); log["agree"] += 1
os.makedirs(f"{P}/reviews/log", exist_ok=True)
json.dump(log, open(f"{P}/reviews/log/{PK}.json", "w"), indent=1, ensure_ascii=False)
print(json.dumps({k: (v if k not in ("disagree", "skipped_changed") else len(v)) for k, v in log.items()}))
