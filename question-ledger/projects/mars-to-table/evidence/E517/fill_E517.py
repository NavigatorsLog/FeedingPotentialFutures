"""Values that are in the sheets' tables but that the chain does not work out are copied from the current tables, and listed. Usage: fill_E517.py DIR"""
import json, os, sys
T = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E485/tables/"; D = sys.argv[1] + "/"; L = {}
def fill(a, b, p):
    if isinstance(a, dict) and isinstance(b, dict):
        for k in b:
            if k not in a: a[k] = b[k]; L.setdefault(p, []).append(k)
            else: fill(a[k], b[k], f"{p}.{k}")
for f in sorted(os.listdir(T)):
    a, b = json.load(open(D + f)), json.load(open(T + f)); fill(a, b, f[:-5]); json.dump(a, open(D + f, "w"), indent=1)
json.dump(L, open(sys.argv[1] + "_carried.json", "w"), indent=1); print({k: v if len(v) < 6 else len(v) for k, v in L.items()})
