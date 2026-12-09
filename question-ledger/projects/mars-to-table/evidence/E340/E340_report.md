# E-340 report: the power chain on the bigger crop plan (HOLD 151, HOLD 155, OI-263)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- I reran every script in the power chain, unchanged, on the bigger crop plan (DR-87). Each one first had to reproduce its own published result. All seven did.
- **Every feeder still passes its sizing rule.** Two feeders step up:
  - G4 normal: from a 600 A to a 700 A breaker, on 3 x 500 kcmil aluminium.
  - G3 essential A and B: from 500 A to 600 A breakers, on 3 x 350 kcmil.
- **The main board load rises from 337.0 to 354.7 kW** (2,333 A). The 4,000 A main breaker still holds.
- **The staggered light-schedule peak rises from 297.5 to 314.4 kW.** The all-lights-on peak rises from 316.8 to 334.4 kW.
- **One table now lists every power total side by side (OI-263, partly addressed).** Each row says what the total is and what it sizes.
- **Rev EM puts the new numbers on the power sheets.** D-100, D-200, D-205 and D-310's module table now use the bigger plan. HOLD 151 is resolved. HOLD 155 stays open for the parts not rerun.

## Instrument and controls
The original scripts were run byte for byte, with only their input files swapped. Every script and input file is hashed in FROZEN_HASHES_E340.txt.

| Step | Script | Control (original inputs) | Result |
|---|---|---|---|
| S1 room split | E-049 (guard lines removed, amendment 1) | identical except the script hash | pass |
| S2 room peaks | E-058 rule (s2_peaks.py) | peaks_e058.json within 3.6e-15 kW | pass |
| S3 allowance split | E-062 Part A | identical | pass |
| S4 light schedule | E-205 | identical | pass |
| S5 feeders, main bus | E-150 on rebuilt aluminium inputs (amendment 2) | identical to sens_al160.json | pass |
| S6 as-drawn layout | E-151 layout C | identical to asdrawn_C.json | pass |
| S7 commons feeders | E-177 | identical | pass |
| Decoy | S1 with every crop area doubled | must not pass quietly | pass: stops at E-049's volume check (off by 100%) |

**Deviations, disclosed:**
- The decoy ran after S2 to S7, not with S1.
- Copying the 8.9 GB drawing folder for a one-file swap nearly filled the disk. I stopped that run. S5 to S7 then ran in a small workspace holding only the script and the files it opens; the script hash was checked before each run.
- The aluminium inputs behind the drawn feeder schedule had never been saved, because E-150's sensitivity script rewrote its inputs in place. I rebuilt them from NEC Table 310.16 (resistivity 3.45e-8 ohm m [CL]). They reproduce the saved result exactly, and 3.44e-8 and 3.46e-8 both fail. Amendment 2 was frozen before the bigger-plan run.

## Results on the bigger crop plan
| Feeder | Load (kW) | Current (A) | Breaker (A) | Conductor | Passes |
|---|---|---|---|---|---|
| G1-01 normal | 28.5 | 188 | 300 | 2 x 4/0 | yes |
| G1-02/03 essential | 22.4 | 147 | 225 | 1 x 400 | yes |
| G2-01 normal | 26.7 | 176 | 250 | 1 x 500 | yes |
| G2-02/03 essential | 20.6 | 135 | 200 | 1 x 350 | yes |
| G3-01 normal | 63.1 | 415 | 600 | 3 x 350 | yes |
| G3-02/03 essential | 55.3 | 364 | 600 (was 500) | 3 x 350 (was 2 x 500) | yes |
| G4-01 normal | 64.8 | 426 | 700 (was 600) | 3 x 500 (was 3 x 350) | yes |
| G4-02/03 essential | 58.1 | 382 | 600 | 3 x 350 | yes |
| C1-01 commons (E-177) | 17.6 | 116 | 175 | 1 x 300 | yes |

- **Main board MDP-01:** 354.7 kW, 2,333 A, needs 3,292 A, 4,000 A breaker.
- **Panel converters:** G1 50.9, G2 47.2, G3 118.3, G4 122.9, C1 15.3 kW.
- **As-drawn layout (E-151 C):**
  - Worst voltage-drop path 1.94% (limit 3%).
  - No room lost on a single fault.
  - Aluminium mass 1,227.7 kg (was 1,176.7).
  - Cabinet-fit check still fails for MDP-01. That failure is the same one already open on the old plan, not new.
- **Each essential bus:** 156.4 kW (was 149.5).
- **Two built-in script checks read false on the bigger plan, as expected.** E-150 C1 is pinned to the old G4 currents (358 A and 702 A), and E-151 C3 is pinned to the old mass (715.5 kg). They check calibration against the old plan, not sizing.

## OI-263 roll-up (same code for both plans; self-checks pass)
| Total | What it is | P9 (kW) | P10 (kW) | Change | What it sizes |
|---|---|---|---|---|---|
| Average design load, four growth rooms | Daily average at design draw | 267.8 | 283.4 | +15.7 | Energy per sol, plant sizing, heat rejection average |
| Average target load | Daily average at target draw (E-062) | 147.4 | 157.6 | +10.2 | Floor the plant must always cover |
| Commons allowance | E-049 R3 | 4.9 | 5.0 | +0.1 | Commons feeder base |
| Average connected load | Design plus commons | 272.7 | 288.4 | +15.7 | Energy budget (equals E-205 average) |
| Peak design load | Every light in each room on at once (E-058) | 311.8 | 329.4 | +17.6 | Room converters and panels |
| Peak connected load | Peak design plus commons | 316.8 | 334.4 | +17.7 | Worst case unstaggered (D-100, D-200) |
| Light-schedule peak, unstaggered | E-205 SA | 316.8 | 334.5 | +17.7 | Check on the line above |
| Light-schedule peak, staggered | E-205 with DR-82 starts | 297.5 | 314.4 | +16.9 | Generation and storage at the adopted schedule |
| Main board MDP-01 | Peak lights, non-lighting, harvest peaks, galley at cap (E-150) | 337.0 | 354.7 | +17.7 | Main bus and breaker |
| Each essential bus | Four essential A feeders (E-151) | 149.5 | 156.4 | +6.9 | ATS and backup feeders |
| Commons feeder E-C1-01 | E-177 R2 | 17.5 | 17.6 | +0.1 | That feeder |

## Findings
1. **New open item: D-205's rows add up to more than its printed main board total.** D-205 prints MDP-01 from E-150, which counts the commons feeder at 15.2 kW. The commons row underneath comes from E-177, at 17.5 kW. So the rows exceed the total by about 2.3 kW, on the old plan and the new one. Adding it in, the main breaker still holds (about 3,310 A needed against 4,000 A). Not fixed by hand.
2. **E-151's inputs use resistivity 3.44e-8 while E-150's aluminium run needs 3.45e-8** (0.3%). Left as published.
3. **E-150's sensitivity inputs were never saved.** Now rebuilt, checked and kept (inputs_al160_reconstructed.json).

## Drawings: Rev EM
**Bigger-plan values** (generator draw_em.py, built by the kept script patch_em.py from Rev EL by exact, counted replacements):
- **D-100 and D-200:** module table, peaks and load schedule; the habitat heat interface is 314.4 kW at the staggered schedule (334.4 kW all lights on).
- **D-310:** the heat and gas table.
- **D-205:** every feeder from the E-340 results, the main bus, each essential bus, and the commons feeders.
- **D-206:** the aluminium cross-reference.
- **D-201:** the HOLD 151 marker is resolved.

**Kept on the earlier plan, named here:**
- G1 and G2 essential feeders: they keep their DR-69 heater ratings (24.5 kW). Those are above the bigger-plan non-lighting loads (22.4 and 20.6 kW), so they stay on the safe side. E-180's DR-69 result has no rerunnable script.
- Panel converters (E-179, E-180).
- Ride-through units: sized for a 149.5 kW bus, which is now 156.4 kW (E-154, E-159, DR-63).
- The electrical mass roll-up; only its aluminium line moved, up 51.0 kg.
- The D-100 radiator area: still the earlier estimate, and the note says so.
- All thermal, air, water, harvest and galley sheets, under HOLDs 152 to 154 and 156 to 159.

**Hold decisions:**
- HOLD 151 is resolved: every value it covers is replaced.
- HOLD 155 stays open, narrowed to the items listed above.

**Checks:**
- D1 to D20 pass, the frame check passes, and 53 sheets were built.
- The sheets that should not change have text identical to Rev EL: D-202 to D-204, D-207, D-210, all of D-300 to D-340, D-400 to D-415, D-450, D-500 to D-512, D-600 to D-700, and D-800.
- **New numbers were registered from the E-340 result files only, never read back from the drawings** (546 values, registry_added_E340.json).
- **Stricter source check (OI-271).** Every number in changed text had to match an E-340 value, or the Rev EL value at the same place: 165 numbers, 0 fails. A planted wrong main-bus value (355.7 kW) is rejected.
- A control on the registry arithmetic: recomputing the Rev EL aluminium total from its own sources gives 1,214.6 kg, exactly what Rev EL printed.
- I fixed two layout faults found by the checker before publishing (a long resolved note on D-005, and the D-310 table title). Four D-200 labels lost their spacing nudges, because nudges are keyed to the label text and the numbers changed; the nudges were carried across under the new text.

## Maturity
Maturity 1. One run of each original method on the new inputs, with controls. The feeder and main bus results are desk results; nothing is measured.

## Open
- OI-439 (the D-205 total gap).
- HOLD 155 (narrowed).
- HOLDs 152 to 154 and 156 to 159.
- OI-270 (the mass roll-up).
- OI-271 (checker strength).
- OI-440 (the ledger's stale check does not follow fix targets).

## Correction after blind review P249
- ~~OI-263 addressed~~ **OI-263 is partly addressed.** The roll-up gives each total's definition, operating state and what it sizes. It does not give the equipment-level breakdown, transient peaks or conversion losses that OI-263 also asks for.
- In the same review, both reviewers flagged Q-0117 as still naming OI-263 as its fix. Looking into that showed 13 answers that name OI-263 as their fix without citing it, so the ledger's stale check could not see the change. That is now OI-440.
