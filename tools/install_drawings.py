"""Install a newly built drawing set: sheet records, PDFs, pictures, package and every place a page names the revision.
Usage: python3 tools/install_drawings.py BUILT_DIR OLD_REV NEW_REV DATE   (run from the repository root)
AI safety gate not yet passed; human review required (DR-25)."""
import glob, hashlib, io, json, os, re, subprocess, sys
from PIL import Image
B, OLD, NEW, DAY = sys.argv[1:5]; ED = "question-ledger/projects/mars-to-table/evidence/drawings"; SD = "site/drawings"
K = ("sheet", "title", "title_block", "texts", "symbols", "lines", "holds", "hold_refs")
S = sorted(os.path.basename(p)[:-5] for p in glob.glob(f"{ED}/D-*.json")); N0 = len(S)
NEW_S = sorted(s for s in (os.path.basename(p)[9:-5] for p in glob.glob(f"{B}/manifest_D-*.json")) if s not in S and s != "D-450")   # sheets added in this revision; D-450 is the review decoy
N = N0 + len(NEW_S); sup = f"{ED}/superseded_Rev{OLD}"
assert N0 == json.load(open("site/release.json"))["drawing_sheets"] and not os.path.exists(sup), "already installed, or the sheet count does not match release.json"
os.makedirs(sup); pages = []
for s in NEW_S:
    m = json.load(open(f"{B}/manifest_{s}.json")); assert m["title_block"]["rev"] == NEW and not any("[?" in t["text"] for t in m["texts"]), s
    open(f"{ED}/{s}.json", "w", encoding="utf-8").write(json.dumps({k: m[k] for k in K}, indent=1, ensure_ascii=False))
    new = glob.glob(f"{B}/{s}_*.pdf"); assert len(new) == 1, s; dst = f"{SD}/{os.path.basename(new[0])}"; open(dst, "wb").write(open(new[0], "rb").read()); pages.append(dst); stem = dst[:-4]
    im = Image.open(io.BytesIO(subprocess.run(["pdftoppm", "-r", "150", "-png", "-singlefile", dst], capture_output=True, check=True).stdout)).convert("RGB"); assert im.size == (2550, 1650)
    im.save(stem + "_full.webp", quality=82, method=6); im.resize((900, 582), Image.LANCZOS).save(stem + "_thumb.webp", quality=80, method=6)
for s in S:
    old = open(f"{ED}/{s}.json", encoding="utf-8").read(); assert json.loads(old)["title_block"]["rev"] == OLD
    m = json.load(open(f"{B}/manifest_{s}.json")); assert m["title_block"]["rev"] == NEW and not any("[?" in t["text"] for t in m["texts"]), s
    open(f"{sup}/{s}.json", "w", encoding="utf-8").write(old); open(f"{ED}/{s}.json", "w", encoding="utf-8").write(json.dumps({k: m[k] for k in K}, indent=1, ensure_ascii=json.dumps(json.loads(old), indent=1) == old))
    pdf = glob.glob(f"{SD}/{s}_*.pdf"); new = glob.glob(f"{B}/{s}_*.pdf"); assert len(pdf) == 1 == len(new) and os.path.basename(pdf[0]) == os.path.basename(new[0]), s
    data = open(new[0], "rb").read(); open(pdf[0], "wb").write(data); pages.append(pdf[0]); stem = pdf[0][:-4]
    im = Image.open(io.BytesIO(subprocess.run(["pdftoppm", "-r", "150", "-png", "-singlefile", pdf[0]], capture_output=True, check=True).stdout)).convert("RGB"); assert im.size == (2550, 1650)
    im.save(stem + "_full.webp", quality=82, method=6); im.resize((900, 582), Image.LANCZOS).save(stem + "_thumb.webp", quality=80, method=6)
a, b = (f"site/files/Mars_to_Table_Drawing_Package_Inc2_Rev{r}.pdf" for r in (OLD, NEW)); order = {json.load(open(f"{ED}/{s}.json"))["title_block"]["sheet"].split()[0]: p for s, p in zip(NEW_S + S, pages)}
subprocess.run(["pdfunite"] + [order[str(i)] for i in range(1, N + 1)] + [b], check=True); os.remove(a)
n = 0
for p in glob.glob("site/*.html"):
    t = open(p, encoding="utf-8").read(); u = t
    u = re.sub(rf"Drawings Rev {OLD} \({N0} sheets\), \d{{4}}-\d\d-\d\d", f"Drawings Rev {NEW} ({N} sheets), {DAY}", u)
    for x in ("drawings now Rev %s", "sheets (Rev %s)", "the current set is Rev %s, not yet compared", "· Rev %s<", "· REV %s<", "Inc2_Rev%s.pdf", "Rev CU to Rev %s,"): u = u.replace(x % OLD, x % NEW)
    u = u.replace(f"sheet ({N0}, Rev {OLD})", f"sheet ({N}, Rev {NEW})").replace(f"Engineering drawings ({N0} sheets)", f"Engineering drawings ({N} sheets)")
    if p.endswith("glossary.html"): u = re.sub(rf"(, {OLD})(</td>)", rf"\1, {NEW}\2", u)
    if u != t: open(p, "w", encoding="utf-8").write(u); n += 1
r = json.load(open("site/release.json", encoding="utf-8")); r.update(drawing_revision=NEW, drawing_sheets=N, package_pdf=os.path.basename(b), package_sha256=hashlib.sha256(open(b, "rb").read()).hexdigest())
open("site/release.json", "w", encoding="utf-8").write(json.dumps(r, indent=1, ensure_ascii=False))
print("sheets", len(pages), "pages updated", n, "package", os.path.basename(b), os.path.getsize(b))
