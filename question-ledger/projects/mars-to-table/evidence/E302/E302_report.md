# E-302 report: commons meal air drawn in Rev ED (DR-94)

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. Preregistration hashed before the CO2 run and the build (prereg_E302.md a5210455; e302_co2.py d9b91fc0; E-191 inputs 0248af04). eval_e302.py was written and hashed after the build but before its output was read.

**Verdict: PASS on all five rules.** Rev ED is issued.

## Plain-language summary

- **What changed.** The drawings now show that the habitat supplies 670 m3/h of air to the commons during meals (300 the rest of the time). This is the DR-94 fix from E-301.
- **The oxygen side.** The commons now stays at or above 127 mmHg through meals, and D-612's stale "about 126 mmHg" sentence is replaced.
- **The CO2 side, checked so the alarm sheet is not left stale.** E-191's own model, unchanged, first reproduced D-612's old number exactly (5,241 ppm). At 670 m3/h with 10 people it gives 3,883 ppm (1.65 mmHg) at the end of a 137-minute double sitting. That is well under the 2.35 mmHg alarm, so no alarm or trip setting changes.
- **Sheets changed:**
  - D-100 note 8;
  - D-610 IR-09 (the habitat interface);
  - D-612 (commons O2 and CO2 rows and note 3);
  - the revision history.

  The other 47 sheets are identical to Rev EC.
- **Still open.** The habitat side has to agree to the IR-09 change, and OI-339 (low-oxygen trip basis) is next.

## Rules

| Rule | Result |
|---|---|
| R1 new text present, old text gone | PASS |
| R2 new CO2 plus sensor error below the 2.35 mmHg alarm | PASS: 3,883 ppm (1.65 mmHg) against a 5,545 ppm alarm |
| R3 only intended sheets changed (control) | PASS: 47 other sheets equal Rev EC |
| R4 E-245 checker and frame check | PASS on the final build (all 20 checks 0; 0 outside frame), after three failed builds disclosed below |
| R5 52 pages | PASS |
| CO2 known-answer control | PASS: 5,241 ppm reproduced exactly |

## What failed first, and the fixes

1. **First checker run: 5 flags.** D10 flagged the number in the new revision-history row as unsourced, so the number was taken out of the row text. D16, D18 and D20 found that D-004 (the complete revision history) had run past the frame: it now holds 131 revisions, more than its two columns fit at 6 pt.
2. **Tighter rows (0.118 in):** the text touched the table lines (D20, 150 flags).
3. **Smaller type (5.5 pt):** below the 6 pt drawing minimum (D9, 275 flags).
4. **Final fix:** the original row height and type. The right-hand column now runs 60 rows, down to the last space above the title block. This passes.

D-004 is now full. **The next revision needs a real fix for it, logged as OI-340** (for example a continuation sheet, which would change the page count).

## Amendment A1 (Christopher's request, 2026-12-05, mid-run)

- The gate line now reads "AI safety gate not yet passed" on every sheet, in the title blocks and in D-001's note, and on the site.
- The R3 comparison with Rev EC therefore uses eval_e302_a1.py, which treats only that wording change as expected. The result is unchanged: 47 other sheets equal Rev EC.
- The original eval_e302.py result, from the build before the amendment, is kept.

## Maturity

- Level 3 (recomputed, with known-answer controls).
- The 2 cooks and the habitat band are planning values [CL].

## Files

- **Preregistration and CO2 check:** prereg_E302.md, e302_co2.py, e302_co2.json, inputs_e191.json.
- **Evaluation:** eval_e302.py, eval_e302.json.
- **Checker:** checker/.
- **Hashes:** FROZEN_HASHES_E302.txt.
- **Generator:** draw_ed.py, d612_section_ed.py.
- **Package:** Mars_to_Table_Drawing_Package_Inc2_RevED.pdf.
