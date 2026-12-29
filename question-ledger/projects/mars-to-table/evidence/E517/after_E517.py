"""E-517 after the fix: with G4 at +10%, does every listed sheet sentence on the redrawn Rev GC sheets carry the new number? And does Rev GC, on today's tables, differ from Rev GB only where meant?"""
import json, os, sys, glob, collections
os.environ["M2T_ROOT"] = "/home/claude/feedingpotentialfutures"; os.environ["M2T_NODES"] = "/home/claude/e517w/tool/room_numbers.json"; sys.path.insert(0, "/home/claude/e517w/tool"); import check_room_numbers as c
W = "/home/claude/e517w/"; cfg = json.load(open(c.CFG)); a, b = c.env(c.tables(W + "u100")), c.env(c.tables(W + "u110")); T = lambda p: [t["text"] if isinstance(t, dict) else str(t) for t in json.load(open(p))["texts"]]
S = {}; stay = []; ok = 0
for n in cfg["sentences"]:
    for p in n["at"]:
        if not p.startswith("D-"): continue
        x, y = c.norm(c.fill(n["says"], a)), c.norm(c.fill(n["says"], b)); S.setdefault(p, c.norm(" ".join(T(W + f"sheets_gc110/manifest_{p}.json"))))
        if y in S[p]: ok += 1
        else: stay.append((p, y))
print("carry the new number", ok, "stayed", stay)
D = {}
for f in sorted(glob.glob("/home/claude/draw_build/out_GC/manifest_D-*.json")):
    s = os.path.basename(f)[9:-5]
    if s == "D-450": continue
    x, y = collections.Counter(T("/home/claude/draw_build/out_GB/" + os.path.basename(f))), collections.Counter(T(f)); r = [t for t in (x - y).elements() if t not in ("REV GB", "GB") and "AI checks" not in t]; q = [t for t in (y - x).elements() if t not in ("REV GC", "GC") and "AI checks" not in t]
    if r or q: D[s] = (len(r), len(q))
print("Rev GC against Rev GB:", D)
json.dump(dict(carry=ok, stayed=stay, gb_to_gc=D), open(W + "after_E517.json", "w"), indent=1)
