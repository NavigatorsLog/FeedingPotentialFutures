# E-333 preregistration: three new holds, D-400's cost table, Rev EI

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL] on 2026-12-08 before any hold was drawn or any check run. Decided by Christopher Blake Head on 2026-12-08: "Continue with hold recommendations, just make sure you run them through the ringer, maintain traceability and documentation."

## What is being added
Three holds recommended by Claude [CL] (E-332 F2 and placeholders; the D-409 gap raised after E-331), each written to the placeholder rule P1 to P8 (DR-103):
- HOLD 162 (new OI-432): clear openings of the module, spine-segment, far-end and crossover hatches (HT-Gn-01, HT-C1-01, HT-SP-02 to HT-SP-04, HT-XO-01A to HT-XO-03B). Not HT-SP-01, which HOLD 93 already holds (partner docking, OI-226).
- HOLD 163 (OI-278): the first connector to the habitat at HT-SP-01: length (drawn "about 20 m" with no source), route, structure, owner and interface values. Not the second connector, which HOLD 64 holds.
- HOLD 164 (new OI-433): Earth twin cooling re-sized for the bigger crop plan (DR-87): duty, unit size and whether two of three chillers still carry it. Not chiller selection, which HOLD 119 holds.
And two corrections E-332 found on the same sheet (OI-431): D-400's vessel-shape cost table derived from the current vessel volumes (F1), and the spine's overall length in the vessel schedule (B2).

## Instruments (frozen and hashed before running, FROZEN_HASHES_E333.txt)
- The Rev EH register as published (161 holds, E333_holds_rev_EH.json) for the duplicate check.
- derive_volume.py for the cost block; e333_consistency.py for stale counts.
- The drawing checker (E-331's copy, check_e331d.py, its registry extended only with the values this experiment derives) and frame check.
- The hold text, evidence and placeholder sheets (holds_E333.json), hashed before blind review, with one planted hold that must be rejected.

## Rules (written before running)
- R1 evidence. HOLD 162: no Mars module, spine-segment, far-end or crossover hatch size is printed on any Rev EH sheet or decided in any record. HOLD 163: no record gives the first connector's length. HOLD 164: E-138's cooling duty (275.5 kW) predates DR-87, and the DR-87 rise in design load takes the duty above what two of the three 137.8 kW chillers carry.
- R2 no duplicate. Two blind reviewers, given the 161 existing holds, find no existing hold that already holds the same undecided item; both must reject the planted hold (a near copy of an existing one).
- R3 placeholder rule. Both reviewers find each of the three holds meets P1 to P8 (value and unit, why, plausible range with its source, who decides, settling open item, what changes when settled, drawn so it cannot be taken as decided, range carried into any calculation).
- R4 cost table. Control: derive_volume.py run on sizing_dr46.json (before DR-88) reproduces the cost block D-400 prints today (3,879 m3, 52.0, 41.7 t, 35.6%) to the printed precision. Then run on sizing_dr88.json it gives the corrected block, printed in Rev EI.
- R5 drawing. Rev EI passes checks D1 to D20 and the frame check; the register shows 164 numbered, 67 resolved, 97 open; only D-001, D-005 (register), D-006, D-400 and D-409 change in content (every other sheet only its revision letter and date).
- R6 consistency. After publishing, no current page, data file or walkthrough text gives 94 open holds or Rev EH as the current set, apart from history; a planted "94 still open" line is flagged. Ledger answers that state the hold count or D-400's cost figures are found and re-recorded through blind review.
- Verdict: PASS if R1 to R6 all hold; any hold that fails R1, R2 or R3 is not drawn and is reported.

## Known limits, stated before running
- The holds are Claude's recommendations; the reviewers are AI; no person has reviewed them (DR-25).
- HOLD 164's duty range is scaled from E-213's design load rise, not a re-sized Earth heat balance; settling it is the hold's job.
