"""POST HOC (after results, not preregistered): credit the design's existing harvest cell (variant L, E-132/E-369: harvest,
tuber, wheat and tray-washing work at stations, and reseeding (D-410 note: the gantry carries each tray to its station, to the wash, to reseeding and back); robot watching and upkeep 0.75 h per room per day) instead of EDEN hand times."""
import json, sys, runpy, io, contextlib
sys.argv = ["x", "/tmp/_e408.json"]
with contextlib.redirect_stdout(io.StringIO()): g = runpy.run_path("run_E408.py")
out = {"note": "POST HOC, not preregistered; E-132 robot watching 0.75 h/room/day is itself an assumption there"}
for n in ("low", "central", "high"):
    base = g["base"][n][0]; auto = g["auto"][n]
    cell = {k: v for k, v in base.items() if k.endswith((":harvest", ":inedible", ":sow"))}
    watch = 0.75 * 4 * 7
    manual_left = sum(v for k, v in auto.items() if k not in cell)
    out[n] = dict(cell_takes_h=round(sum(cell.values()), 1), left_after_A1_A2_h=round(manual_left, 1), robot_watch_h=watch,
                  total_h=round(manual_left + watch, 1))
json.dump(out, open("posthoc_cell_E408.json", "w"), indent=1); print(json.dumps(out))
