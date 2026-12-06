"""E-306 post-hoc checks, written after eval_e306.py was read. Disclosed; not preregistered."""
import subprocess, glob, os, re, hashlib, sys
def text(p): return subprocess.run(["pdftotext", "-layout", p, "-"], capture_output=True, text=True).stdout
norm = lambda s, r: re.sub(r"\s+", " ", s.replace("REV " + r, "REV XX"))
PE = {os.path.basename(p)[:5]: p for p in glob.glob("../E071/revEF/D-*.pdf")}
PG = {os.path.basename(p)[:5]: p for p in glob.glob("../E071/revEG/D-*.pdf")}
ch = sorted(k for k in PG if norm(text(PE[k]), "EF") != norm(text(PG[k]), "EG"))
print(("PASS" if set(ch) <= {"D-001", "D-006", "D-510", "D-512"} else "FAIL"), "A1 R3 with the title-block revision code masked: changed =", ch)
pg = subprocess.run(["pdfinfo", "../E071/Mars_to_Table_Drawing_Package_Inc2_RevEG.pdf"], capture_output=True, text=True).stdout
n = int(re.search(r"Pages:\s+(\d+)", pg).group(1)); print(("PASS" if n == 53 else "FAIL"), "A2 R5 on the merged package (D-450 is not a package sheet):", n, "pages")
d512 = re.sub(r"\s+", " ", text(PG["D-512"])); print(("PASS" if "46 kPa" in d512 and "DR-96" in d512 else "FAIL"), "A3 R2 with the rule rounded up to 46 kPa after C2 failed")
