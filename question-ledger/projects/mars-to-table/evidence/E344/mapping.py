"""E-344 mappings (fixed in prereg_E344.md): build each study's inputs from upstream results. Applied to the earlier plan they must
reproduce the frozen inputs (M controls); applied to the bigger plan they give the E-344 runs."""
import copy
G = ("G1", "G2", "G3", "G4")
def e178_inputs(base, e049, e062):
    I = copy.deepcopy(base); M = {m["name"]: m for m in e049["rules"]["R2"]["modules"]}; A = e062["partA"]["modules"]
    for g in G:
        I["modules"][g]["lit_area_m2"] = M[g]["lit_area_m2"]; I["modules"][g]["transp_kg_d"] = M[g]["transp_kg_d"]; I["modules"][g]["nonlight_design_kW"] = A[g]["nonlight_design"]
    return I
def eq(e178, g): return e178["equipment"][g]
def motor(e, g, tag): return next(v for k, v in e["motors_kW"].items() if k.startswith(tag))
def e179_inputs(base, e178, allow, e150, e177c1):
    I = copy.deepcopy(base)
    for g in G:
        e = eq(e178, g); I["running_kW"][g] = e["running_kW"]
        I["dor_loads_bottom_up_kW"][g] = round(e["steady_kW"][f"CTL-{g}"] + e["heaters_kW"][f"HTR-{g}"] + e["heaters_kW"][f"HTT-{g}"] + e["motors_kW"][f"P-CD-{g}"] + e["motors_kW"][f"P-DOS-{g}"], 2)
        I["allowance_kW"][g] = allow[g]
    F = {f["feeder"].split()[0]: f["kW"] for f in e150["feeders"]}
    for k in I["feeder_kW"]: I["feeder_kW"][k] = F[k] if (k != "E-C1-01" or e177c1 is None) else e177c1   # amendment 1: pass e177c1=None to use E-150's commons feeder
    I["panel_converter_kW"] = dict(e150["converters_kW"])
    return I
def e180_inputs(base, e178, allow, e150, e179, section_motors="one_of_each"):
    I = copy.deepcopy(base); F = {f["feeder"].split()[0]: f["kW"] for f in e150["feeders"]}
    for g in G:
        e = eq(e178, g); htr = e["heaters_kW"][f"HTR-{g}"]
        I["reheat_kW"][g] = htr; I["uvc_kW"][g] = e["steady_kW"][f"UVC-{g}"]; I["other_running_kW"][g] = round(e["running_kW"] - htr, 2)
        if section_motors == "one_of_each":
            I["section_motors_kW"][g] = round(e["motors_kW"][f"FN-{g}-A"] + e["motors_kW"][f"P-NS-{g}-A"] + e["motors_kW"][f"P-CW-{g}-A"] + e["motors_kW"][f"CF-{g} group"], 2)
        else:   # decoy: every motor in the room
            I["section_motors_kW"][g] = round(sum(e["motors_kW"].values()), 2)
        I["dor_other_kW"][g] = round(e["steady_kW"][f"CTL-{g}"] + e["heaters_kW"][f"HTT-{g}"] + e["motors_kW"][f"P-CD-{g}"] + e["motors_kW"][f"P-DOS-{g}"], 2)
        I["allowance_kW"][g] = allow[g]; I["section_converter_kW"][g] = F[f"E-{g}-02"]
        I["dor_rating_A_E179"][g] = e179_dor_A(e179, g)
    I["E178_K3_kW"] = e178["K3"]["drive"]["kW"]; I["E178_reheat_total_kW"] = round(sum(eq(e178, g)["heaters_kW"][f"HTR-{g}"] for g in G), 2)
    return I
def e179_dor_A(e179, g):
    for path in (("S3_B", g, "device_rating_A"),):
        d = e179
        try:
            for p in path: d = d[p]
            return d
        except (KeyError, TypeError): pass
    raise KeyError(f"diode OR rating for {g} not found in E-179 result")
def close(a, b, tol=0.01):
    if isinstance(a, dict) and isinstance(b, dict): return set(a) == set(b) and all(close(a[k], b[k], tol) for k in a)
    if isinstance(a, (int, float)) and isinstance(b, (int, float)) and not isinstance(a, bool): return abs(a - b) <= tol
    return a == b
def diff(a, b, tol=0.01, path=""):
    out = []
    if isinstance(a, dict) and isinstance(b, dict):
        for k in set(a) | set(b): out += diff(a.get(k), b.get(k), tol, f"{path}.{k}")
    elif not close(a, b, tol): out.append((path, a, b))
    return out
