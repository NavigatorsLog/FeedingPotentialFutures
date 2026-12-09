"""E-341 scanner: list files under any evidence folder of a review tree that look like verdicts or keys.
Name rule: verdict, adjudicat or key in the file name. Content rule: a JSON file whose top level has a "verdicts" or "keys" object.
Usage: python3 scan_tree.py TREE  -> JSON list of relative paths."""
import os, re, sys, json
NAME = re.compile(r"verdict|adjudicat|key", re.I)
def scan(tree):
    hits = []
    for dp, dn, fn in os.walk(tree):
        if "/evidence" not in dp.replace(os.sep, "/"): continue
        for n in fn:
            f = os.path.join(dp, n); hit = bool(NAME.search(n))
            if not hit and n.endswith(".json"):
                try:
                    d = json.load(open(f, encoding="utf-8"))
                    hit = isinstance(d, dict) and any(isinstance(d.get(k), dict) for k in ("verdicts", "keys"))
                except Exception: pass
            if hit: hits.append(os.path.relpath(f, tree))
    return sorted(hits)
if __name__ == "__main__":
    print(json.dumps(scan(sys.argv[1]), indent=0))
