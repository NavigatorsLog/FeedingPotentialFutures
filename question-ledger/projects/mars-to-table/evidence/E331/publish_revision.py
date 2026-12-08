"""Publish a drawing revision to the site: sheet PDFs, full and thumbnail images, and the merged package. Kept so the step can be repeated (E-331; the
image settings reproduce the Rev EG images byte for byte: full = RGB WebP quality 82 method 4; thumb = 900 x 582 Lanczos, quality 80 method 4).
Usage: python3 publish_revision.py <build dir> <REV> <out dir>   (writes <out>/drawings/* and <out>/Mars_to_Table_Drawing_Package_Inc2_Rev<REV>.pdf)
Package order: the sheet number in each title block (n of N)."""
import sys, os, json, glob, subprocess
from PIL import Image
B, REV, OUT = sys.argv[1:4]
os.makedirs(os.path.join(OUT, "drawings"), exist_ok=True)
sheets = []
for f in glob.glob(os.path.join(B, "manifest_*.json")):
    m = json.load(open(f))
    if m.get("decoy"): continue
    tb = m["title_block"]; n = int(str(tb["sheet"]).split()[0])
    stem = os.path.join(B, os.path.basename(str(m.get("file") or "")).rsplit(".", 1)[0]) if m.get("file") else None
    sheets.append((n, m["sheet"], stem))
sheets.sort()
assert [s[0] for s in sheets] == list(range(1, len(sheets) + 1)), [s[0] for s in sheets]
pdfs = []
for n, sid, stem in sheets:
    if stem is None or not os.path.exists(stem + ".pdf"):
        c = [p for p in glob.glob(os.path.join(B, sid + "_*.pdf"))]; assert len(c) == 1, (sid, c); stem = c[0][:-4]
    base = os.path.basename(stem); pdfs.append(stem + ".pdf")
    subprocess.run(["cp", stem + ".pdf", os.path.join(OUT, "drawings", base + ".pdf")], check=True)
    im = Image.open(stem + ".png").convert("RGB")
    im.save(os.path.join(OUT, "drawings", base + "_full.webp"), "WEBP", quality=82, method=4)
    im.resize((900, 582), Image.LANCZOS).save(os.path.join(OUT, "drawings", base + "_thumb.webp"), "WEBP", quality=80, method=4)
pkg = os.path.join(OUT, f"Mars_to_Table_Drawing_Package_Inc2_Rev{REV}.pdf")
subprocess.run(["pdfunite"] + pdfs + [pkg], check=True)
print(json.dumps({"sheets": len(sheets), "package": pkg, "order": [s[1] for s in sheets][:5] + ["..."]}))
