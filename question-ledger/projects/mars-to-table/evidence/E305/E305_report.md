# E-305 report: low-oxygen alarm means EAN36 on and leave (DR-95); D-700 alarm actions aligned, Rev EF

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. Preregistration hashed before the build (prereg_E305.md ed8cd916). eval_e305.py was written and hashed after the build but before its output was read.

**Verdict: PASS on all five rules.** Rev EF is issued (53 sheets).

## Plain-language summary

- **The decision (DR-95, yours, from my E-303 recommendation).** At any low-oxygen alarm (growth room, commons or spine, about 127 mmHg), crew put on their EAN36 sets and leave, the same as at the pressure-fall alarm (DR-93). One rule for both oxygen alarms.
- **What preparing it turned up (through the question ledger).**
  - D-700's alarm table already told crew to use breathing apparatus at a low-oxygen alarm. But it left out the commons analyser, and its depressurization row skipped DR-93's "EAN36 on" step.
  - D-612 gave no action at all.
  - Both sheets now say the same thing.
- **A ledger answer was wrong, and is corrected here.** Q-1484 said expected crew responses were not defined. In fact D-700 has listed a crew action for every alarm class, in priority order. What is still missing is testing whether crew understand and follow them (Q-0533).
- **Sheets changed:**
  - D-612 (the three low-O2 rows);
  - D-700 (the low-O2 and depressurization rows of the alarm table);
  - the revision history (D-006) and D-001's revision box.

  The other 49 sheets are identical to Rev EE.

## Rules

| Rule | Result |
|---|---|
| R1 action text on D-612 and D-700 | PASS |
| R2 every analyzer on D-612's low-O2 rows also on D-700's low-O2 row | PASS (AT-Gn-108, AT-C1-427, AT-SP-101) |
| R3 only D-001, D-006, D-612, D-700 change (control) | PASS: 49 other sheets equal Rev EE |
| R4 checker and frame check | PASS on the third build |
| R5 53 pages | PASS |

**Two failed builds, disclosed:**
1. The checker flagged "EAN36" in the revision-history row as an unsourced number. The row was reworded to "breathing sets".
2. It then flagged the same in the D-700 alarm table, whose rows had no sources. Row sources were added (E-073, DR-93, E-072, DR-95, E-023, E-155). These are metadata and do not change the drawing.

## Maturity

A decision drawn (DR-95), not a finding. The alarm responses have never been tried in a drill (DV-162, Q-0533).

## Files

- **Preregistration and evaluation:** prereg_E305.md, eval_e305.py, eval_e305.json.
- **Checker:** checker/.
- **Hashes:** FROZEN_HASHES_E305.txt.
- **Generator:** draw_ef.py, d612_section_ef.py.
- **Package:** Mars_to_Table_Drawing_Package_Inc2_RevEF.pdf.
