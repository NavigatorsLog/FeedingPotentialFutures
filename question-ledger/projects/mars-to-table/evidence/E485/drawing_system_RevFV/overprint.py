"""Text printed over text on any sheet (E-485). Usage: overprint.py DIR. Word boxes from pdftotext; two words from different lines whose boxes overlap by over 25% of the smaller one."""
import sys, glob, os, re, subprocess
def words(p):
    x = subprocess.run(["pdftotext", "-bbox-layout", p, "-"], capture_output=True, text=True).stdout; out = []
    for li, l in enumerate(re.findall(r"<line .*?</line>", x, re.S)):
        for m in re.finditer(r'<word xMin="([\d.]+)" yMin="([\d.]+)" xMax="([\d.]+)" yMax="([\d.]+)">(.*?)</word>', l): out.append((li,) + tuple(map(float, m.groups()[:4])) + (m.group(5),))
    return out
bad = {}
for p in sorted(glob.glob(sys.argv[1] + "/D-*.pdf")):
    w = sorted(words(p), key=lambda a: a[2]); hit = []
    for i, a in enumerate(w):
        ah = a[4] - a[2]
        for b in w[i + 1:]:
            if b[2] > a[4]: break
            sh = 0.18; ay0, ay1, by0, by1 = a[2] + sh * ah, a[4] - sh * ah, b[2] + sh * (b[4] - b[2]), b[4] - sh * (b[4] - b[2])   # trim the empty top and bottom of each box
            ox, oy = min(a[3], b[3]) - max(a[1], b[1]), min(ay1, by1) - max(ay0, by0)
            if ox > 0 and oy > 0 and ox * oy > .25 * min((a[3] - a[1]) * (ay1 - ay0), (b[3] - b[1]) * (by1 - by0)) and a[5] != b[5]: hit.append((a[5], b[5], round(a[1] / 72, 1), round(a[2] / 72, 1)))
    if hit: bad[os.path.basename(p)[:5]] = hit
for k, v in bad.items(): print(k, len(v), v[:8])
print("sheets with overprint", len(bad))
