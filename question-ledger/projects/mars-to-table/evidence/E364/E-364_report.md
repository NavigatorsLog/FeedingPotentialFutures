# E-364: design-basis scanner, version 2 (OI-494)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
I rebuilt the old-value scanner so it compares each number with the same quantity on the new crop plan, instead of matching loose labels. It still is not good enough to run before every release:
- It found 9 of the 13 old values we already knew about; the bar was 10.
- Only about 1 in 7 of its alarms is a real problem (between 1 in 12 and 1 in 4, at 95% confidence). The bar was half.

It did find three more real ones nobody had marked:
- **D-200** shows the commons load as 4.92 kW. The bigger plan gives 5.00 kW.
- **D-200** shows the G4 lighting feeder at 358 A. The bigger plan gives about 390 A.
- **The Mars page** gives the crop water as 2,337 kg/d. The bigger plan gives 2,512.

Those are now OI-501.

It also found six old values on D-301, D-320 and D-321 that two judges took as current. They are "declared" only in a package note on another sheet, D-005. That is the same trap as D-300. The cheap, lasting fix is to mark each such table on its own sheet with its hold (OI-502).

Two corrections from earlier today:
- **E-363 named the wrong sheet:** the package note is on D-005, not D-001. Struck through and corrected everywhere.
- **The sheet-check arm question is settled by DR-115** (your "continue with recommendations"): both arms run for three more sheets, counted only on gaps two judges agree on, fixed before any new sheet is checked.

## What was frozen
- prereg_E364.md, frozen as e6b154d7 before the scanner was written.
- ds2.py, hashed before its first run (FROZEN_E364.txt).
- Amendment A1, after T1 and before any judging: the judges see a seeded random 60 of the 236 hits, for cost. The other 176 are listed, unjudged.

## How version 2 pairs old and new values
- **(A)** E-340 and E-344 re-ran 10 earlier experiments on the bigger plan (E-049, E-062, E-150, E-154, E-161, E-177, E-178, E-179, E-180, E-205). Each re-run file is matched to its original by name, and values at the same place in both files are paired: 593 pairs.
- **(B)** Results files that hold P9 and P10 sections side by side: 136 pairs.
- Printed forms need at least 3 significant figures, or 2 when the text says "about".
- A form that equals any current value is dropped (the coincidence guard).
- Identifier numbers are skipped.

## Results

| Test | Result | Bar |
|---|---|---|
| T1 recall, E-362-era copy | 9 of 13: 8 of E-362's 10 (missed D-300's 245, dropped by the coincidence guard, and the 31.5 t vessel mass, which is in no re-run file); 1 of E-363's 3 hand-found (missed 5.2 and 9.7, which have 2 significant figures). The hand-found 3 shaped rule (B) and the "about" rule, so they are not an independent test. | 10 of 13: **fail** |
| T2 precision, today's drawings and site | 236 hits. Judges agreed on 58 of 60 sampled; 9 stale as current by both; 5 correctly labelled earlier; 1 split. Precision 15% (95% Wilson interval 8 to 26%). | 50%: **fail** |
| Positive control | 6 of D-300's 7 values found (245 missed, as in T1) | |
| Negative control | struck text not scanned | |

**Decision, as frozen:** version 2 stays a tool, not a release check. Better than version 1 (15% against 6% precision), but not good enough.

## Register additions (both judges: stale as current)

| Where | Shown | What it is | Bigger plan | Status |
|---|---|---|---|---|
| D-200 | 4.92 kW | commons load PNL-C1 | 5.00 kW (E-340) | undeclared: D-005 says D-200 was re-sized (HOLD 151 resolved). OI-501 |
| D-200 | 358 A | G4 normal lighting feeder current | about 390 A (E-150 re-run, E-340) | undeclared. OI-501 |
| Mars page | 2,337 kg/d | crop water transpired | 2,512 kg/d (E-340) | undeclared. OI-501 |
| D-301 | 168.7 kg/d | room make-up water at 98% recovery | 172.5 kg/d (E-217) | declared in D-005's note only (HOLD 154). OI-502 |
| D-320 | 47.1, 54.4, 56.1 kW | G1 heat peak; G3 and G4 half-loop duty | 48.4, 57.9, 60.2 kW (E-340) | declared in D-005's note only (HOLD 153). OI-502 |
| D-321 | 23.6 kW; about 312 kW | G1 half-loop duty; thermal loop peak | 24.2 kW; about 329 kW (E-340) | declared in D-005's note only (HOLD 153). OI-502 |

Split, kept in quarantine: the drawings page gives D-300's loop as 2,337 kg/d. One judge called it labelled, because it sits in a revision-history entry; the other called it stale.

## What we learned
- **The scanner is the wrong tool for this problem.** Most of what it finds sits on sheets the record already says are on the earlier basis, and it cannot see values that never went into a result file. The direct fix is cheaper: mark every table on the earlier-basis sheets with its hold (OI-502). Then a value is either re-sized or visibly labelled, and no scanner is needed to tell the two apart.
- **Judges, like me, read a sheet without its package note.** Twice now (E-362, E-364) a value "declared" only on D-005 was judged current. Readers will do the same, which is the case for OI-502.
