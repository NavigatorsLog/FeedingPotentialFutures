# E-443: UB-06 as base maintenance, and the collapse reserve both ways

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-166. Christopher, 2026-12-18 18:58: "water-treatment upkeep is life support systems, while its needed for crop care, it would be needed without crops as well. I think we would do best to present it with and without the collapse reserve."

**Instrument:** inputs_E443.json and run_E443.py, frozen in FROZEN_E443.txt. This is arithmetic on recorded values. Control: it reproduces E-428's old totals, 48.90 and 49.05. PASS.

## Plain-language summary
- **Water treatment is now counted as base life support, not crop care.** Plant care under the readings in force is 48.23 to 48.64 h a week, against a 47.4 h allowance, so it is still over by 0.83 to 1.24 h.
  - The low end applies if E-421's hours already held the water-treatment time, which now comes out.
  - Counted the other way, every shared item as crop care, it is 49.78 to 49.93 h.
- **The collapse reserve is now reported both ways, and whether to carry it is left open.**
  - For NASA's 4 crew: 0 t without it, 0.13 t with it. That is about 1.7% of the roughly 8 t a month NASA expects to deliver for 4 crew.
  - For our 15 crew: 0 t without it, 0.50 t with it.
- **The launch rule does not change:** no crew launches to a food system that isn't GREEN unless the reserve is aboard.

## Changes
- Upkeep boundary register v1.3: the UB-06 reading changes from crop care [CL] to base maintenance (DR-166). The other reading stays visible.
- New standing rule (DR-166): any crew logistics or mass result that the collapse reserve affects is shown with and without it.
- OI-550: both readings Claude had asked about (UB-06, UB-07) are now confirmed by Christopher. New boundary items go through the DR-156 rule.
