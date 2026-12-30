"""Compare sheet text: installed vs null redraw, and null vs changed redraw. Usage: sheets_diff_E520.py"""
import json, glob, os, re, difflib
I = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/drawings/"; W = "/home/claude/e520w/"
def texts(p):
    d = json.load(open(p)); return [(t.get("text"), round(t.get("x", 0), 3), round(t.get("y", 0), 3)) if isinstance(t, dict) else (str(t), 0, 0) for t in d["texts"]]
S = sorted(os.path.basename(p)[:-5] for p in glob.glob(I + "D-*.json") if re.fullmatch(r"D-\d{3}", os.path.basename(p)[:-5])); null = {}; ch = {}
for s in S:
    a, b, c = texts(I + s + ".json"), texts(W + f"sheets_100/manifest_{s}.json"), texts(W + f"sheets_110/manifest_{s}.json")
    A, B = [x[0] for x in a], [x[0] for x in b]
    if A != B: null[s] = [x for x in difflib.unified_diff(A, B, lineterm="", n=0) if x[0] in "+-" and x[:3] not in ("+++", "---")][:10]
    C_ = [x[0] for x in c]; sm = difflib.SequenceMatcher(None, B, C_, autojunk=False); L = [(" ¦ ".join(map(str, B[i:j])), " ¦ ".join(map(str, C_[k:l]))) for t, i, j, k, l in sm.get_opcodes() if t != "equal"]
    if L: ch[s] = L
print("sheets", len(S), "null run differs on", null); print("sheets that move", len(ch), {s: len(v) for s, v in ch.items()}); json.dump(dict(null=null, changed=ch), open("sheets_diff_E520.json", "w"), indent=1)
