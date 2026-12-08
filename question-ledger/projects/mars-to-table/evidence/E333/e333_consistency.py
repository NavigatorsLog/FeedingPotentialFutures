"""E-333 R6: flag current statements of 94 open holds or of Rev EH as the current drawing set. Usage: python3 e333_consistency.py <path> [<path> ...]
Struck text (~~ ~~, <s>, <del>) and history pages (experiment reports, review registers) are skipped."""
import sys, os, re, glob, html, json
PAT = re.compile(r"\b94 (?:are )?(?:still )?open\b|\b94 open holds\b|\bopen 94\b|\bcurrent(?:ly)? (?:set|revision|drawings?)[^.<>]{0,40}Rev EH\b|\bRev EH \(current|DRAWINGS · REV EH|\"drawing_revision\": \"EH\"|from drawings[^.<>]{0,80}Rev EH\b", re.I)
STRUCK = re.compile(r"~~.*?~~|<s>.*?</s>|<del>.*?</del>|<s [^>]*>.*?</s>", re.S)
HIST = re.compile(r"/reports/(?:E|R)-\d+|E33[12]|deploy_checks|superseded|/evidence/", re.I)
bad = []
for p in sys.argv[1:]:
    files = [p] if os.path.isfile(p) else [x for x in glob.glob(os.path.join(p, "**", "*"), recursive=True) if x.endswith((".html", ".json", ".js", ".md", ".py"))]
    for f in files:
        if HIST.search(f.replace(os.sep, "/")): continue
        s = STRUCK.sub(" ", open(f, encoding="utf-8", errors="ignore").read())
        s = html.unescape(re.sub(r"<[^>]+>", " ", s)) if f.endswith(".html") else s
        for m in PAT.finditer(s): bad.append((f, s[max(0, m.start() - 70):m.end() + 40].replace("\n", " ")))
print(json.dumps({"flags": len(bad), "items": bad[:40]}, indent=1)); sys.exit(1 if bad else 0)
