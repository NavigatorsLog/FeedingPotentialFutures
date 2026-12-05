"""E-298 decision rule (prereg_E298.md). Usage: eval_e298.py EA.pdf EB.pdf"""
import subprocess, re, sys, json
def pages(p):
    n = int(re.search(r"Pages:\s+(\d+)", subprocess.run(["pdfinfo", p], capture_output=True, text=True).stdout).group(1))
    out = {}
    for i in range(1, n + 1):
        t = subprocess.run(["pdftotext", "-f", str(i), "-l", str(i), p, "-"], capture_output=True, text=True).stdout
        k = re.search(r"\b(D-\d{3})\b", t).group(1) if i > 5 else f"D-00{i}"
        out[f"{i:02d} {k}"] = " ".join(t.split())
    return out
A, B = pages(sys.argv[1]), pages(sys.argv[2])
EXP = [("R06-01", "D-415", "7.6 (20 kg tray"), ("R06-02", "D-206", "E-151 layout comparison"), ("R06-03", "D-512", "DC draw at the managed peak"),
       ("R06-05", "D-301", "leaves in food and steam"), ("R06-09", "D-800", "whole 17.52 m vessel"), ("R06-11", "D-302", "1.1 to 2.2 t over 500 d"),
       ("R06-12", "D-310", "short about 4.7 kg/d over the whole day"), ("R06-13", "D-100", "300 kg usable"), ("R06-16", "D-301", "usable 560 L"),
       ("R06-17", "D-800", "2,639 A"), ("R06-18", "D-501", "re-rate with margin"), ("R06-22", "D-409", "harvest 7.7"), ("R06-23", "D-331", "glycol type and concentration")]
def find(sheet):
    return [v for k, v in B.items() if k.endswith(sheet)]
c1 = {r: any(ph.lower() in t.lower() for t in find(sh)) for r, sh, ph in EXP}  # amended after the build: case-insensitive, because the drawing convention writes "dc" (DS-001)
c2 = {"no 17.4 m vessel": not any("whole 17.4 m vessel" in t for t in B.values()), "no 290 kg usable": not any("store about 290 kg usable" in t for t in B.values()),
      "tray row not 9.5": not re.search(r"Heaviest loaded tray at Mars gravity \(kgf\)[^A-Za-z]{0,40}9\.5", " ".join(find("D-415")))}
targets = {sh for _, sh, _ in EXP} | {"D-004", "D-003", "D-005"}
def norm(t):
    t = re.sub(r"REV E[AB]\b", "REV X", t); t = re.sub(r"Rev E[AB]\b", "Rev X", t); t = re.sub(r"2026-12-0[35]", "DATE", t); return t
c3 = {}
for (ka, ta), (kb, tb) in zip(A.items(), B.items()):
    sh = ka.split()[1]
    if sh in targets: continue
    c3[ka] = norm(ta) == norm(tb)
res = dict(pages=(len(A), len(B)), C1_corrections=c1, C2_old_gone=c2, C3_other_sheets_unchanged={k: v for k, v in c3.items() if not v} or "all equal", n_other=len(c3))
res["pass_1_2_3"] = all(c1.values()) and all(c2.values()) and all(c3.values()) and len(B) == 52
print(json.dumps(res, indent=1))
