# E-365 preregistration: drawing revision Rev ES (OI-501, OI-502, OI-495)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before any file is changed. Claude's choices marked [CL].

## Plain-language summary
Rev ES makes the earlier-plan sheets say so where they are read, fixes the stale numbers on D-200, adds an oxygen balance table, and labels the D-300 bullet on the site pages. Each change must take its value from a result file, and only the sheets named here may change. Christopher's "Continue" (09:26) is read as approval of the Rev ES plan offered at 09:2x [CL].

## Changes
1. **OI-502:** each sheet under an open re-size hold gets one line under its heading naming the hold: "Values on this sheet stay on the earlier crop plan until HOLD n is done: <hold item>." The hold numbers follow D-005's package note:
   - D-311: HOLD 152;
   - D-320 and D-321: HOLD 153;
   - D-300, D-301 and D-302: HOLD 154;
   - D-410: HOLD 156;
   - D-510: HOLD 157;
   - D-500 and D-501: HOLD 158;
   - D-340: HOLD 159.
2. **OI-501, D-200 notes:** each value is computed in the drawing script from a result file, not typed.
   - PNL-C1 load: 4.92 to 5.00 kW (E-340 R3 commons_kW);
   - G4 lighting feeder: about 358 to about 390 A (E-340 re-run of E-150, C1.g4_normal_A_at_160);
   - staggered connected load: 272.7 to 288.4 kW (E-340, design total plus commons);
   - G4 essential load: about 55 to about 58 kW (E-340 design minus lighting).
   The last two were found by hand while making the fix, outside any instrument, and are reported as such.
3. **OI-501, site:** the "what it shows" bullet for D-300 ("2,290 of 2,337 kg a day") gets the label "earlier crop plan until re-sized (HOLD 154); bigger plan 2,512 kg/d (E-340)".
4. **OI-495, D-610:** a table, "Oxygen balance, bigger crop plan":
   - crop O2 15.56 kg/d (E-340);
   - crew use 13.4 kg/d (C-120);
   - habitat make-up 4.7 kg/d nominal and 9.4 kg/d with the worst room lost (E-217);
   - peak O2 to remove 0.036 kg/h (IR-01 limit 0.1; E-217);
   - peak habitat supply 0.50 kg/h (E-217);
   - habitat supply limit 10 kg/d (DR-78).
   New values go into the checker registry from the result files (append-only).

## Decision rules
1. A Rev ER rebuild with the same inputs must reproduce the published Rev ER sheet records first.
2. Rev ES may differ from Rev ER only on the 11 sheets in change 1, plus D-200, D-610, D-001 (revision index), D-003 and D-005 (hold register sheet lists) and D-006 (history). Anything else blocks.
3. A value check script reads each new number from its source; any mismatch blocks.
4. Drawing checks D1 to D20 PASS.
5. Answers whose cited records change are re-recorded or re-answered and pass blind review (two reviewers).
6. **Deep sheet check (runbook v3)** [CL], with a disclosed cost limit: it runs in full (two arms, two judges) on the two sheets with new content, D-200 and D-610, and on one of the 11 label-only sheets drawn with seed 365. The other 10 label-only sheets change by a single line that repeats D-005's note; they are listed as not deep-checked, and Christopher can ask for them. Under DR-115 these three are fresh sheets, so the arm decision is made from this run's two-judge counts.
7. Report every outcome whichever way it lands.
