# E-344 report: the HOLD 155 chain on the bigger crop plan

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **I reran the rest of HOLD 155 on the bigger crop plan.** That covers the room equipment loads, the diode ORs, the panel converters, the G1 and G2 heater feeders and the ride-through batteries. Each script first reproduced its own published result.
- **Every part except the ride-through batteries passes, and Rev EO draws it.**
  - The equipment loads grow 3 to 8% (more lit area, more transpiration).
  - G1 and G2 still need their raised heater sections (24.9 kW).
  - The diode ORs rise to 207, 208, 371 and 398 A.
  - The heater feeders keep their cable and breaker.
- **The ride-through battery is held: it now runs its cells harder than its own rule allows.** At the larger essential bus (156.4 kW), each of the 9 strings carries 92.4% of the cell rating, against a 90% margin; it was 88.3%. That needs your decision (OI-446).
- **Margins are shrinking.** A direct-on-line motor start, which used to fit, would now trip the bus relay overload. The soft-start design still passes.

## Instrument and controls
- **Scripts:** E-178, E-179, E-180, E-154 and E-161 ran byte for byte, with only their inputs swapped.
- **Input mappings:** fixed in the preregistration. Each was tested by rebuilding the earlier plan's frozen inputs from the earlier plan's results.

| Control | Result |
|---|---|
| R: each script reproduces its published result (5) | 5 PASS |
| M: E-178 inputs from E-049 and E-062 | PASS |
| M: E-180 inputs from E-178 | PASS |
| M decoy: all motors as section motors | FAILS, as required |
| M: E-179 inputs from E-178 and E-150 | **FAIL** on the commons feeder (17.51 vs the frozen 15.2 kW); amendment 1 maps it to E-150's value, then PASS |
| DR-69 table rows rebuilt by rule (post hoc, written before seeing output) | exact on the earlier plan |
| DR-69 raised feeders rebuilt with E-151 | **FAIL** on G2 by rounding (DR-69 used 13.8 and 19.1 m; E-151 gives 13.83 and 19.05 m; 0.1 kg, 0.002 points of voltage drop, same size and breaker); E-151 lengths used |

## Results on the bigger crop plan
| Item | Earlier plan | Bigger plan | Check |
|---|---|---|---|
| Room running loads G1 to G4 (kW) | 15.08, 14.40, 23.35, 22.83 | 15.59, 14.84, 24.75, 24.77 | E-178 checks pass |
| Soft-start drive (kW) | 97.9 | 103.4 | pass |
| Direct-on-line start decoy | 1,412 A (fit under 1,440 A) | 1,490 A (does not fit) | the decoy now fails, as a decoy should |
| Section converters, total (kW) | 488.5 | 513.2 | only arrangement B passes, as before |
| G1, G2 freeze-case sections (kW) | 24.53, 24.52 | 24.90, 24.88 | raised, as DR-69 |
| Diode ORs G1 to G4 (A) | 205, 207, 350, 377 | 207, 208, 371, 398 | |
| G1, G2 heater feeders | 161 A, 250 A, 500 kcmil | 164 A, 250 A, 500 kcmil | pass |
| As-drawn worst voltage-drop path | 1.94% | 1.83% | pass |
| Ride-through, 9 strings, 3.0 V | 116.6 A, 88.3% | 121.9 A, 92.4% | **FAIL (90% margin), held** |
| Ride-through, 9 strings, 2.9 V cold | 120.6 A, 91.4% | 126.2 A, 95.6% | fail (it already failed on the earlier plan) |

**Sensitivity:** E-179 with E-177's commons feeder (17.59 kW) instead of E-150's. Its own C1 control fails, because that control compares against E-150's converter value, and the converter total rises 2.3 kW (4 kg). It is reported, not used.

## The ride-through decision (OI-446)
| Option | Cell current | Cost |
|---|---|---|
| A: keep 9 strings | 92 to 96% of the continuous rating (under the 2C limit, over the 90% margin) | none |
| B: 10 strings | 83 to 86% | about +0.35 t for two units; the DR-63 bay (sized for 9) needs a recheck |
| C: keep the bus at or below 152.4 kW before shedding | 90% | shed about 4 kW sooner; changes the D-210 shed list |

These figures come from E-161's own current formula, which reproduces the run (121.9 A). I'd lean toward B [CL]: it restores the margin the design was chosen on, for the mass of one string per bus. A trades margin for mass, and C changes the shed list.

## Drawings: Rev EO
- **D-205:** panel converter table, diode ORs, G1 and G2 heater feeders, as-drawn runs and the note.
- **D-005:** HOLD 155 narrowed.
- **D-001, D-006:** revision entries.
- **Checks:** D1 to D20 PASS, frame 0, other sheets unchanged.
- **Stricter source check:** 19 numbers, 0 fails. The decoy (399 A) is rejected. The scripted decoy swap did not apply the first time, so I ran it directly (disclosed).

## Kept as they were, named
- The freeze-hold heat (E-069 room geometry).
- The survival loads (C-253).
- The plant one-out capacity and relay limits.
- The cell data.
- The electrical mass roll-up (DR-69 converter and cable masses).
- The ride-through strings, until you decide OI-446.

**HOLD 155** stays open, narrowed to the ride-through decision and the mass roll-up.

## Ledger
- All 3,155 answers carried forward. None cites anything E-344 changed.
- Because carry-forward only follows citations, I also searched the 27 answers that discuss the ride-through, diode ORs or DR-69. None claims the 90% current margin holds. The Yes answers say the ride-through is documented, quantified, or sized at end of life and checked cold, and E-161's energy check is unchanged on the bigger plan. None changed.

## Maturity
One look (maturity 1). These are desk results.
