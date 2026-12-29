"""E-485 gate A1: compare the rebuilt scripts with the stored bigger-plan results (the building leg)."""
import json, sys, math
import rebuilt as B
P = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/"; J = lambda f: json.load(open(P + f))
def diff(a, b, path="", tol=1e-9, out=None):
    """every value in the rebuilt result a must be in the stored result b and equal."""
    out = [] if out is None else out
    if isinstance(a, dict):
        for k in a:
            if not isinstance(b, dict) or str(k) not in {str(x) for x in b}: out.append((f"{path}.{k}", "not stored", None)); continue
            diff(a[k], b[k] if k in b else b[str(k)], f"{path}.{k}", tol, out)
    elif isinstance(a, list):
        if len(a) != len(b): out.append((path, a, b))
        else: [diff(x, y, f"{path}[{i}]", tol, out) for i, (x, y) in enumerate(zip(a, b))]
    elif isinstance(a, bool) or isinstance(b, bool) or isinstance(a, str) or a is None:
        if a != b: out.append((path, a, b))
    elif not (math.isclose(a, b, rel_tol=tol, abs_tol=1e-9)): out.append((path, a, b))
    return out
def count(a): return sum(count(v) for v in (a.values() if isinstance(a, dict) else a)) if isinstance(a, (dict, list)) else 1
def legs(sel=None):
    A = J("E340/e062_out_P10.json")["partA"]["modules"]; PK = J("E340/peaks_P10.json")["peaks"]; al = J("E340/inputs_al160_reconstructed.json"); r151 = J("E344/asdrawn_C_P10_E344.json")["options"]["C_as_drawn"]; i151 = J("E344/e151_inputs_P10_E344.json"); com = J("E340/E049_results_P10.json")["rules"]["R3"]["commons_kW"]
    L = {k: v["L_m"] for k, v in r151["runs"].items()}; x = B.e151_runs(i151, L)
    yield "E-195", B.e195(J("E366/run_P10/inputs_frozen.json")), J("E366/run_P10/results_E195_P10.json")
    yield "E-178", B.e178(J("E344/inputs_E178_P10.json")), J("E344/results_E178_P10.json")
    yield "E-188", B.e188(J("E374/p10/E188/inputs_frozen.json")), J("E374/p10/E188/results_E188.json")
    f = {g: J("E374/p10/E188/results_E188.json")["options"]["B"]["rooms"][g]["fan_kW_each"] for g in B.G}
    yield "E-188 knock-on", B.e178(J("E344/inputs_E178_P10.json"), f), J("E374/p10/E188/knockon_results.json")
    yield "E-179", B.e179(J("E344/inputs_E179_P10.json")), J("E344/results_E179_P10.json")
    yield "E-180", B.e180(J("E344/inputs_E180_P10.json")), J("E344/results_E180_P10.json")
    yield "E-150", B.e150(al, {g: PK[g]["peak_light"] for g in B.G}, {g: A[g]["nonlight_design"] for g in B.G}, com)[0], J("E340/results_E150_P10_al.json")
    yield "E-151", dict(runs=x["runs"], R1=dict(pass_=x["runs_pass"], worst_path=x["worst_path"]), R4_kg=x["kg"]), r151
    yield "E-161", B.e161(J("E344/inputs_E161_P10.json")), J("E344/results_E161_P10.json")
    yield "E-166", B.e166(J("E374/p10/E166/inputs_frozen.json"), r151["runs"]), J("E374/p10/E166/results_E166.json")
    yield "E-205", B.e205(J("E340/e205_inputs_P10.json")), J("E340/results_E205_P10.json")
    yield "E-141", B.e141(J("E369/sb_P10/E141/inputs_frozen.json"), {m["name"]: m["crops"] for m in J("E340/E049_results_P10.json")["rules"]["R2"]["modules"]}), J("E369/sb_P10/E141/results_E141.json")
if __name__ == "__main__":
    for n, a, b in legs():
        d = diff(a, b); print(f"{n}: {count(a)} values, {len(d)} differ"); [print("   ", *x) for x in d[:12]]
