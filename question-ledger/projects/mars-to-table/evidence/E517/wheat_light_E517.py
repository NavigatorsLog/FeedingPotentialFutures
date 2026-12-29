"""E-517 A1, fix 2: BioSim's wheat model written out, run hour by hour over the crop. AI safety gate not yet passed; human review required (DR-25)."""
import json, math
CC = {0: 95488., 1: 1068.6, 6: 15.977, 10: .3419, 11: .00019733, 15: -.00019076}; CQ = {6: .044793, 7: .000051583, 8: -.000000020724, 11: -.0000051946, 17: -.0000000000049303, 18: .0000000000000022255}
def terms(p, c): return [1/p/c, 1/p, c/p, c*c/p, c**3/p, 1/c, 1, c, c*c, c**3, p/c, p, p*c, p*c*c, p*c**3, p*p/c, p*p, p*p*c, p*p*c*c, p*p*c**3, p**3/c, p**3, p**3*c, p**3*c*c, p**3*c**3]
poly = lambda k, p, c: sum(v * terms(p, c)[i] for i, v in k.items())
def crop(ppf, co2=1200., T=23., RH=.70, P=56.5, H=20., tQ=33, tE=34, tM=62, CUE=.64, BCF=.42, OPF=1.07, QMIN=.01, XF=1.0):
    tA = poly(CC, ppf, co2); qm = poly(CQ, ppf, co2); A = 0.; C = O = W = E = 0.; vpd = .611 * math.exp(17.4 * T / (T + 239)) * (1 - RH)
    for h in range(tM * 24):
        d = h / 24; A = min(.93, A + .93 / tA / 24) if d < tA else .93; q = qm if d < tQ else max(0, qm - (qm - QMIN) * (d - tQ) / (tM - tQ))
        dcg = .0036 * H * CUE * A * q * ppf; pn = ((24 - H) / 24 + H * CUE / 24) * A * q * ppf; gs = .1389 + 15.32 * RH * pn / co2; gc = 5.5 * gs / (gs + 5.5)
        W += 3600 * H * 18.015 / 998.23 * gc * vpd / P / 24; C += dcg / 24; O += OPF * dcg * 32 / 24; E += XF * dcg * 12.011 / BCF / 24 if d >= tE else 0
    return dict(tA_d=tA, cqy_max=qm, o2_g_m2_d=O / tM, co2_g_m2_d=C * 44.01 / tM, water_kg_m2_d=W / tM, total_dry_g_m2_d=C * 12.011 / BCF / tM, edible_dry_g_m2_d=E / tM)
if __name__ == "__main__":
    n = 1597.22; b = crop(n); u = crop(1.1 * n); r = {k: u[k] / b[k] for k in b}; out = dict(nominal=b, plus10=u, ratio=r)
    out["F2_control"] = dict(model=b["o2_g_m2_d"], ours=56.0, off=b["o2_g_m2_d"] / 56 - 1, pass_=abs(b["o2_g_m2_d"] / 56 - 1) <= .15); out["F3"] = dict(harvest_gain=r["edible_dry_g_m2_d"] - 1, pass_=r["edible_dry_g_m2_d"] <= 1.1)
    out["spread"] = {f"co2 {c}, {P} kPa, RH {rh}": {k: round(crop(1.1 * n, c, 23., rh, P)[k] / crop(n, c, 23., rh, P)[k], 4) for k in ("o2_g_m2_d", "water_kg_m2_d", "edible_dry_g_m2_d")} for c in (1000., 1200., 1300.) for P in (56.5, 101.3) for rh in (.7,)}
    out["half and double check"] = {str(f): round(crop(f * n)["edible_dry_g_m2_d"] / b["edible_dry_g_m2_d"], 3) for f in (.5, .75, .9, 1.1, 1.25)}
    json.dump(out, open("wheat_light_E517.json", "w"), indent=1); print(json.dumps(out, indent=1))
