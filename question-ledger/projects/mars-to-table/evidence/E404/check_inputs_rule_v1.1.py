"""DR-136 rule check: every experiment from E-404 on keeps its input numbers in a sources or inputs JSON file, and every object
holding a number there carries source text (src, source or basis, or a sibling src_* key). Usage: python3 check_inputs_rule.py [first=404]
AI safety gate not yet passed; human review required (DR-25)."""
import json, os, re, sys, glob
ROOT = "/home/claude/m2t_research"; first = int(sys.argv[1]) if len(sys.argv) > 1 else 404
bad = {}
for d in sorted(x for x in os.listdir(ROOT) if re.fullmatch(r"E\d{3}", x) and int(x[1:]) >= first):
    fs = [f for f in glob.glob(os.path.join(ROOT, d, "*.json")) if os.path.basename(f).lower().startswith(("sources", "inputs", "params"))]
    if not fs: bad[d] = ["no sources or inputs file"]; continue
    for f in fs:
        def walk(x, path, inherited=False):   # v1.1 (E-405): a table nested under a sourced object inherits that source
            if isinstance(x, dict):
                nums = [k for k, v in x.items() if isinstance(v, (int, float)) and not isinstance(v, bool)]
                has = any(isinstance(x.get(k), str) for k in ("src", "source", "basis")) or any(k.startswith("src") and isinstance(v, str) for k, v in x.items())
                if nums and not (has or inherited): bad.setdefault(d, []).append(f"{os.path.basename(f)}{path}: {nums[:3]} without source text")
                for k, v in x.items(): walk(v, path + "/" + k, inherited or has)
            elif isinstance(x, list):
                for i, v in enumerate(x): walk(v, path + f"[{i}]", inherited)
        walk(json.load(open(f)), "")
print(json.dumps({"rule": "DR-136", "first": first, "verdict": "PASS" if not bad else "FAIL", "failing": bad}, indent=1))
