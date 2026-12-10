"""Publish a drawing revision to the site: sheet PDFs, full and thumbnail images, and the merged package. Kept so the step can be repeated (E-331; the
image settings reproduce the Rev EG images byte for byte: full = RGB WebP quality 82 method 4; thumb = 900 x 582 Lanczos, quality 80 method 4).
Usage: python3 publish_revision.py <build dir> <REV> <out dir> [<evidence drawings dir>]   (writes <out>/drawings/* and <out>/Mars_to_Table_Drawing_Package_Inc2_Rev<REV>.pdf;
E-360: with an evidence dir, also moves its current sheet copies to superseded_Rev<old>/ and writes this revision's copies, so reviewers never read stale sheets)
Package order: the sheet number in each title block (n of N)."""
import sys, os, json, glob, subprocess
from PIL import Image
B, REV, OUT = sys.argv[1:4]; EVID = sys.argv[4] if len(sys.argv) > 4 else None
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
if EVID:   # E-360: refresh the evidence copies reviewers read
    old = {json.load(open(f))["title_block"].get("rev") for f in glob.glob(os.path.join(EVID, "D-*.json"))}
    for o in old - {REV, None}:
        os.makedirs(os.path.join(EVID, f"superseded_Rev{o}"), exist_ok=True)
        for f in glob.glob(os.path.join(EVID, "D-*.json")):
            if json.load(open(f))["title_block"].get("rev") == o: os.replace(f, os.path.join(EVID, f"superseded_Rev{o}", os.path.basename(f)))
    n = 0
    for f in glob.glob(os.path.join(B, "manifest_*.json")):
        m = json.load(open(f))
        if m.get("decoy"): continue
        assert m["title_block"].get("rev") == REV, (f, m["title_block"].get("rev"))
        json.dump({k: m[k] for k in ("sheet", "title", "title_block", "texts", "symbols", "lines", "holds", "hold_refs") if k in m}, open(os.path.join(EVID, m["sheet"] + ".json"), "w"), indent=1, ensure_ascii=False); n += 1
    print(json.dumps({"evidence_copies": n, "superseded": sorted(old - {REV, None})}))
