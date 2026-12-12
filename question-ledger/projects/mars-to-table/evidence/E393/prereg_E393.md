# E-393 preregistration: Rev FG, DR-128 drawn on D-202 (Earth standby generator)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Decision DR-128 (Christopher, 18:25): "A 100 kW generator with soft starters on the chiller compressors. Diesel for 48 hours."

## What changes
- D-202: HOLD 84 ("Earth standby generator rating, fuel and run time", OI-200) is shown resolved, keeping its number. The note cites DR-128 and E-392.
- D-202: GEN-E-01 is labelled "standby generator, 100 kW diesel".
- D-202 table gains three rows:
  - "Standby generator, diesel (kW)": 100 (DR-128);
  - "Fuel store for 48 h at worst survival load (L)": 935 (E-392);
  - "Standby chiller compressors": soft start (DR-128).
- Revision history entry FG. The checker value registry gains 935 L (src E-392).

## Pass rules (fixed before the build)
1. Control rebuild of draw_ff.py equals published Rev FF.
2. Rev FG differs from FF only on D-202, the hold registers (D-003 and D-005, where HOLD 84 shows resolved) and the revision records (D-001, D-006).
3. Checker D1 to D20 all 0.
4. HOLD 84 shows resolved on D-202's hold list and the register.
5. Answers not carried forward are re-recorded and pass a two-reviewer blind review with the decoy caught. Disagreements go to the reopen queue and are reported.

## Not part of this experiment
The home page gains an "inspiration" section, a site change requested by Christopher. It is reported in the E-393 report under its own heading.
