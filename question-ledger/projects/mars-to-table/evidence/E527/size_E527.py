"""E-527: drains, mains and rails, sized. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
g0 = 9.80665; GR = dict(Earth=9.80665, Mars=3.71, Moon=1.62); N = .009; Q = dict(G1=4.4, G2=8.27, G3=6.61, G4=4.53)
def half(d, S, g): return 1000 * (math.pi * d * d / 8) * (d / 4) ** (2 / 3) * math.sqrt(S) / N * math.sqrt(g / g0)           # L/s, half full
def rect(w, y, S, g): a = w * y; return 1000 * a * (a / (w + 2 * y)) ** (2 / 3) * math.sqrt(S) / N * math.sqrt(g / g0)
def need(q, S, g): d = .01; 
def depth(q, w, S, g):
    lo, hi = 0, .3
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if rect(w, m, S, g) < q else (lo, m)
    return hi
def dmin(q, S, g):
    lo, hi = .002, 1.
    for _ in range(60): m = (lo + hi) / 2; lo, hi = (m, hi) if half(m, S, g) < q else (lo, m)
    return hi
out = {}
c = {k: half(.0221, .01, v) for k, v in GR.items()}; out["control_1in_L_s"] = c; print("control 1 in tube, 1%, half full (record Moon .024 Mars .039 Earth .069):", {k: round(v, 4) for k, v in c.items()})
for r, q in Q.items():
    tray = q / 248; row = 8 * tray; stack = 3 * row; side = q / 2
    o = out[r] = dict(q=q, row_L_s=row)
    print(r, 'row of 8', round(row, 3), 'L/s; gutter 60 wide at 1%: depth mm', {k: round(1000 * depth(row, .06, .01, g), 1) for k, g in GR.items()}, '| collector for half the room, bore mm at 1, 2, 3, 4%:', {k: [round(1000 * dmin(side, s, g)) for s in (.01, .02, .03, .04)] for k, g in GR.items()}, '| main bore for 1.2 m/s: whole', round(1000 * math.sqrt(q / 1000 / 1.2 * 4 / math.pi)), 'half', round(1000 * math.sqrt(q / 2000 / 1.2 * 4 / math.pi)), 'quarter', round(1000 * math.sqrt(q / 4000 / 1.2 * 4 / math.pi)), 'riser(3 rows x2)', round(1000 * math.sqrt(6 * row / 1000 / 1.2 * 4 / math.pi)), 'row', round(1000 * math.sqrt(row / 1000 / 1.2 * 4 / math.pi)))
json.dump(out, open('size0.json', 'w'))
# rail: tube at mid-span between brackets, load P in any direction
for od, t in ((38.1, 1.65), (38.1, 2.1), (38.1, 3.0), (34, 2)):
    I = math.pi / 64 * (od ** 4 - (od - 2 * t) ** 4)
    for L in (600, 750, 900):
        M = 1370 * L / 4; s = M * od / 2 / I; d = 1370 * L ** 3 / 48 / 68900 / I; print('rail', od, t, 'span', L, 'stress MPa %.0f' % s, 'yield margin at 1.25 (6061-T6 240): %.2f' % (240 / 1.25 / s), 'break at 2.0 (290): %.2f' % (290 / 2 / s), 'sag %.1f mm' % d)
