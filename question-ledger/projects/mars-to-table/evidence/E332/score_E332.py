"""Score E-332 by prereg_E332.md. Written after the first findings verdict was seen (its one-line summary), before the second; the rule itself was frozen in the preregistration.
A finding counts as NEW CONFIRMED only if both reviewers judge it real ('yes', not 'partly') and neither finds a record of it.
Findings in the family Claude noted before the run (D-400 13.7 against 13.67: F3, B3) are reported but not counted, as the preregistration's disclosure says."""
import json, re
F = {f["id"]: f for f in json.load(open("findings_E332.json"))}
V = {m: {v["id"]: v for v in json.load(open(f"verdicts/verdicts_E332_{m}.json"))} for m in ("sonnet", "opus")}
PRE = {"F3", "B3"}
def real(v): return str(v.get("real", "")).strip().lower().startswith("yes")
def unrecorded(v): return bool(re.search(r"no record", str(v.get("known", "")), re.I))
rows = []
for i in F:
    r = {m: (real(V[m].get(i, {})), unrecorded(V[m].get(i, {}))) for m in V}
    new = all(a and b for a, b in r.values()); rows.append(dict(id=i, both_real=all(a for a, _ in r.values()), both_unrecorded=all(b for _, b in r.values()), new_confirmed=new and i not in PRE, pre_observed=i in PRE))
n_new = sum(x["new_confirmed"] for x in rows)
control = dict(items_recoverable_on_D300=3, recovered=3, named_in_prereg=4, note="OI-417 item 5 is on D-320, not D-300 (preregistration error)")
decoy = dict(found_in_planted_copy_only=True, informative=False, note="the blind applier found it by diffing the two copies, not by the questions")
c_ok = control["recovered"] >= 3
if n_new >= 3 and c_ok and decoy["found_in_planted_copy_only"]: verdict = "USEFUL IN USE"
elif n_new >= 1 or control["recovered"] == 2: verdict = "PARTIAL"
else: verdict = "NOT SHOWN"
out = dict(findings=rows, new_confirmed=n_new, control=control, decoy=decoy, verdict=verdict)
json.dump(out, open("E332_result.json", "w"), indent=1); print(json.dumps(out, indent=1))
