"""E-306 frozen evaluation. Reads results_E306.json and the text dumps of Rev EF and Rev EG; prints PASS or FAIL per rule.
Usage: python3 eval_e306.py <revEF_dir> <revEG_dir> [--decoy]"""
import json, sys, subprocess, glob, os, re, hashlib
R = json.load(open("results_E306.json")); res = {}
def both(k): return R[k]["T_IF97"], R[k]["T_Antoine"]
a, b = both("sea_level"); c, d = both("cabin")
res["C0 calibration (100.0+-0.2 at sea level, 84.5+-0.3 at cabin, both methods)"] = all(abs(x - 100) <= 0.2 for x in (a, b)) and all(abs(x - 84.5) <= 0.3 for x in (c, d))
a, b = both("stock_70kPa_gauge")
res["C1 stock cooker at 70 kPa gauge in 105.5..107.0 degC, methods within 0.3"] = all(105.5 <= x <= 107.0 for x in (a, b)) and abs(a - b) <= 0.3
m = R["min_gauge_for_100C"]
res["C2 minimum gauge rating for 100 degC is 44.8+-0.5 kPa, both methods"] = all(abs(x - 44.8) <= 0.5 for x in m.values())
ef, eg = sys.argv[1], sys.argv[2]
def text(pdf): return subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
def pages(d): return {os.path.basename(p)[:5]: p for p in glob.glob(d + "/D-*.pdf")}
PE, PG = pages(ef), pages(eg)
TG = {k: text(v) for k, v in PG.items()}
if "--decoy" in sys.argv: TG["D-510"] = TG["D-510"] + "\ncook in PC-C1-1 held at 170 kPa absolute"
flat = lambda s: re.sub(r"\s+", " ", s)
d510, d512 = flat(TG.get("D-510", "")), flat(TG.get("D-512", ""))
res["R1 D-510 states stock cookers near 106 degC and the 100 degC for 10 min bean rule; no '170 kPa' on D-510 or D-512"] = ("106 degC" in d510 and "10 min" in d510 and "170 kPa" not in d510 and "170 kPa" not in d512)
res["R2 D-512 states the 45 kPa gauge minimum rating and DR-96"] = ("45 kPa" in d512 and "DR-96" in d512)
changed = sorted(k for k in PG if k in PE and hashlib.sha256(text(PE[k]).encode()).hexdigest() != hashlib.sha256(TG[k].encode()).hexdigest())
res["R3 control: only D-001, D-006, D-510, D-512 text changes (got %s)" % ",".join(changed)] = set(changed) <= {"D-001", "D-006", "D-510", "D-512"}
chk = json.load(open(sys.argv[3])) if len(sys.argv) > 3 and sys.argv[3].endswith(".json") else None
res["R4 checker clean"] = bool(chk) and chk.get("PASS") is True
res["R5 53 sheets"] = len(PG) == 53
for k, v in res.items(): print(("PASS " if v else "FAIL ") + k)
print("ALL PASS" if all(res.values()) else "NOT ALL PASS")
