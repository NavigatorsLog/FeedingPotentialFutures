"""POST HOC (after results, not preregistered): largest remaining lines after automation, central case."""
import json, sys, runpy, io, contextlib
sys.argv = ["x", "/tmp/_e408.json"]
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("run_E408.py")
a = g["auto"]["central"]; tot = sum(a.values())
top = sorted(((k, round(v, 2)) for k, v in a.items()), key=lambda x: -x[1])[:10]
out = dict(note="POST HOC, not preregistered", total=round(tot, 1), top10=top, maint_share=round(sum(v for k, v in a.items() if k.startswith("maint:")) / tot, 3))
json.dump(out, open("posthoc_lines_E408.json", "w"), indent=1); print(json.dumps(out))
