"""E-295 (OI-274 part, ledger Q-1225): every included document is listed in release.json (D1) and reachable by links
from index.html (D2). Rule: m2t_research/E295/prereg_E295.md. Claude [CL], 2026-12-05."""
import os, re, hashlib, html, json, urllib.parse
MACHINE = {"robots.txt", "sitemap.xml", "_headers", "_redirects", "release.json"}
ASSET_EXT = {".css", ".js", ".woff2", ".woff", ".webp", ".png", ".jpg", ".jpeg", ".svg", ".gif", ".ico"}
def included(site):
    out = []
    for r, _, fs in os.walk(site):
        for f in fs:
            rel = os.path.relpath(os.path.join(r, f), site).replace(os.sep, "/")
            if rel in MACHINE: continue
            ext = os.path.splitext(f)[1].lower()
            if ext in ASSET_EXT: continue
            if rel.startswith("assets/") and not rel.startswith("assets/data/"): continue
            out.append(rel)
    return sorted(out)
def _sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as fh:
        for b in iter(lambda: fh.read(1 << 20), b""): h.update(b)
    return h.hexdigest()
def documents(site):
    return [{"path": p, "bytes": os.path.getsize(os.path.join(site, p)), "sha256": _sha(os.path.join(site, p))} for p in included(site)]
def crawl(site, start="index.html"):
    seen, todo = set(), [start]
    while todo:
        p = todo.pop()
        if p in seen or not os.path.isfile(os.path.join(site, p)): continue
        seen.add(p)
        if not p.endswith(".html"): continue
        raw = open(os.path.join(site, p), encoding="utf-8", errors="replace").read()
        base = os.path.dirname(p)
        for h in re.findall(r'''(?:href|src)\s*=\s*["']([^"'#?]+)''', raw):
            h = html.unescape(h)
            if re.match(r"^[a-z]+:", h) or h.startswith("//"): continue
            q = os.path.normpath(os.path.join(base, urllib.parse.unquote(h))).replace(os.sep, "/")
            if q.endswith("/"): q += "index.html"
            if os.path.isdir(os.path.join(site, q)):   # a folder link counts as reaching every file listed in it
                for f in sorted(os.listdir(os.path.join(site, q))):
                    todo.append(q.rstrip("/") + "/" + f)
                continue
            todo.append(q)
    return seen
def check(site, man_docs):
    fails = []
    listed = {d["path"] for d in man_docs}; present = set(included(site))
    for p in sorted(present - listed): fails.append(f"D1: {p} is served but not listed in release.json")
    for p in sorted(listed - present): fails.append(f"D1: {p} is listed in release.json but not served")
    reached = crawl(site)
    for p in sorted(present - reached): fails.append(f"D2: {p} is not reachable by links from index.html")
    return fails
def verify_manifest(site):
    man = json.load(open(os.path.join(site, "release.json")))
    fails = []
    for d in man.get("documents", []):
        f = os.path.join(site, d["path"])
        if not os.path.isfile(f): fails.append(f"D1: {d['path']} missing")
        elif _sha(f) != d["sha256"]: fails.append(f"D1: {d['path']} changed since the manifest was written")
    return fails + check(site, man.get("documents", []))
