"""E-340 sandbox harness: run an original script byte for byte in a copy of the research tree where only named input files are swapped.
Every other folder is a symlink to the real one, so nothing real is written."""
import os, shutil, subprocess, json, hashlib
R = "/home/claude/m2t_research"
def make(root, workdir, swaps):
    """root: sandbox path; workdir: folder the script runs in (copied); swaps: {relpath: replacement_json_obj_or_path}."""
    if os.path.exists(root): shutil.rmtree(root)
    os.makedirs(root)
    real_dirs = {p.split("/")[0] for p in list(swaps) + [workdir]}
    for d in os.listdir(R):
        src = os.path.join(R, d)
        if d in real_dirs: shutil.copytree(src, os.path.join(root, d), symlinks=True, ignore=shutil.ignore_patterns("revE*", "dataE*", "__pycache__", "*.pdf"))
        else: os.symlink(src, os.path.join(root, d))
    for rel, val in swaps.items():
        p = os.path.join(root, rel)
        if isinstance(val, str) and os.path.exists(val): shutil.copy(val, p)
        else: json.dump(val, open(p, "w"), indent=1)
    return os.path.join(root, workdir)
def run(cwd, args):
    r = subprocess.run(["python3"] + args, cwd=cwd, capture_output=True, text=True)
    return r.returncode, r.stdout[-2000:], r.stderr[-2000:]
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
