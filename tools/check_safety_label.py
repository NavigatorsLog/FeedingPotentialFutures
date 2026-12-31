"""Does everything a reader can open on the site say that the safety gate is not passed, and does nothing claim that it is?
python3 tools/check_safety_label.py [ROOT]   exits 1 if a file fails. Runs on every push (.github/workflows/question-ledger.yml).
AI safety gate not yet passed; human review required (DR-25)."""
import glob, os, re, shutil, subprocess, sys, zipfile
ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LABEL = re.compile(r"safety gate (is )?not (yet )?(been )?passed", re.I)
CLAIM = re.compile(r"safety gate (has |was |is )?(now )?passed|certified safe|proven safe for (crew|people)|(is|are) (now )?(approved|certified|cleared) for (crew|use|flight|people|eating)|(is|are) (now )?safety[- ]approved", re.I)
# files that hold no claim about the design: licences, crawler rules, pages that only send the reader on, and one bare data table
EXEMPT = {"site/robots.txt", "site/files/P0_review_packet_v1.csv"}
def faults(name, text):
    if name in EXEMPT or "LICENSE" in name or 'http-equiv="refresh"' in text: return []
    live = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<s>.*?</s>", "", text, flags=re.S))); o = []
    if not LABEL.search(live): o.append("no safety label")
    o += ["claims approval: " + live[max(0, m.start() - 40):m.end() + 20].strip() for m in CLAIM.finditer(live) if not re.search(r"\b(nothing|not|no|never|until|before|if|when)\b[^.]*$", live[max(0, m.start() - 60):m.start()], re.I)]
    return o
# control and decoys: a labelled page passes; the same page without its label, and one that claims approval, must fail
OK = "<p>AI safety gate not yet passed; human review required (DR-25).</p>"
assert faults("a", OK) == [] and faults("a", "<p>Hello</p>") and faults("a", OK + "<p>The safety gate has passed.</p>") and faults("a", OK + "<p>The galley is approved for crew.</p>") and faults("a", OK + "<p>Nothing here is safety-approved.</p>") == [], "the check cannot tell good from bad"
def read(f):   # the text of a file, or None for a kind that is not read
    e = f.rsplit(".", 1)[-1].lower()
    if e in ("html", "md", "csv", "txt"): return open(f, encoding="utf-8", errors="ignore").read()
    if e in ("xlsx", "docx", "pptx"): z = zipfile.ZipFile(f); return " ".join(z.read(n).decode("utf-8", "ignore") for n in z.namelist() if n.endswith(".xml"))
    if e == "pdf" and shutil.which("pdftotext"): return subprocess.run(["pdftotext", f, "-"], capture_output=True, text=True).stdout
bad = {}; n = 0; pdf = bool(shutil.which("pdftotext"))   # GitHub's machine has no pdftotext, so PDFs are read only before a release, on the machine that makes it
for f in sorted(glob.glob(os.path.join(ROOT, "site/**/*"), recursive=True)):
    t = read(f) if os.path.isfile(f) else None
    if t is not None:
        n += 1; r = os.path.relpath(f, ROOT).replace(os.sep, "/"); x = faults(r, t)
        if x: bad[r] = x
print(f"{n} files read, PDFs {'read' if pdf else 'not read here'}, {len(bad)} with a fault"); [print(" ", k, v[:3]) for k, v in bad.items()]; sys.exit(1 if bad else 0)
