# E-394 preregistration: Earth twin ac-to-dc conversion, sized and drawn (OI-527)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Decision DR-129 (Christopher, 18:53): "Draw the Earth power converters (OI-527)."

## Design to be drawn on D-202 [CL]
- **Normal path:** UTIL-E-01 to SWB-E-01 (ac service switchboard), then PCS-E-01 to MDP-01 (D-200).
  - PCS-E-01 is a rectifier station with four 100 kW channels converting to 160 V dc, like D-204's station.
  - SWB-E-01 also feeds the chillers (D-409) at ac.
- **Standby path:** ATS-E-01 selects SWB-E-01 (normal) or GEN-E-01 (standby) and feeds a standby ac panel, PNL-E-SB.
  - PNL-E-SB feeds REC-E-SB, a standby rectifier with two 50 kW channels.
  - REC-E-SB feeds the backup inputs of ESB-01 and ESB-02 on D-210, taking BKP-HAB's place on Earth.
  - PNL-E-SB also feeds the standby chiller CH-E-01, with soft starters (DR-128).

## What we measure with
- E-339's connected design load: 288.4 kW at 160 V dc.
- E-136's rectifier efficiency: 97.5%.
- E-389's insulated survival cases, split into ac loads (chiller, dry-cooler fans, plant pumps) and dc loads (the rest).
- DR-128's 100 kW generator.

These are in inputs_E394.json and run_E394.py, hashed in FROZEN_E394.txt.

## Decision rules
- **R1:** PCS-E-01 with one channel out carries at least 288.4 kW.
- **R2:** one REC-E-SB channel carries the worst dc survival load.
- **R3:** the generator's worst running load, with the 97.5% rectifier, is at most 80% of 100 kW.
- **R4 (drawing):**
  - a control rebuild of draw_fg.py equals Rev FG;
  - Rev FH changes only D-202 and the revision records (D-001, D-006);
  - checker D1 to D20 all 0.
- **R5:** answers not carried forward are re-recorded and pass a two-reviewer blind review with the decoy caught. Disagreements go to the reopen queue.

## Controls
- **C1:** with E-392's 95% rectifier, the script reproduces E-392's 65.4 kW worst generator load.
- **C2:** the ac and dc split adds back to E-389's totals.

If R1 to R3 fail, the design changes and the failure is reported. Nothing is drawn until R1 to R3 pass.
