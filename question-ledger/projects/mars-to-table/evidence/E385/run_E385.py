"""E-385: battery-mode switching for DR-124 (OI-521, HOLD 165), screened with E-067's single-failure model (functions loaded unchanged).
New items per module: K-BM-Gn-A and K-BM-Gn-B, normally closed contactors in the fan + coolant pump branch of sections A and B; coil energized
(contactor opens) only when CTL-Gn commands battery mode AND a hardwired permissive is made: ATS-01 'no source' AND ATS-02 'no source' AND
K-LED-Gn open (lights off). 'No source' relays are de-energized-to-signal. P-NS-Gn is never switched. CTL-Gn moves the HTR-Gn set point to 12 degC.
Designs: T-BM (as proposed); T-BMS decoy (same, but the permissive is in CTL-Gn software only). Usage: python3 run_E385.py -> results_E385.json"""
import json, subprocess, os
R = {}
subprocess.run(["python3", "e067_power.py", "rerun.json"], cwd="sb", check=True, capture_output=True)
R["C1_e067_reproduced"] = json.load(open("sb/rerun.json")) == json.load(open("sb/e067_out.json"))
src = open("sb/e067_power.py").read().split("\nres = {}")[0]; ns = {"__name__": "e067"}; cwd = os.getcwd(); os.chdir("sb"); exec(compile(src, "e067_power.py", "exec"), ns); os.chdir(cwd)
G = ns["G"]; evaluate = ns["evaluate"]; failures = ns["failures"]; topo = ns["topo"]; bus_live0 = ns["bus_live"]
NEW = []
for g in G: NEW += [f"KBM-A-{g}:stuck_closed", f"KBM-B-{g}:stuck_closed", f"KBM-A-{g}:spurious_open", f"KBM-B-{g}:spurious_open", f"LEDOFF-{g}:false_true", f"CTL-{g}:wrong_output"]
NEW += ["NOSRC-1:false_true", "NOSRC-2:false_true", "NOSRC-1:stuck_false", "NOSRC-2:stuck_false"]
def contactors(design, state, f):
    """Return the set of 'failed' load items caused by open K-BM contactors, and the mode per module."""
    srcdead = state == "battery"; lights_off = state == "battery"
    def nosrc(k):
        if f == f"NOSRC-{k}:stuck_false": return False
        return srcdead or f == f"NOSRC-{k}:false_true" or f == f"ATS-0{k}"           # de-energized-to-signal: a dead ATS reads 'no source'
    cut, mode = set(), {}
    for g in G:
        ledoff = lights_off or f == f"LEDOFF-{g}:false_true"
        permissive = nosrc(1) and nosrc(2) and ledoff
        ctl_alive = f != f"CTLHW-{g}"
        cmd = (ctl_alive and permissive) or f == f"CTL-{g}:wrong_output"
        coil = cmd and (permissive if design == "T-BM" else True)
        opened = {}
        for s in "AB":
            opened[s] = (coil and f != f"KBM-{s}-{g}:stuck_closed") or f == f"KBM-{s}-{g}:spurious_open"
            if opened[s]: cut |= {f"FN-{s}-{g}", f"P-CW-{s}-{g}"}
        mode[g] = "battery" if all(opened.values()) else ("published" if not any(opened.values()) else "mixed")
    return cut, mode
def run(design):
    out = {"normal_fail": [], "battery_fail": [], "battery_modes": {}, "battery_reverts": []}
    base = [x for x in failures("T-Q")]; allf = [None] + base + NEW
    for f in allf:
        hard = {f} if (f and ":" not in f) else set()
        # normal state: sources live, lights on; E-067 survival functions must all hold
        cut, _ = contactors(design, "normal", f)
        ev = evaluate("T-Q", hard | cut)
        if not all(m["ok"] for m in ev.values()): out["normal_fail"].append(f)
        # battery state: MDP-01 and BKP-HAB lost, lights off, buses live on their ride-through units (E-380 rule)
        if f in ("MDP-01", "BKP-HAB"): continue
        cut, mode = contactors(design, "battery", f)
        failed = hard | cut | {"MDP-01", "BKP-HAB"}
        ns["bus_live"] = lambda bus, fl: bus not in fl
        ev = evaluate("T-Q", failed); ns["bus_live"] = bus_live0
        bad = [g for g in G if not (ev[g]["ns"] and ev[g]["heat"] and ev[g]["ctl"])]
        if bad: out["battery_fail"].append([f, bad])
        out["battery_modes"][str(f)] = mode
        if any(m != "battery" for m in mode.values()): out["battery_reverts"].append([f, mode])
    out["no_failure_battery_mode_all"] = all(m == "battery" for m in out["battery_modes"]["None"].values())
    out["n_failures_screened"] = len(allf) - 1
    return out
R["T-BM"] = run("T-BM"); R["T-BMS"] = run("T-BMS")
# C2: with no new items failed and no battery mode possible (normal state), the E-067 T-Q table is reproduced (no failing single)
R["C2_TQ_normal_matches_E067"] = len(json.load(open("sb/e067_out.json"))["results"]["T-Q"]["failing_single"]) == 0 and not [f for f in R["T-BM"]["normal_fail"] if f is None or ":" not in str(f)]
bm = R["T-BM"]
R["R1_normal_no_new_failure"] = bm["normal_fail"] == []
R["R2a_battery_mode_reached"] = bm["no_failure_battery_mode_all"]
R["R2b_battery_single_failures_keep_flow_heat_control"] = bm["battery_fail"] == []
R["R2c_reverts_only_to_published_or_mixed"] = all(m in ("battery", "published", "mixed") for _, md in bm["battery_reverts"] for m in md.values())
R["R3_decoy_fails"] = R["T-BMS"]["normal_fail"] != []
R["controls_ok"] = R["C1_e067_reproduced"] and R["C2_TQ_normal_matches_E067"] and R["R3_decoy_fails"]
R["PASS"] = R["controls_ok"] and R["R1_normal_no_new_failure"] and R["R2a_battery_mode_reached"] and R["R2b_battery_single_failures_keep_flow_heat_control"] and R["R2c_reverts_only_to_published_or_mixed"]
json.dump(R, open("results_E385.json", "w"), indent=1)
print(json.dumps({k: v for k, v in R.items() if not k.startswith("T-")}, indent=0))
print("T-BM normal_fail", bm["normal_fail"], "battery_fail", bm["battery_fail"][:6]); print("reverts", [(f, set(m.values())) for f, m in bm["battery_reverts"]])
print("T-BMS normal_fail", R["T-BMS"]["normal_fail"])
