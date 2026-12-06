# E-299 report: time to the low-oxygen floor on D-611 (OI-338)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. The preregistration and model were hashed before the model was run (prereg_E299.md bfd40e77, e299_blowdown.py ba9ac623).

**Verdict: the D-611 table is not supported on the floor the design names.**
- On the 127 mmHg floor, the times are 30 to 75 times shorter than the sheet. For the 10 mm design hole: spine segment about 0.5 to 1.1 min (sheet: about 34); module about 6 to 14 min (sheet: about 440).
- An independent re-derivation agrees within 1.1%.
- ~~The sheet's numbers fit only a much lower floor that the design never chose.~~ The sheet's numbers fit a much lower floor that the design did choose, in E-084 R4 (a 11.9 kPa oxygen partial pressure, C-354 [CL]), but never wrote on D-611. See the addendum.
- Restating the table needs Christopher to choose a floor for escape planning. Options are below.

## Plain-language summary

- **The question.** D-611 says how long a leak takes to bring a room down to the "low-oxygen floor". It never says what that floor is.
- **Where the numbers came from.** E-074 put in the 25 mm and 100 mm rows with no recorded working. E-081 added the 10 mm row by scaling them. ~~So the whole table is one unchecked number, scaled.~~ E-084 R4 later checked them on a stated floor (see the addendum).
- **What I measured with.** A standard leak model, set before running:
  - gas escaping at the speed of sound through a hole;
  - two cases, slow leaks where the walls keep the air warm and fast leaks where they do not;
  - hole coefficient from 0.6 to 1.0;
  - oxygen at 34% normal, or 36% if top-up raises it to the fire limit.

  The model reproduces the textbook flow formula to within 0.05%, and a step-by-step calculation matches it within 0.7%.
- **What came out.** On the floor already on the drawings (127 mmHg, NASA's mild-hypoxia limit), a 10 mm hole takes a spine segment to the floor in about a minute and a growth module in about 6 to 14 minutes.
  - The sheet says about 34 and about 440.
  - The cabin runs only 1 mmHg above that floor, so almost any leak reaches it quickly.
- **What fits the sheet.** Only floors between 33.7 and 46.9 kPa (inspired oxygen about 70 to 104 mmHg) reproduce it. That is roughly the air at 10,000 to 14,000 ft, which is low enough that aircrews use oxygen.
- **Why it matters.** The escape rules lean on these times: the longest route is 24.0 min, and module leak search stops at 10 min. On every floor tested except the most lenient one at 36% oxygen, the most pessimistic spine time is shorter than the 24.0 min route.
- **What did not change.** No ledger answer depends on these times, and no drawing is changed until a floor is chosen. The site's D-611 explanation now carries a caution.

## Method

- **Instrument:** e299_blowdown.py, frozen. It models choked flow from one volume through one hole to Mars ambient. Closed-form isothermal and adiabatic solutions plus a numerical integration; gamma 1.4, R 287, 295 K. Inspired PO2 = (P - 47 mmHg) x O2 fraction.
- **Floors, fixed in advance [CL]:**
  - F1 127 mmHg (NASA-STD-3001 mild-hypoxia lower limit, on D-612);
  - F2 air at 10,000 ft (99.7 mmHg). This one was chosen after seeing the sheet's implied floor and is labelled post hoc;
  - F3 air at 14,000 ft (83.7 mmHg).

## Controls

| Control | Rule | Result |
|---|---|---|
| C1 known answer | model flux matches textbook 0.0404 A P / sqrt(T) within 0.5% | 0.04042; 0.05% off; pass |
| C2 independent method | numerical integration matches closed forms within 1% | worst 0.67%; pass |
| C3 resolution | report the band of floors passing R1 | 33.7 to 46.9 kPa (70 to 104 mmHg at 34%): R1 cannot tell F2 from F3 |
| Independent re-derivation (maturity gate) | a fresh reviewer, given only the physics problem, computes 8 cells | agrees within 1.1% on all 8 (the gaps come from the rounded 56.07 kPa target) |

## Results: 10 mm design hole, minutes (range over coefficient 0.6 to 1.0 and both thermal cases)

| Floor | Floor pressure | Module 1,000 m3 | Whole system 5,000 m3 | Spine segment 78 m3 | R1 fits sheet? |
|---|---|---|---|---|---|
| Sheet (no floor stated) | | about 440 | about 2,250 | about 34 | |
| F1 127 mmHg at 34% | 56.07 kPa | 5.9 to 13.7 | 29.4 to 68.5 | 0.5 to 1.1 | no |
| F1 127 mmHg at 36% | 53.30 kPa | 44.5 to 103.5 | 223 to 518 | 3.5 to 8.1 | no |
| F2 10,000 ft at 34% (post hoc) | 45.34 kPa | 170 to 391 | 850 to 1,953 | 13.3 to 30.5 | yes |
| F2 10,000 ft at 36% (post hoc) | 43.17 kPa | 209 to 478 | 1,044 to 2,388 | 16.3 to 37.3 | yes |
| F3 14,000 ft at 34% | 39.08 kPa | 288 to 654 | 1,440 to 3,271 | 22.5 to 51.0 | yes |
| F3 14,000 ft at 36% | 37.26 kPa | 326 to 739 | 1,632 to 3,695 | 25.5 to 57.6 | yes |

The 25 mm and 100 mm rows scale by hole area (divide by 6.25 and 100). They are beyond design and are in e299_results.json.

## Decision rules, as written

- **R1:** F1 fails; F2 and F3 pass. F2 passing proves little, because it was picked after seeing the number.
- **R2:** shortest 10 mm times below the 24.0 min route:
  - spine segment: on F1, F2, and F3 at 34% (only F3 at 36% clears it, at 25.5 min);
  - module: on F1 at 34% (5.9 min), which is also below the 10 min leak-search limit.
- **R3:** the table is not kept as drawn. It is to be restated on the floor Christopher adopts.

## Options for Christopher (the floor is a design and medical choice, not mine)

| Option | What it means | Gains | Costs |
|---|---|---|---|
| A. Plan escapes on 127 mmHg (the floor already used) | Any spine leak is an immediate low-oxygen event; module leak search cannot use a 10 min window | Most conservative; one floor everywhere; matches D-612 | Crew must put on the EAN36 sets at once for any leak; module leak-search rule and D-700 note 7 change; more set use |
| B. Separate short-term escape floor near 10,000 ft (about 100 mmHg), keep 127 for living | Module times about 170 to 390 min; spine 13 to 31 min | Close to the sheet for modules; aviation practice | Needs a medical basis, like OI-337; spine still under the 24.0 min route at the pessimistic end; sheet still too optimistic for modules |
| C. Floor near 14,000 ft (about 84 mmHg) | Spine 22 to 51 min | Longest times | Weakest medical footing: aircrews must use oxygen at all times above this height |

Design levers that help under any floor:
- a smaller design hole (the spine cover, OH-06);
- smaller spine segments;
- sets worn or carried in the spine.

## Maturity

- Model numbers, and the claim that the table is not supported on 127 mmHg: level 4, independently re-derived.
- Which floor to use: a design decision, not a finding.
- No level is called validated.

## Addendum (2026-12-05, after the report): E-084 R4 had a floor [CL]

**How it was found.** Christopher asked for recommendations built from the question ledger. Questions Q-0507, Q-1792 and Q-2466 pointed to E-084 R4, which E-299's search missed: I searched only E-074, E-079 and E-081. This is a miss in my search, reported as found.

**What E-084 R4 used.**
- The floor is an oxygen partial pressure of 11.9 kPa, "planning impairment threshold from C-354 [CL]". At 34% O2 that is 35.0 kPa total, about 73 mmHg inspired.
- Same model family: choked flow, isothermal and adiabatic bounds.
- Pass rule: at least 24.0 min.
- On that floor, holes up to 25 mm in modules and up to 10 mm in a spine segment pass. A 10 mm spine hole takes about 30 to 40 min, consistent with the sheet's "about 34".
- 35.0 kPa lies inside E-299's R1 band (33.7 to 46.9 kPa). So the sheet's numbers are explained, not unexplained.

**Why it still matters.** C-354 is the oxygen partial pressure of breathing plain air at 56.5 kPa: about 11.9 kPa, about 4,500 m. D-610 rejects plain-air escape sets for exactly that reason: air "gives an inspired O2 of 79.1 mmHg, about the 4,600 m altitude level". So the floor under the time-to-floor table is one the design itself calls unusable for escaping crew. The floor is a Claude planning choice that no human has approved, and it is not written on D-611.

**What changes in this report.**
- "Basis missing" becomes "basis exists in E-084 R4 but is not on the sheet, and is inconsistent with D-610".
- The verdict that the table is not supported on the 127 mmHg floor stands.
- R1 to R3 and all numbers stand.

## Files

- **Preregistration and instrument:** prereg_E299.md, e299_blowdown.py, FROZEN_HASHES_E299.txt.
- **Results:** e299_results.json.
- **Independent re-derivation:** E299_rederive.json, rederive_compare.json.
