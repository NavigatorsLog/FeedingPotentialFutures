"""E-564 part 3: the pipes that cool the lamps, in metres, for one room. python3 lay564.py   writes lay_G1.json to lay_G4.json. AI safety gate not yet passed; human review required (DR-25)."""
import json, numpy as np
L = json.load(open("lamps.json")); I = json.load(open("inputs_E564_A4.json")); V = lambda k: I[k]["v"]
ZF, ZR, Z1, YF, YR, UF, UR = .092, .0515, .0505, -.0865, -.153, -.190, -.235   # behind the lamp ends: feed riser, return riser, arms; cross pipes between two floor beams; the same where they pass under a beam
XI, XO = 1.152, 3.250; RS = .009525; STEPSIDE = dict(G1=-1, G2=1, G3=1, G4=-1)
def room(g):
    JY = .76
    T, H, J, W, B, K = [], [], [], [], [], []; rr, rc, rm = V("riser")[g][0] / 2000, V("cross")[g][0] / 2000, V("main")[g][0] / 2000; ra = .004765
    def tube(id, part, P, r, mat="cyan"): T.append(dict(id=id, part=part, P=[[round(float(q), 4) for q in p] for p in P], r=r, mat=mat))
    def cyl(id, part, a, b, r, mat, on): K.append(dict(id=id, part=part, a=[round(float(q), 4) for q in a], b=[round(float(q), 4) for q in b], r=r, mat=mat, on=on))
    def box(id, part, a, b, mat, on): K.append(dict(id=id, part=part, c=[round((p + q) / 2, 4) for p, q in zip(a, b)], h=[round(abs(p - q) / 2, 4) for p, q in zip(a, b)], mat=mat, on=on))
    def valve(id, part, x, y, z, rp, dx, dz):   # a ball valve at the foot of a riser, with a lever
        cyl(id, part, [x, y - .028, z], [x, y + .028, z], rp + .006, "steel", id); a = [x + dx * (rp + .004) - abs(dz) * .006, y - .010, z + dz * (rp + .004) - abs(dx) * .006]; b = [x + dx * .095 + abs(dz) * .006, y + .010, z + dz * .095 + abs(dx) * .006]; box(id + " lever", part, a, b, "yellow", id)
    def hold(id, a, b, on): H.append(dict(id=id, c=[round((p + q) / 2, 4) for p, q in zip(a, b)], h=[round(abs(p - q) / 2, 4) for p, q in zip(a, b)], on=on))
    lamps = [dict(lo=f[0], hi=f[1], y=f[0][1], thick=f[1][1] - f[0][1] > .03) for f in L[g]]
    for l in lamps: l["turn"] = l["hi"][0] - l["lo"][0] > .9   # the two racks at the far end lie across
    def arms(n, part, l, M, xf, xr, jog, ZF=ZF, Z1=Z1):
        """M(a, y, d) gives the place: a along the rack end, y up, d = distance out from the lamp end. One pipe to the lamp's end block, one back; the block shares the water out to the bars"""
        ac = l["ac"]; u = 1 if ac > xf else -1; t = l["thick"]; b = l["y"]; near, far = ac + u * .05, ac + u * .14
        yf, yr, yin, din = ((b - .190, b - .290) if b > 3 else (b + .033, b - .045)) + (b + .010, -.012) if t else (b - .009, b - .075, b - .009, -.012); aj = xf + u * .048 if jog else xf
        tube(n + " feed", part, [M(xf, yf, ZF)] + ([M(aj, yf, ZF)] if jog else []) + [M(aj, yf, Z1), M(near, yf, Z1)] + ([M(near, b + .033, Z1), M(near, b + .033, din)] if t and b > 3 else [M(near, yf, din)]), ra)
        tube(n + " back", part, [M(xr, yr, Z1), M(far, yr, Z1), M(far, yin, Z1)] + [M(far, yin, din)], ra, "blue")
        if not t: B.append(dict(id=n + " block", c=[round(float(q), 4) for q in M(ac, b - .009, -.020)], h=[round(float(abs(q)), 4) for q in np.array(M(.21, .009, .018)) - np.array(M(0, 0, 0))]))
        for k, a, y in (("feed", near - u * .030, yf), ("back", near - u * .030, yr)): J.append(dict(id=n + " " + k, c=[round(float(q), 4) for q in M(a, y, Z1)], ax=[abs(round(p - q)) for p, q in zip(M(1, 0, 0), M(0, 0, 0))], r=.0095, l=.022))
    for s, half, part in ((-1, "A", "CW-Gn-15"), (1, "B", "CW-Gn-17")):
        rc = V("cross")[g][0] / 2000 + (.001575 if s < 0 and g != "G3" else 0)
        zc, zb = s * (6.203 + ZF), s * (6.203 + ZR); zm = zc; ym = -.275 if s < 0 else -.235; xmf, xmb = (2.235, 2.33) if s < 0 else (3.075, 3.010); right = {}
        for e in (-1, 1):
            inner = [l for l in lamps if not l["turn"] and .5 < e * (l["lo"][0] + l["hi"][0]) / 2 < 2 and s * (l["lo"][2] + l["hi"][2]) > 0]; out = [l for l in lamps if not l["turn"] and e * (l["lo"][0] + l["hi"][0]) / 2 > 2 and s * (l["lo"][2] + l["hi"][2]) > 0]
            runs = [(XI, inner, 6.203)] + [(XO, [l for l in out if abs(max(abs(l["lo"][2]), abs(l["hi"][2])) - ze) < .02], ze) for ze in sorted({round(max(abs(l["lo"][2]), abs(l["hi"][2])), 2) for l in out})]
            for X, ls, ze in runs:
                rf = rr + (.0016 if X == XI and g == "G4" and s < 0 else 0)   # six lamps each at the greatest flow
                if abs(ze - 6.203) < .02: ze = 6.203
                else: ze = max(abs(l["hi"][2]) for l in ls)
                for l in ls: l["ac"] = e * (l["lo"][0] + l["hi"][0]) / 2
                step = s > 0 and X == XO and STEPSIDE[g] == e and ze == 6.203; xr = X + (.035 if step else 0); n = f"{half} riser {'right' if e > 0 else 'left'} {'inner' if X == XI else 'outer'} {ze:.1f}"; M = lambda a, y, d, e=e, s=s, ze=ze: [e * a, y, s * (ze + d)]
                top = 4.115 if X == XI else 2.240
                if ze != 6.203:   # beside an escape door the rack ends earlier: two pipes pass under one beam
                    zq = ze - .032 if abs(ze + ZF - 4.5) < .05 else ze; upf = [[e * X, YF, s * (ze + ZF)]] if zq == ze else [[e * (X - .039), ym, s * (zq + ZF)], [e * (X - .039), .08, s * (zq + ZF)], [e * (X - .039), .08, s * (ze + ZF)], [e * X, .08, s * (ze + ZF)]]; upb = [[e * xr, YR, s * (ze + ZR)]] if zq == ze else [[e * 3.175, YR, s * (ze + ZR)], [e * 3.175, .26, s * (ze + ZR)], [e * xr, .26, s * (ze + ZR)]]
                    if e > 0: tube(n + " way feed", part, [[xmf, ym, s * (zq + ZF)], *([[xmf, YF, s * (zq + ZF)]] if zq == ze else []), *upf, [e * X, top, s * (ze + ZF)]], rr); tube(n + " way back", part, [[xmb, ym, s * (ze + ZR)], [xmb, YR, s * (ze + ZR)], *upb, [e * xr, top, s * (ze + ZR)]], rr, "blue"); right[e] = max(right.get(e, 0), 3.12)
                    else: tube(n + " way feed", part, [[e * 3.07, YF, zc], [e * 3.07, UF, zc], [e * 3.07, UF, s * (zq + ZF)], [e * 3.07, YF, s * (zq + ZF)], *upf, [e * X, top, s * (ze + ZF)]], rr)
                    if e < 0: tube(n + " way back", part, [[e * 3.12, YR, zb], [e * 3.12, UR, zb], [e * 3.12, UR, s * (ze + ZR)], [e * 3.12, YR, s * (ze + ZR)], *upb, [e * xr, top, s * (ze + ZR)]], rr, "blue"); right[e] = max(right.get(e, 0), 3.12)
                else: tube(n + " feed", part, [[e * X, YF, zc], [e * X, top, zc]], rf); tube(n + " back", part, [[e * X, YR, zb], [e * X, top, zb]] if not step else [[e * X, YR, zb], [e * X, JY, zb], [e * xr, JY, zb], [e * xr, top, zb]], rr, "blue"); right[e] = max(right.get(e, 0), xr)
                for l in ls: arms(f"{n} {l['y']:.1f} {l['ac']:.2f}", part, l, M, X, xr, not step)
                valve(n + " feed valve", part, e * X, .72, s * (ze + ZF), rf, e, 0); valve(n + " back valve", part, e * (X if step else xr), .63, s * (ze + ZR), rr, e, 0); cyl(n + " vent", part, [e * X, top, s * (ze + ZF)], [e * X, top + .030, s * (ze + ZF)], .008, "steel", n)
                for y in (.42, 1.20, 2.05, 2.95, 3.80) if X == XI else (.42, .96, 1.62, 2.225) if ze == 6.203 else (.60, .96, 1.62, 2.225): hold(f"{n} {y}", [e * (1.080 if X == XI else X - .020), y - .006, s * (ze + .0305)], [e * (X + rf + .010 if X == XI else 3.310 if step else 3.276), y + .006, s * (ze + ZF + rf + .006)], "RK-Gn")
                if X == XI:   # a valve at the foot of each riser, hand height 0.75 m
                    pass
        for k, y, z, mat, xm in (("feed", YF, zm, "cyan", xmf), ("back", YR, zb, "blue", xmb)):
            tube(f"{half} cross {k}", part, [[-XI, y, z], [xm, y, z]], rc, mat); xs = {e: (XO if right[e] > 3.2 else 3.07 if k == "feed" else 3.12) for e in (-1, 1)}
            tube(f"{half} cross {k} left", part, [[-XI, y, z], [-xs[-1], y, z]], RS, mat); [tube(f"{half} cross {k} right", part, [[xm, y, z], [xs[1], y, z]], RS, mat) for _ in (1,) if right[1] > 3.2]
        for x in (-2.75, -1.80, -.45, .45, 1.80, 2.72): hold(f"{half} cross {x}", [x - .006, YF + .020, s * 6.478], [x + .006, YR - .024, s * (6.203 + ZR - rc - .008)], "FLR")
        tube(f"{half} main feed", part, [[xmf, ym, -.36 if s < 0 else -.10], [xmf, ym, zm], [xmf, YF, zm]], rm); Q = [[xmb, YR, zb], [xmb, ym, zb]] + ([[xmb, ym, .02], [xmb, ym, .34]] if s < 0 else [[xmb, ym, -.29], [xmb, -.40, -.29], [2.52, -.40, -.29], [2.52, -.40, -.10], [2.52, -.40, .24]]); tube(f"{half} main back", part, Q[:-1], rm, "blue"); tube(f"{half} main hose", part, Q[-2:], rm + .001, "dark")
        for k in range(-1, 7):
            q = s * (k + .5)
            if abs(q) > 6 or q * s < 0 and s < 0: continue
            for nm, x in (("feed", xmf), ("back", xmb)):
                if nm == "feed" or s < 0 or q > 0: hold(f"{half} main {nm} {q}", [x - rm - .008, -.150, q - .006], [x + rm + .008, ym - rm - .008, q + .006], "FLR")
        part2 = "TCV-Gn-119" if s < 0 else "TCV-Gn-129"
        P = [[1.0, -.95, .121], [1.07, -.95, .121], [1.07, -.50, .121], [2.235, -.50, .121], [2.235, -.275, .121], [2.235, -.275, .02]] if s < 0 else [[1.55, -.95, .20], [1.55, -.60, .20], [2.42, -.60, .20], [2.42, -.60, -.58], [2.42, -.46, -.58], [xmf, -.46, -.58], [xmf, ym, -.58], [xmf, ym, -.48]]
        k = 2 if s < 0 else 1; y0, z0 = P[k][1:]; a, b = [1.84, y0, z0], [2.06, y0, z0]
        tube(f"{half} drive 1", part2, P[:k + 1] + [a], .0127, "teal"); tube(f"{half} drive hose", part2, [a, b], .0135, "dark"); tube(f"{half} drive 2", part2, [b] + P[k + 1:], .0127, "teal"); cyl(f"{half} jet body", part2, [xmf, ym, .02 if s < 0 else -.48], [xmf, ym, -.24 if s < 0 else -.22], .031, "alu", f"{half} "); cyl(f"{half} jet tail", part2, [xmf, ym, -.24 if s < 0 else -.22], [xmf, ym, -.355 if s < 0 else -.105], .022, "alu", f"{half} "); cyl(f"{half} jet link", part2, [xmf, ym, -.17 if s < 0 else -.29], [xmb, ym, -.17 if s < 0 else -.29], .0143, "blue", f"{half} ")
        va, vb, sa, sb = ([2.235, -.435, .121], [2.235, -.345, .121], [1.38, -.50, .121], [1.52, -.50, .121]) if s < 0 else ([2.42, -.60, -.25], [2.42, -.60, -.16], [2.42, -.60, -.05], [2.42, -.60, .09]); cyl(f"{half} valve", part2, va, vb, .028, "orange", f"{half} "); cyl(f"{half} strainer", part2, sa, sb, .028, "steel", f"{half} ")
        W.append(dict(id=f"jet {half}", part=part2, x=xmf, y=ym, z0=.02 if s < 0 else -.48, z1=-.36 if s < 0 else -.10, to=xmb))
    hold("drives plate", [2.194, -.614, .106], [2.206, -.150, .480], "FLR"); hold("B drive hanger", [2.400, -.614, -.506], [2.440, -.150, -.494], "FLR"); hold("B drive hanger 2", [2.674, -.474, -.594], [2.686, -.150, -.490], "FLR")
    for e in (-1, 1):   # the two racks at the far end
        ls = [l for l in lamps if l["turn"] and e * l["lo"][0] > 0]; part = "CW-Gn-17"; n = f"B riser {'right' if e > 0 else 'left'} far rack"; M = lambda a, y, d, e=e: [e * (2.587 + d), y, a]; zf = 7.450; xf, xb = 2.587 + .125, 2.587 + .0895; zc, zb = 6.203 + ZF, 6.203 + ZR
        tube(n + " feed", part, [[e * xf, YF, zc], [e * xf, -.245, zc], [e * xf, -.245, zf], [e * xf, 2.240, zf]], RS); tube(n + " back", part, [[e * xb, YR, zb], [e * xb, -.290, zb], [e * xb, -.290, zf], [e * xb, 2.240, zf]], RS, "blue")
        for l in ls: l["ac"] = 7.221; sv = rr; arms(f"{n} {l['y']:.1f}", part, l, M, zf, zf, True, .125, .0885)
        valve(n + " feed valve", part, e * xf, .72, zf, RS, 0, -1); valve(n + " back valve", part, e * xb, .63, zf, RS, 0, -1); cyl(n + " vent", part, [e * xf, 2.240, zf], [e * xf, 2.270, zf], .008, "steel", n)
        for y in (.42, .96, 1.62, 2.225): hold(f"{n} {y}", [e * 2.600, y - .006, zf - .018], [e * (xf + RS + .006), y + .006, 7.520], "RK-Gn")
    for e, xa in ((1, 1.45), (-1, -1.02)):   # cold walls of the two cabinets
        nm = "right" if e > 0 else "left"; tube(f"A cabinet {nm} feed", "CW-Gn-15", [[xa, YF, -6.203 - ZF], [xa, UF, -6.203 - ZF], [xa, UF, -7.45], [xa, .04, -7.45]], RS); tube(f"A cabinet {nm} back", "CW-Gn-15", [[xa + .06, YR, -6.2545], [xa + .06, UR, -6.2545], [xa + .06, UR, -7.45], [xa + .06, .04, -7.45]], RS, "blue")
    return dict(room=g, tubes=T, holds=H, joints=J, jets=W, blocks=B, parts=K)
if __name__ == "__main__":
    for g in ("G1", "G2", "G3", "G4"): d = room(g); json.dump(d, open(f"lay_{g}.json", "w")); print(g, len(d["tubes"]), "pipes", len(d["holds"]), "clamps", len(d["joints"]), "joints")
