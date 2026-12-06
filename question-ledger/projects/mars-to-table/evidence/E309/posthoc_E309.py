"""E-309 post-hoc check A1 (written after rerun.json was read; disclosed): rerun E290 to E292's run_*.py with the
whole folder copied, subfolders included. Same success rule as Z5."""
import os, sys, json, glob, shutil, subprocess, tempfile, hashlib
sha = lambda p: hashlib.sha256(open(p, "rb").read()).hexdigest()
repo = sys.argv[1]; out = []
for n in (290, 291, 292):
    d = os.path.join(repo, "evidence", f"E{n}"); s = f"run_e{n}.py"; rp = os.path.join(d, f"results_E{n}.json")
    tmp = tempfile.mkdtemp(prefix="e309a_"); w = os.path.join(tmp, "w")
    shutil.copytree(d, w, ignore=shutil.ignore_patterns("results_*"))
    try: r = subprocess.run(["python3", "-I", s], cwd=w, capture_output=True, text=True, timeout=600); code, err = r.returncode, r.stderr[-200:]
    except subprocess.TimeoutExpired: code, err = "timeout", ""
    q = os.path.join(w, os.path.basename(rp))
    st = "not written" if not os.path.exists(q) else ("identical" if sha(q) == sha(rp) else ("json-equal" if json.load(open(q)) == json.load(open(rp)) else "DIFFERENT"))
    out.append({"folder": f"E{n}", "exit": code, "result": st, "err": err if code else ""}); shutil.rmtree(tmp, ignore_errors=True)
print(json.dumps(out, indent=1))
