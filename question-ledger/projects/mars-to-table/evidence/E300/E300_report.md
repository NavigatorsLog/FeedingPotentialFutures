# E-300 report: D-611 restated on the escape floor; two-floor leak rule drawn (DR-93, Rev EC)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. Preregistration hashed before the values were computed or Rev EC built (prereg_E300.md 6b9c46c2; e300_values.py 7bd1de90; instrument e299_blowdown.py ba9ac623, unchanged from E-299). eval_e300.py was written and hashed after the build but before its output was read.

**Verdict: PASS on all five rules.** Rev EC is issued.

## Plain-language summary

- **The decision (DR-93, yours, from my recommendation).**
  - At the leak alarm (a 0.5 kPa pressure fall, which is where the oxygen reaches about 127 mmHg), crew put on their EAN36 escape sets and leave.
  - Anyone without a set must be out before oxygen falls to 100 mmHg.
  - The old basis, which was the same oxygen as breathing plain air in the cabin, is retired.
- **The new times (minutes to the 100 mmHg floor, 10 mm design hole):**
  - growth module: 170 to 390;
  - whole system: 840 to 1,930;
  - spine segment: 13 to 30.

  The module and the system pass the 24-minute escape route on time alone. The spine segment can be shorter than the route, which is why the masks-at-alarm rule exists. It is now drawn on D-611, D-612 and D-700.
- **What else changed on the drawings:**
  - D-611's table and its title (the floor is now named);
  - D-612's pressure-fall row (the action);
  - D-700 note 7 ("about 34 min" replaced);
  - the revision history.

  The other 47 sheets are identical to Rev EB.
- **One thing to know:** a 25 mm hole in a module now gives 27 to 62 min (the sheet said 70). It still passes 24 min, but with less room than before.

## Restated table (34% O2, shortest to longest over hole coefficient 0.6 to 1.0 and heat transfer)

| Hole | Module 1,000 m3 | Whole system 5,000 m3 | Spine segment 78 m3 | Time to the 0.5 kPa alarm (shortest, module / system / spine) |
|---|---|---|---|---|
| 10 mm (design) | 170 to 390 | 840 to 1,930 | 13 to 30 | 6.8 / 34 / 0.5 min |
| 25 mm | 27 to 62 | 130 to 310 | 2.1 to 4.8 | 1.1 / 5.4 / 0.1 min |
| 100 mm (beyond design) | 1.7 to 3.9 | 8.4 to 19 | 0.1 to 0.3 | under 0.4 min |

The floor of 100 mmHg inspired O2 at 34% is 45.48 kPa. The alarm (0.5 kPa fall, 56.0 kPa) is 126.8 mmHg.

## Rules

| Rule | Result |
|---|---|
| R1 restated cells and floor shown; old text gone from D-611 and D-700 | PASS: all 9 cells and the floor present; "about 440", "about 2,250", "about 34" gone |
| R2 design hole: at least 24.0 min, or masks-at-alarm rule drawn | PASS: module 170 and system 840 on time; spine 13 relies on the rule, drawn on D-611, D-612 and D-700 |
| R3 only intended sheets changed (control) | PASS: 47 other sheets equal Rev EB; none changed unexpectedly |
| R4 E-245 checker (registry extended only with the new values) and frame check | PASS: all 20 checks 0; 0 outside frame |
| R5 52 pages | PASS |

**Layout fixes made by eye before the checks were read:**
- D-612: the action text overflowed its cell, so it was moved into the wider signal column.
- D-700: note 7 ran into the title block, so it was shortened to two lines.

## Maturity

- The restated times are level 4 (E-299 instrument, independently re-derived in E-299).
- The floors are a decision (DR-93), not a finding.
- Escape has never been drilled (DV-162). These remain desk numbers.

## Files

- **Preregistration and inputs:** prereg_E300.md, e300_values.py, e300_values.json, e299_blowdown.py.
- **Evaluation:** eval_e300.py, eval_e300.json.
- **Checker:** checker/ (check_e300d.py, registry_e300.json, chk_revEC.json).
- **Hashes:** FROZEN_HASHES_E300.txt.
- **Generator:** draw_ec.py, d612_section_ec.py.
- **Package:** Mars_to_Table_Drawing_Package_Inc2_RevEC.pdf.
