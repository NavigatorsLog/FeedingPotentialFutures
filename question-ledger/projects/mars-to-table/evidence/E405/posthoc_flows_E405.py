"""E-405 POST HOC (written after the frozen run, not preregistered): exchange air a growth room needs at night for N crew,
design case otherwise unchanged. AI safety gate not yet passed; human review required (DR-25)."""
import json, importlib.util, sys
spec = importlib.util.spec_from_file_location("r", "run_E405.py"); sys.argv = ["x", "/tmp/_e405.json"]
import io, contextlib
with contextlib.redirect_stdout(io.StringIO()): r = importlib.util.module_from_spec(spec); spec.loader.exec_module(r)
out = {}
for g in ["G1", "G2", "G3", "G4"]:
    out[g] = {}
    for N in (2, 4, 6):
        Q = r.I["exchange_m3_h"][g]
        while r.nmax(g, Q=Q)["N_max"] < N and Q < 2000: Q += 5
        out[g][N] = Q
json.dump(out, open("posthoc_flows_E405.json", "w"), indent=1); print(json.dumps(out))
