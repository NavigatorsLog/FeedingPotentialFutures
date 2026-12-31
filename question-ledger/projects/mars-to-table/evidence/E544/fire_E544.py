# the fire water of E-541 (sheet D-621): the same lines, header 2 and the nozzle line moved below the ducts
W_ = lambda h: math.sqrt((1.62 - .048) ** 2 - (h - 1.08) ** 2); Pt = lambda x, h, z: (x, FL + h, z); H1 = (-.083, .168); H1d = (-.195, .168); H2 = (2.342, -.10); HN = (2.342, .10); FLAT = [(3.374, 3.90, 0, .1), (4.96, 5.66, .1, 0), (12.02, 12.60, .1, .1), (13.66, 14.24, .1, .1), (20.72, 21.30, .1, .1), (22.36, 22.94, .1, .1)]; up = [.03, .3, .6, .9, 1.2, 1.5, 1.8, 2.05, 2.15]; fi = []
def dip(x0, x1, h, z, low):   # a line along the corridor that goes down under every crossing duct
    p = [Pt(x0, h, z)]
    for a, b, sa, sb in FLAT:
        if b > x0 and a < x1: p += [Pt(a - sa, h, z), Pt(a, low, z), Pt(min(b, x1), low, z)] + ([Pt(b + sb, h, z)] if b + sb < x1 else [])
    if p[-1][0] < x1: p.append(Pt(x1, h, z))
    return p
def fire(id, p, r=.0127, **k): t = round_("WM-" + id, p, 2 * r, kind="fire", liquid=True, joins=[], through_plate=True, **k); fi.append(t); return t
fire("H1", [Pt(2.86, *H1), Pt(20.25, *H1)]); fire("H2", dip(2.86, 23.17, *H2, 2.19))
for d, s, A, B, xl in ((4.35, 1, 2.86, 2.985, (1.45, 4.35, 7.55)), (4.35, -1, 5.86, 5.725, None), (13.05, -1, 11.55, 11.685, None), (13.05, 1, 11.55, 11.685, (10.15, 13.05, 15.95)), (21.75, -1, 20.25, 20.385, (18.85, 21.75, 24.95))):
    n = f"{d}{'+' if s > 0 else '-'}"; res = d == 13.05 and s < 0; low = [Pt(10.33, *H1), Pt(10.33, *H1d), Pt(10.33, -.20, .70), Pt(A, -.20, .80)] if s > 0 and d == 13.05 else [Pt(A, *H1), Pt(A, *H1d), Pt(A, -.20, .80)] if s > 0 else [Pt(10.33, *H1), Pt(10.33, *H1d), Pt(10.33, -.20, -.70), Pt(A, -.20, -.80)] if res else [Pt(A, *H1), Pt(A, *H1d), Pt(A, -.20, -.80)]; wall = lambda x, a, c: [Pt(x, h, s * W_(h)) for h in up if a < h < c]
    fire(n + "a", low + [Pt(A, -.02, s * 1.10)] + wall(A, 0, 1.0) + [Pt(A, 1.10, s * W_(1.10))]); fire(n + "b", [Pt(A, 1.10, s * W_(1.10))] + wall(A, 1.15, 2.2) + [Pt(A, 2.21, s * .85)] + ([Pt(A, 2.21, .02)] if s > 0 else ([Pt(A, 2.335, -.70)] if d == 4.35 else [Pt(A, 2.21, -.22)])) + [Pt(A, *H2)])
    q = s * W_(1.10); fire(n + "c", [Pt(A, 1.10, q), Pt(B, 1.10, q)] + wall(B, 1.15, 1.45) + [Pt(B, 1.50, s * W_(1.50)), Pt(d + math.copysign(1.19, B - d), 1.50, s * (W_(1.50) + .01))])
    if xl: fire(n + "d", [Pt(B, 1.50, s * W_(1.50))] + wall(B, 1.6, 2.14) + [Pt(B, 2.17, s * .88), Pt(B, 2.17, .10 + s * .10), Pt(B, *HN)], .0095); fire(n + "e", dip(xl[0] - .05, xl[2] + .05, *HN, 2.17), .0095)
zs = math.sqrt(1.62 ** 2 - 1.38 ** 2) + .01; fire("setG1", [Pt(3.6, -.30, zs), Pt(3.6, -.255, .72)], as_before=True); fire("setG1b", [Pt(3.6, -.255, .72), Pt(3.6, *H1d), Pt(3.6, *H1)]); X4 = 23.17; fire("setG4", [Pt(22.5, -.30, -zs), Pt(22.5, -.305, -.76)], as_before=True); fire("setG4b", [Pt(22.5, -.305, -.76), Pt(X4, -.305, -.76), Pt(X4, -.20, -.86), Pt(X4, -.02, -1.10)] + [Pt(X4, h, -W_(h)) for h in up] + [Pt(X4, 2.21, -.85), Pt(X4, 2.335, -.70), Pt(X4, *H2)])
fid = [t["id"] for t in fi]
for t in fi: t["joins"] = [q for q in fid if q != t["id"]] + DECK
