"""Leak guard (E-358, OI-319): fail if any decoy, planted or synthetic item is in a public site folder.
Checks file names, in-content decoy marks (planted answers' release "DECOY", the D-450 stamp text) and known decoy file hashes.
Usage: python3 check_no_decoys.py SITE_DIR  -> prints JSON, exits 1 on any hit."""
import sys, os, re, json, hashlib
STAMP = "DECOY: SYNTHETIC"
NAME = re.compile(r"decoy|D-450|synthetic_test|planted", re.I)
KNOWN = {  # sha256 prefixes of decoy files, before and after stamping (E-358)
 "270c4b0c9040154f","5cace78679cffe63","333de7fe87078995","42c6403b07df8dea","3b4ceecdc3b31740","25faef881bb9cf9c"}
def scan(root):
    hits=[]
    for dp,_,fs in os.walk(root):
        for f in fs:
            p=os.path.join(dp,f); rel=os.path.relpath(p,root)
            if NAME.search(f): hits.append((rel,"name")); continue
            b=open(p,"rb").read()
            if hashlib.sha256(b).hexdigest()[:16] in KNOWN: hits.append((rel,"known decoy hash")); continue
            if f.endswith(".pdf"):
                try:
                    from pypdf import PdfReader
                    import io
                    t="".join(pg.extract_text() or "" for pg in PdfReader(io.BytesIO(b)).pages)
                    if STAMP in t: hits.append((rel,"stamp in pdf"))
                except Exception: pass
            elif f.endswith((".json",".html",".csv",".txt",".md",".js")):
                t=b.decode("utf-8","ignore")
                if STAMP in t: hits.append((rel,"stamp text"))
                if f.endswith(".json") and re.search(r'"release"\s*:\s*"DECOY"',t): hits.append((rel,"planted answer"))
    return hits
if __name__=="__main__":
    h=scan(sys.argv[1]); print(json.dumps({"verdict":"FAIL" if h else "PASS","hits":h}))
    sys.exit(1 if h else 0)
