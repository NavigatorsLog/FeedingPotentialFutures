# E-306 report: stock pressure cookers at cabin pressure (DR-96, OI-336 option A), Rev EG

AI safety gate not yet passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. Preregistration hashed before any result was read (prereg_E306.md 58b9bdbc). The boiling-point script ran once before the preregistration was written; its output was not opened until the hashes were recorded (disclosed in the preregistration).

**Verdict: PARTIAL.** Five of eight preregistered rules passed. One failed on the physics (C2). Two failed because the evaluation script itself was badly written (R3, R5), and one failed as a knock-on from C2 (R2). The decoy behaved as it should. Rev EG is issued (53 sheets) and the drawing checker is clean.

## Plain-language summary

- **The decision (DR-96, yours, from my OI-336 recommendation).** The galley uses ordinary stock pressure cookers. A stock cooker holds its pressure relative to the room, so in the 56.5 kPa cabin it cooks at about 106 degC, not the 115 degC that D-510 assumed. Expect longer cooking times; the timed cooking trial (HOLD 123) measures them.
- **Bean safety rule.** Beans must reach at least 100 degC for 10 minutes. FDA's Bad Bug Book says the bean toxin is destroyed when boiled for 10 minutes, and that heating to only 80 degC can make it about five times more toxic. Open water here boils at 84.5 degC, so beans are always pressure-cooked.
- **New buying rule.** A stock cooker has to be rated at least 46 kPa gauge to reach 100 degC in this cabin. Some low-pressure electric cookers are rated about 40 kPa and would only reach about 98.6 degC, so that rule now sits on D-512. The rating of the reference unit (KRD EPC15A) is not confirmed.
- **What failed, honestly.** One of my two methods put the minimum rating at 45.4 kPa, outside the band I set in advance (44.8 plus or minus 0.5), so C2 failed and I rounded the rule up to 46 kPa. Two other checks failed because of mistakes in my own evaluation script; disclosed checks run afterwards show the drawings themselves are right.

## Instrument

e306_cooker.py computes the boiling temperature of water at a given absolute pressure by two independent methods: the IAPWS-IF97 saturation line and the Antoine equation (Dortmund constants, with separate sets below and above 100 degC). Calibration against known points: sea level 99.97 and 100.00 degC; the 56.5 kPa cabin 84.39 and 84.46 degC (the project's figure is 84.5 degC).

| Case | Absolute pressure (kPa) | IAPWS-IF97 (degC) | Antoine (degC) |
|---|---|---|---|
| Sea level | 101.3 | 99.97 | 100.00 |
| Cabin | 56.5 | 84.39 | 84.46 |
| Stock cooker, 70 kPa gauge | 126.5 | 106.31 | 106.27 |
| Low-pressure cooker, 40 kPa gauge | 96.5 | 98.61 | 98.64 |
| ~~D-510 basis, 170 kPa absolute~~ | 170.0 | 115.15 | 115.21 |
| Minimum gauge rating for 100 degC | | 44.92 kPa | 45.39 kPa |

## Rules

| Rule | Result |
|---|---|
| C0 calibration | PASS |
| C1 stock cooker at 70 kPa gauge reaches 105.5 to 107.0 degC, methods within 0.3 | PASS (106.31, 106.27) |
| C2 minimum rating 44.8 +-0.5 kPa gauge by both methods | **FAIL** (Antoine 45.39). The two Antoine constant sets meet at 100 degC and give pressures 0.55 kPa apart there, so the result depends on which set is used. Action [CL]: take the higher value and round up, so the rule is "at least 46 kPa gauge". |
| R1 D-510 states stock cookers near 106 degC and the bean rule; no "170 kPa" on D-510 or D-512 | PASS |
| R2 D-512 states "45 kPa" gauge minimum and DR-96 | **FAIL as written** (the drawing says 46 kPa, after C2). Disclosed check A3: 46 kPa and DR-96 are on D-512, PASS. |
| R3 control: only D-001, D-006, D-510, D-512 change text | **FAIL as written**: my script compared whole pages, and every title block changes "REV EF" to "REV EG". Disclosed check A1, with the revision code masked: exactly D-001, D-006, D-510 and D-512 changed, PASS. |
| R4 drawing checker clean | PASS, after one disclosed checker amendment: the checker collected revision codes only from D-001 and D-004, so a standalone "EE" on D-006 was flagged (D12). D-006 has continued the revision history since Rev EE (OI-340), so it was added to that list. |
| R5 53 sheets | **FAIL as written**: my script counted 54 sheet files, including D-450 (hatch detail), which is not a package sheet. Disclosed check A2: the merged package has 53 pages, PASS. |
| Decoy: plant "170 kPa absolute" on D-510; R1 must fail | Behaved as intended: R1 FAIL on the decoy. |

## What changed on the drawings

- D-510 note 2: ~~"cook in PC-C1-1 and PC-C1-2 held at 170 kPa absolute, never just simmered"~~ now reads "cook in stock cookers PC-C1-1 and PC-C1-2, which hold their rating above the cabin, so food reaches about 106 degC (DR-96). Beans: at least 100 degC for 10 min, never just simmered."
- D-512: a new line under the equipment list gives the 46 kPa gauge buying rule and the 70 kPa gauge reference.
- D-006: revision row EG.
- Elsewhere, ~~170 kPa absolute~~ is struck and restated on the drawings page, the recipe process book v1.1 (equipment settings) and test procedures v7 (cooking steps). The E-148 food process model's cooker settings field is kept as published and superseded by DR-96.

## Ledger

- Q-1548 (commercial against custom parts): still No. The pressure cooker is the first part compared stock against custom (E-306), and no other part has been compared. Fix ~~OI-288~~ OI-294: blind reviewer opus in packet P153 pointed out that comparing commercial and custom parts is procurement work (OI-294), not a feasibility gate (OI-288); re-answered and sent to packet P154.
- Q-3086 (food toxins): still No. The bean lectin rule is added to the food toxins already covered; microbial hazards, allergens and storage losses stay open (OI-293).

## Maturity

This is a decision put on the drawings, not a finding. Cooking times at about 106 degC, the reference cooker's actual rating and the bean rule in practice are all physically unverified (HOLD 123, OI-249).

## Files

prereg_E306.md, e306_cooker.py, results_E306.json, eval_e306.py, eval_real.txt, eval_decoy.txt, posthoc_E306.py, posthoc_E306.txt, checker/check_e306d.py (amended), checker/registry_e306.json, checker/chk_revEG.json, FROZEN_HASHES_E306.txt.

Source: FDA, Bad Bug Book, 2nd ed., Phytohaemagglutinin (kidney bean lectin).
