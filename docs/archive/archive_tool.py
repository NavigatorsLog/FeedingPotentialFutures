"""E-309 instrument. Modes:
  hashaudit <repo>          re-hash every file listed in each evidence folder's FROZEN_HASHES*.txt
  rerun <repo> <lo> <hi>    clean-copy rerun of no-argument scripts in folders E<lo>..E<hi> that keep a results_*.json
  manifest <repo> <out>     SHA-256 of every git-tracked file except <out>
  verify <repo> <manifest>  re-hash and compare against a manifest
Writes JSON to stdout."""
import sys, os, re, json, glob, hashlib, shutil, subprocess, tempfile
def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def folders(repo):
    out = []
    for base in ("evidence", "question-ledger/projects/mars-to-table/evidence"):
        out += [d for d in sorted(glob.glob(os.path.join(repo, base, "E[0-9]*"))) if os.path.isdir(d)]
    return out
mode, repo = sys.argv[1], sys.argv[2]
if mode == "hashaudit":
    res = {}
    for d in folders(repo):
        for hf in glob.glob(os.path.join(d, "FROZEN_HASHES*.txt")):
            for line in open(hf, errors="ignore"):
                m = re.match(r"([0-9a-f]{64})\s+\*?(.+)$", line.strip())
                if not m: continue
                want, name = m.group(1), m.group(2).strip()
                cand = [os.path.join(d, name), os.path.join(d, os.path.basename(name))]
                p = next((c for c in cand if os.path.isfile(c)), None)
                key = os.path.relpath(d, repo) + "::" + name
                res[key] = "absent" if p is None else ("match" if sha(p) == want else "MISMATCH")
    n = {s: sum(1 for v in res.values() if v == s) for s in ("match", "MISMATCH", "absent")}
    print(json.dumps({"counts": n, "mismatches": sorted(k for k, v in res.items() if v == "MISMATCH"), "absent_sample": sorted(k for k, v in res.items() if v == "absent")[:40]}, indent=1))
elif mode == "rerun":
    lo, hi = int(sys.argv[3]), int(sys.argv[4]); out = []
    for d in folders(repo):
        num = int(re.sub(r"\D", "", os.path.basename(d))[:3] or 0)
        if not (lo <= num <= hi): continue
        results = sorted(glob.glob(os.path.join(d, "results_*.json")))
        if not results: continue
        for s in sorted(glob.glob(os.path.join(d, "*.py"))):
            b = os.path.basename(s)
            if b.startswith(("eval_", "posthoc_", "check_", "build_", "draw_", "mk")): continue
            tmp = tempfile.mkdtemp(prefix="e309_")
            for f in os.listdir(d):
                src = os.path.join(d, f)
                if os.path.isfile(src) and not f.startswith("results_"): shutil.copy(src, tmp)
            try:
                r = subprocess.run(["python3", "-I", b], cwd=tmp, capture_output=True, text=True, timeout=300); code = r.returncode; err = r.stderr[-300:]
            except subprocess.TimeoutExpired:
                code, err = "timeout", ""
            regen = {}
            for rp in results:
                q = os.path.join(tmp, os.path.basename(rp))
                if not os.path.exists(q): regen[os.path.basename(rp)] = "not written"
                elif sha(q) == sha(rp): regen[os.path.basename(rp)] = "identical"
                else:
                    try: regen[os.path.basename(rp)] = "json-equal" if json.load(open(q)) == json.load(open(rp)) else "DIFFERENT"
                    except Exception: regen[os.path.basename(rp)] = "DIFFERENT"
            written = [v for v in regen.values() if v != "not written"]
            out.append({"folder": os.path.relpath(d, repo), "script": b, "exit": code, "regen": regen,
                        "reproduced": code == 0 and bool(written) and all(v in ("identical", "json-equal") for v in written), "stderr_tail": err if code != 0 else ""})
            shutil.rmtree(tmp, ignore_errors=True)
    print(json.dumps(out, indent=1))
elif mode == "manifest":
    outp = sys.argv[3]
    files = subprocess.run(["git", "-C", repo, "ls-files"], capture_output=True, text=True).stdout.split("\n")
    lines = [f"{sha(os.path.join(repo, f))}  {f}" for f in sorted(files) if f and f != outp and os.path.isfile(os.path.join(repo, f))]
    open(os.path.join(repo, outp), "w").write("\n".join(lines) + "\n"); print(json.dumps({"files": len(lines)}))
elif mode == "verify":
    man = sys.argv[3]; bad = []; n = 0
    for line in open(man):
        if not line.strip(): continue
        want, f = line.rstrip("\n").split("  ", 1); n += 1
        p = os.path.join(repo, f)
        if not os.path.isfile(p) or sha(p) != want: bad.append(f)
    print(json.dumps({"checked": n, "bad": bad[:20], "n_bad": len(bad)}))
