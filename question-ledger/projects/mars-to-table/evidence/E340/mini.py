"""E-340 small workspace: copy one script and only the files it opens; swaps replace those files."""
import os, shutil, subprocess, json, hashlib
R = "/home/claude/m2t_research"
def sha(p): return hashlib.sha256(open(p, "rb").read()).hexdigest()
def make(root, files, swaps):
    if os.path.exists(root): shutil.rmtree(root)
    for rel in files:
        os.makedirs(os.path.dirname(os.path.join(root, rel)), exist_ok=True)
        src = swaps.get(rel, os.path.join(R, rel)); shutil.copy(src, os.path.join(root, rel))
def run(root, workdir, script, out):
    assert sha(os.path.join(root, workdir, script)) == sha(os.path.join(R, workdir, script))
    r = subprocess.run(["python3", script, out], cwd=os.path.join(root, workdir), capture_output=True, text=True)
    return r.returncode, r.stderr[-1500:]
