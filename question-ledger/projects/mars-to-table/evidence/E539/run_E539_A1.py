"""E-539, amendment A1: every electrical load once. python3 run_E539_A1.py DRAWINGS_DIR. AI safety gate not yet passed; human review required (DR-25)."""
import json, re, glob, sys, collections, math
I = json.load(open("inputs_E539.json")); O = {}
# ---- R1: every machine name on the sheets gets a class
def names(d):
    T = collections.defaultdict(set)
    for f in glob.glob(d + "/D-*.json"):
        for m in re.finditer(r"\b([A-Z]{1,5}\d?(?:-[A-Z0-9]{1,5})?-(?:G[n1-4]|C1|SP|EM|EB|CI|MA|M|HAB|EV|SYS[AB]?|PCS|LK|E|ESB|RT|GAL|HV|TM|NS|CW|CD|DOS)[A-Z0-9/-]*)\b", open(f).read()): T[re.sub(r"G[1-4]", "Gn", m[1])].add(f[-10:-5])
    return T
CLASS = [  # first match wins
 ("in the 288.4 total: rooms", r"^(LED2?-Gn|FN-Gn|P-(NS|CW|CD|DOS|TM)(-Gn.*)?$|HTR-Gn|HTT-Gn|CTL-Gn|DFR-Gn|WDT-Gn|FN-TC-Gn|AHU-Gn|UV-(TM|CD)-Gn|TC-Gn$|PNL-Gn|K-(LED2?|HTR|SHD|BM)-Gn)"),
 ("in the 288.4 total: commons", r"^(GAL-C1|BR-C1|TOX-C1|MUSH-C1|(CO|HOB|PL|VP|MX|BL|DH|HW|DW|SAN|PS|CS|HD|WT|HWS)-C1$|PC-C1-|INV-GAL-C1|PNL-GAL-C1|PM-GAL-C1|K-GAL-C1|CAT-C1|P-WW-C1|SCR-C1)"),
 ("listed beside the total", r"^(ML-C1|FN-C1-0[23]$|CTL-C1|HTR-EB|P-EM|GHR|WSH|RSD|TSD|PCK|CUT|BNC|TEL|VC-HV|VP-HV|CTL-HV|PNL-HV|SR-HV|ES-HV|LC-HV|VT-HV|STO2-HV|WT-HV|ZS[EG]-HV|HV-|EOT-)"),
 ("new: E-538", r"^(DC-C1|RS-C1|TH-C1|RR-C1|MAG-C1|FN-C1-0[45]$|CMP-CO2-MA)"),
 ("new: never in a total", r"^(FCU-C1|PNL-SYS|CTL-(SP|EM|PCS)|LK-C1|PR-C1$|NIT-C1|FN-DL-M|AT-DL|PDT-DL|P-W-RES)"),
 ("Earth twin only", r"-E(-|$)|^(ATS-E|SWB|PCS-E|REC-E|GEN|UTIL|PV-E|DCB|CH-E|VC-E|VP-E|AL-E|BLD|MSK|SD-E|PNL-E)"),
 ("power chain, its loss counted apart", r"^(FSP|PCS-M|REC-PCS|BUS-PCS|TX|CB|SA-PCS|RT-ESB|EN-RT|ESB|E-|R-MDP|IMD|AFD|GFP|ISO|PNL-C1|PNL-|K-|ATS|TB|EB)"),
 ("habitat's or outside", r"^(BASE|PWR-HAB|BKP-HAB|ECLSS|TCS-|SK-CO2|LP-M|ICE|RAD|CW-HAB|HAB|DL-M|XO)"),
 ("no power: safety gear, structure, vessels, pipes, hand tools", r"^(BFP|BIN|BNR|CMB|CYL|EFV|EIV|ESS|EN-C1|EV|FA|FER|FS|GR|HC|HP|HS|HFE|HX|IGN|KIT|LS|MS|MT|MVV|N2|NIT|OG|PBA|PCV|PDCV|PFE|PG|PLT|PL-OX|PR|QDM|RB|RK|RKU|RO|RP|RVT|RV|SBA|SOL|SP-TM|TE|TRAY|TRY|TS|TSL|V|VB|VO|VT|WDT|WIN|WM|TK|SHL|HT|DT|W|WW|WS|A|NS|CD|CO2|O2|FG|HW|CW|D|DX|F|FL|FLT|CP|CT|CV|CKV|HV|XV|XY|PSV|PRV|LCV|FCV|TCV|FPV|SV|DMP|BDD|BV|MPEV|AT|TT|PT|LT|FT|PDT|PI|TI|ZS|TSH|LSH|LSL|LSS|SE|AE|BND|DL|CAN|DB|DH|PE|QD|NRV|SG|EX|ERT|RL|FE|TP|SF|OH|IR|C|DR|OI|HOLD|G|L|M|X|XP|SR|ST|STR|T|UV|WC|SK|AL|IA|N)-|^(A|W|F|V|O2|E|C)[A-Z0-9]*-")]
def classify(T, skip=None):
    c = {}
    for t in T:
        c[t] = next((n for n, p in CLASS if re.search(p, t) and not (skip and re.search(skip, t))), None)
    return c
T = names(sys.argv[1]); C = classify(T); miss = sorted(t for t, v in C.items() if v is None)
dec = classify({**T}, skip=r"^FCU-C1"); O["R1"] = dict(names=len(T), by_class=dict(collections.Counter(C.values())), without=miss, decoy_caught=[t for t, v in dec.items() if v is None] != miss and "FCU-C1" in [t for t, v in dec.items() if v is None], loads={n: sorted(t for t, v in C.items() if v == n) for n, _ in CLASS[:5]})
# ---- the shedding sum of E-216
t = I["tier"]; var = t["lighting_kW"] + t["nonlight_kW"] - t["residual_kW"]
def light(k, always, commons): return max(0., min(1., (t["cap"] * t["one_unit_to_loads_kW"] * (4 - k) - commons - t["residual_kW"] - always) / var))
then = {b: sum(v for v in I["then_always_kW"][b].values()) for b in ("moon", "mars")}; H = I["harvest_kW"]
old = {b: dict(paused=[light(k, then[b], t["commons_then_kW"]) for k in range(5)], robots_low=[light(k, then[b] + H["low"], t["commons_then_kW"]) for k in range(5)], robots_high=[light(k, then[b] + H["high"], t["commons_then_kW"]) for k in range(5)]) for b in then}
m = old["moon"]; pr = I["printed"]; O["R2"] = dict(old=old, light_ok=max(abs(100 * m["paused"][1] - pr["one_out_paused"]), abs(100 * m["robots_low"][1] - pr["one_out_robots"][1]), abs(100 * m["robots_high"][1] - pr["one_out_robots"][0]), abs(100 * m["paused"][2] - pr["two_out"]), abs(100 * m["paused"][3] - pr["one_left"])) <= .1)
e = I["earth"]
COP, FAN = 2.74 * (1 - .03 * 2.7), .01994   # A1: E-488's own figures, not rounded
def twin(h): p = h / COP; c = h + p; return dict(heat=h, chiller=p, condenser=c, each=h / 2, fans=c * FAN, site=c + c * FAN)
x = twin(296.1); O["R2"]["earth"] = x; O["R2"]["earth_ok"] = all(abs(x[k] - e["printed"][k]) <= .1 for k in ("chiller", "condenser", "each", "site"))
# ---- new loads
N = I["new_always_kW"]; mo = I["moon_only_always_kW"]; fz = I["freezers"]
new = {b: [sum(v[i] for v in N.values()) + (sum(v[i] for v in mo.values()) if b == "moon" else 0) + t["commons_now_kW"] - t["commons_then_kW"] for i in (0, 1)] for b in then}
never = [sum(v[i] for k, v in N.items() if "E-538" not in v[2]) for i in (0, 1)]
def fkW(f): return fz["kW_each"] * math.ceil(fz["n"] * f - 1e-9)
def solve(k, a):   # freezers in step with the light
    f = light(k, a, t["commons_then_kW"])
    for _ in range(20): f = light(k, a + fkW(f), t["commons_then_kW"])
    return f
R = {}
for b in then:
    R[b] = {}
    for nm, h, i in (("paused_low", 0, 0), ("paused_high", 0, 1), ("robots_low", H["low"], 0), ("robots_high", H["high"], 1)):
        a = then[b] + new[b][i] + h; R[b][nm] = [round(light(k, a, t["commons_then_kW"]), 4) for k in range(5)]
        if b == "mars": R[b][nm + "_freezers_on"] = [round(solve(k, a), 4) for k in range(5)]
O["tiers"] = R; O["new_always_kW"] = new; O["never_counted_kW"] = never; O["points_per_kW"] = 100 / var
# ---- the food system total, every load once
A = {}
for b in then:
    base = t["lighting_kW"] + t["nonlight_kW"] + t["commons_now_kW"]; side = then[b] + I["then_shed_kW"]["grain mill and its dust fan"]
    lo, hi = (base + side + h + sum(v[i] for v in N.values()) + (sum(v[i] for v in mo.values()) if b == "moon" else 0) + sum(v for v in I["new_shed_kW"].values() if not isinstance(v, str)) + (fz["n"] * fz["kW_each"] if b == "mars" else 0) for i, h in ((0, H["low"]), (1, H["high"])))
    A[b] = dict(printed=base, listed_beside=side, average=[lo, hi])
O["total"] = A
# ---- R3 four reactors, worst hour
cap4 = 4 * t["one_unit_to_loads_kW"]; pk = {}
for b in then:
    w = max(I["hour_kW"]) + then[b] + I["then_shed_kW"]["grain mill and its dust fan"] + H["peak"] + I["new_peak_kW"]["always"] + I["new_peak_kW"]["shed"] + never[1] + (mo["dust lock fan"][1] if b == "moon" else fz["n"] * fz["kW_each"])
    wb = w - I["new_peak_kW"]["always"] - I["new_peak_kW"]["shed"] + sum(v[1] for k, v in N.items() if "E-538" in v[2]) + I["burst_over_share_kW"]
    pk[b] = dict(worst_hour=w, limit_95=.95 * cap4, ok_95=w <= .95 * cap4, with_burst=wb, limit_100=cap4, ok_100=wb <= cap4, dim_kW=max(0, w - .95 * cap4))
O["R3"] = pk
O["R4"] = dict(printed=pr["one_out_robots"], new={b: [100 * R[b]["robots_high"][1], 100 * R[b]["robots_low"][1]] for b in then}); O["R4"]["redraw"] = any(abs(v[0] - pr["one_out_robots"][0]) >= .5 or abs(v[1] - pr["one_out_robots"][1]) >= .5 for v in O["R4"]["new"].values())
# ---- R6 heat
h = I["heat"]; H6 = {}
for b in then:
    out = fz["n"] * fz["kW_each"] if b == "mars" else 0; inside = pk[b]["worst_hour"] - out; aw = [v - out for v in A[b]["average"]]
    rej = inside * (1 + h["loss_inside_base"]); st = pk[b]["worst_hour"] * (1 + h["loss_inside_base"]) * h["station_loss_per_bus_kW"]
    chg = [sum(v[i] for v in N.values()) + (mo["dust lock fan"][i] if b == "moon" else 0) + .04 for i in (0, 1)]
    H6[b] = dict(peak_inside=inside, peak_with_losses=rej, station=st, all=rej + st, average_inside=aw, radiator_m2=[rej * v / 316.7 for v in h["radiator_m2_at_316_7"]], radiator_with_station_m2=[(rej + st) * v / 316.7 for v in h["radiator_m2_at_316_7"]], printed=h["printed_peak_kW"], low_by=1 - h["printed_peak_kW"] / rej, new_heat_kW=chg, added_t=[c * h["t_per_kW"][b] for c in chg])
O["R6"] = H6
# ---- R7 breakers
M = I["main"]; kW = M["printed_kW"] + fz["n"] * fz["kW_each"] + never[1]; amp = kW * 1000 / M["volt"]; fa = fz["n"] * fz["kW_each"] * 1000 / fz["volt"]
O["R7"] = dict(main_kW=kW, main_A=amp, main_need_A=amp * M["factor"] / M["thin_air"], main_ok=amp * M["factor"] / M["thin_air"] <= M["breaker_A"], freezer_A=fa, freezer_need_A=fa * M["factor"] / M["thin_air"], freezer_ok=fa * M["factor"] / M["thin_air"] <= fz["breaker_A"], drop_pct={L: 100 * 2 * L * fz["ohm_per_m"] * fa / fz["volt"] for L in fz["route_m"]})
# ---- Earth
lo, hi = A["mars"]["average"]; O["earth"] = twin(hi - fz["n"] * fz["kW_each"] - I["then_always_kW"]["mars"]["battery bay heaters"])
json.dump(O, open("results_E539_A1.json", "w"), indent=1); json.dump({"P10": {"mars": {"paused": [dict(light=v) for v in R["mars"]["paused_high_freezers_on"]], "avg_high": [dict(light=v) for v in R["mars"]["robots_high_freezers_on"]]}, "moon": {"paused": [dict(light=v) for v in R["moon"]["paused_high"]], "avg_high": [dict(light=v) for v in R["moon"]["robots_high"]]}}}, open("tiers_E539_A1.json", "w"), indent=1)
if __name__ == "__main__": print(json.dumps({k: v for k, v in O.items() if k != "R1"}, indent=0)[:7000]); print(O["R1"]["names"], O["R1"]["by_class"], O["R1"]["without"], O["R1"]["decoy_caught"])
