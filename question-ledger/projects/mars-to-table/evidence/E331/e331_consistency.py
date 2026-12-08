"""E-331 R2: find any current statement of the Earth chamber as 13.6 m. Usage: python3 e331_consistency.py <manifest dir> <path> [<path> ...]
Sheet records (manifest_D-402.json, manifest_D-407.json): any text that is exactly '13.6' or contains '13.6 m' is flagged.
Other files (html, json, js, md): chamber-context patterns. Revision history rows and struck text (~~...~~, <s>, <del>) are skipped."""
import sys, os, re, json, glob, html
CTX = re.compile(r"13\.6\s?m\s+(cylinder|long|chamber)|chamber[^.<>]{0,80}?\b13\.6\s?m\b|cylinder length[^0-9]{0,25}13\.6\b|VC-E-01[^.<>]{0,80}?\b13\.6\b", re.I)
STRUCK = re.compile(r"~~.*?~~|<s>.*?</s>|<del>.*?</del>|<s [^>]*>.*?</s>", re.S)
HIST = re.compile(r"Revision history|E-138 report|reports/E-138|reports/E-218|reports/E-32[3-9]|reports/E-331|E138|E218|E331", re.I)
bad = []
mdir = sys.argv[1]
for sh in ("D-402", "D-407"):
    f = os.path.join(mdir, f"manifest_{sh}.json")
    if not os.path.exists(f): bad.append((f, "missing sheet record")); continue
    for it in json.load(open(f)).get("texts", []):
        t = str(it.get("text", ""))
        if t.strip() == "13.6" or "13.6 m" in t: bad.append((f, t[:120]))
for p in sys.argv[2:]:
    files = [p] if os.path.isfile(p) else [x for x in glob.glob(os.path.join(p, "**", "*"), recursive=True) if x.endswith((".html", ".json", ".js", ".md"))]
    for f in files:
        if HIST.search(f): continue
        s = STRUCK.sub(" ", open(f, encoding="utf-8", errors="ignore").read())
        s = html.unescape(re.sub(r"<[^>]+>", " ", s)) if f.endswith(".html") else s
        for m in CTX.finditer(s): bad.append((f, s[max(0, m.start() - 60):m.end() + 40].replace("\n", " ")))
print(json.dumps({"flags": len(bad), "items": bad[:40]}, indent=1)); sys.exit(1 if bad else 0)
