"""E-333: derive D-400's vessel-shape cost block from the vessel sizes, so it cannot fall behind them again (E-332 F1).
Usage: python3 derive_volume.py <sizing.json>   prints the derived block; the formulas are the ones the existing block implies:
vessel_total = 4 growth + commons + spine volumes; vessel charge at 13.4 kg/m3 (DR-44); added = vessel charge - baseline volume charge (E-034, unchanged);
added with tier = added + 4-room tier mass (DR-46); share of the 117.12 t baseline; total = baseline + added with tier; ratio and extra against the E-049 box layout."""
import json, sys
S = json.load(open(sys.argv[1])); V = S["volume"]
g, c, sp = S["growth"]["vol"], S["commons"]["vol"], S["spine"]["vol"]
tier = S["tier"].get("tier_t_4rooms", V["tier_t"])
tot = 4 * g + c + sp; charge = tot * 13.4 / 1000; added = charge - V["baseline_volume_charge_t"]; base = 117.12
out = dict(V, vessel_total_m3=tot, ratio=tot / V["e049_layout_m3"], extra_m3=tot - V["e049_layout_m3"], extra_esm_t=(tot - V["e049_layout_m3"]) * 9.16 / 1000,
           extra_pct_of_117t=(tot - V["e049_layout_m3"]) * 9.16 / 1000 / base * 100, vessel_charge_t_dr44=charge, added_t_dr44=added,
           added_pct_dr44=(added + tier) / base * 100, total_esm_t_dr44=base + added + tier, tier_t=tier)
print(json.dumps(out, indent=1))
