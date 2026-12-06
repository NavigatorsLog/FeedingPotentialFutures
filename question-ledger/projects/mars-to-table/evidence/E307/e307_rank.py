"""E-307 instrument part 2: frozen score, baseline, decoy, sensitivity, and the minimum viable test set.
score = 4*closes_OH + 2*part_OH + 3*has_headline_claim + log2(1 + ledger No citations) + 0.5*holds_closed(capped 4)
        - 1 if blocked. Scale is NOT in the score; it decides the stage."""
import json, math, itertools
F = json.load(open("features_E307.json"))
F["TP-99"] = {"title": "DECOY: repaint the galley door (no claim, no hold)", "oh_closes": [], "oh_part": [], "holds": [], "headline": [], "blocked": False, "scale": "room", "ledger": {"No": 0, "Yes": 0, "N/A": 0}}
def score(f, w=(4, 2, 3, 1, 0.5, 1)):
    return (w[0] * len(f["oh_closes"]) + w[1] * len(f["oh_part"]) + w[2] * (1 if f["headline"] else 0)
            + w[3] * math.log2(1 + f["ledger"]["No"]) + w[4] * min(len(f["holds"]), 4) - w[5] * (1 if f["blocked"] else 0))
rank = sorted(F, key=lambda k: (-score(F[k]), k))
base = sorted(F, key=lambda k: (-F[k]["ledger"]["No"], k))
out = {"rank": [(k, round(score(F[k]), 2), F[k]["scale"]) for k in rank], "baseline_ledger_only": base[:10]}
out["decoy_last"] = rank[-1] == "TP-99" or score(F["TP-99"]) <= min(score(F[k]) for k in F if k != "TP-99")
# sensitivity: every weight halved or doubled, one at a time; top-8 overlap with the frozen top-8
top = set(rank[:8]); ov = []
for i in range(6):
    for m in (0.5, 2.0):
        w = [4, 2, 3, 1, 0.5, 1]; w[i] *= m
        r = sorted(F, key=lambda k: (-score(F[k], w), k)); ov.append(len(top & set(r[:8])))
out["sensitivity_min_top8_overlap"] = min(ov)
out["baseline_top8_overlap"] = len(top & set(base[:8]))
# minimum viable test set: greedy cover (not guaranteed minimal) of every OH any procedure names plus every headline claim; ties by score
need = set(); [need.update(F[k]["oh_closes"] + F[k]["oh_part"] + F[k]["headline"]) for k in F]
cands = [k for k in F if set(F[k]["oh_closes"] + F[k]["oh_part"] + F[k]["headline"]) and not F[k]["blocked"]]
cov = lambda k: set(F[k]["oh_closes"] + F[k]["oh_part"] + F[k]["headline"])
left = set(need) & set().union(*[cov(k) for k in cands]); pick = []
while left:  # greedy set cover: most uncovered items first, ties by higher score, then id
    k = max(cands, key=lambda k: (len(cov(k) & left), score(F[k]), [-ord(c) for c in k]))
    pick.append(k); left -= cov(k)
best = (pick, 0)
out["need"] = sorted(need); out["mvts"] = [(k, F[k]["scale"]) for k in best[0]] if best else None
out["mvts_uncoverable"] = sorted(need - set().union(*[set(F[k]["oh_closes"] + F[k]["oh_part"] + F[k]["headline"]) for k in cands]))
json.dump(out, open("results_E307.json", "w"), indent=1)
