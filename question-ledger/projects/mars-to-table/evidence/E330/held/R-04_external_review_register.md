---
title: "R-04 external review register (ChatGPT, iteration 5, 2026-11-29): findings checked, fixed and reported"
date: 2026-11-29
author: Christopher Blake Head, Navigator's Log R&D (review by ChatGPT, pasted by Christopher; register and fixes drafted by Claude [CL])
status: AI safety gate not passed; human review required (DR-25)
---

# R-04 external review register

## Plain-language summary
- **What came in.** A fifth-round review by ChatGPT of the live site and catalog. Its main point: the research is ahead of the public pages, and some pages still said things the newest experiments had withdrawn.
- **What I checked first.** I wrote and hashed a checking script before fixing anything. It reads the built site and the drawing package and tests each finding.
- **What was true:**
  - the adoption page still said Starship carries the design "as drawn, 6 flights";
  - the drawings page still said "101 holds";
  - the safety page did not show the failure cases (E-199, E-201) or the new hazards G210 to G215;
  - nothing said how the experiment count is counted, or which level of evidence a claim has reached.
- **What I could not reproduce:**
  - the site and package pages marked Rev DN, Rev BG or Rev BB, and a Rev DN package;
  - a count of 196 experiments.

  Today's deployed files say Rev DX everywhere, the package is Rev DX on all 52 sheets, and the catalog has 206 rows with no gaps. The reviewer most likely saw pages from earlier today.
- **What changed:**
  - **Adoption page.** The Starship claim is struck through and corrected: bolted halves, about 12 vessel flights, desk analysis only.
  - **Safety page.** It gains a five-level evidence table, a failure-case table by operating state, and the G210 to G215 table with a downloadable CSV.
  - **Drawings page.** The hold counts now match the drawings: 150 numbered, 84 open.
  - **Home page.** It states the counting rule.
  - **Publish gate.** A new release manifest (release.json) and gate refuse to publish if any page, the package and the manifest disagree. The gate was tested with planted errors and caught each one.
- **Disclosed.** After the fixes, my frozen script still flagged two findings. It could not tell a struck-through withdrawn claim from a live one. A second, post hoc version that ignores struck text passes, and it still catches the claim when the strike is removed. Both results are reported below.
- **New open item OI-258.** Operating states and the conditions that end crop work or the stay are not defined yet.

## Instrument (frozen before any fix)
- `check_r04.py` and the pasted review, hashed in `FROZEN_HASHES_R04.txt`.
- Each check returns true when the problem is present, on the built site (`m2t_site2/site`) and the package PDF.
- Run before the fixes (`before.json`) and after (`after.json`).
- Post hoc: `check_r04_v2_posthoc.py` (`after_v2.json`), disclosed as written after the fixes.

## Findings

| # | Finding (R-04) | Before | After (frozen) | After (post hoc v2) | Verdict and action |
|---|---|---|---|---|---|
| F1 | Adoption page: Starship "native fit, 6 flights" | present | present | absent | **Confirmed.** Struck through and corrected from E-197, E-198 and DR-77: bolted halves, about 0.15 m to spare, about 12 vessel flights, to be confirmed against SpaceX documents. The frozen check still matched the struck text. |
| F2 | Revision labels disagree (DN, BG, BB on pages; DN package) | absent | absent | absent | **Not reproduced.** All built pages say Rev DX (52 sheets); the package is RevDX with REV DX on all 52 sheets. Fixed anyway by the release gate (F6). |
| F2b | D-004 description reads "current Rev BB (superseded)" | present | absent | absent | **Confirmed** (the probable source of the "Rev BB" reading). Reworded; the strike-through is kept. |
| F3 | Hold register counts disagree ("1 to 101", "after 132", PDF "1 to 72") | present | present | absent | **Partly confirmed.** The site said 101 holds; the drawings have 150 numbered (66 resolved, 84 open). The PDF's "HOLD 1 to 72" is the first of D-003's two tables (1 to 72, 73 to 132), with D-005 holding 133 to 150. Site text corrected under strike-through, and the gate now checks the counts against D-003 and D-005. |
| F4 | Experiment count unexplained (reviewer saw 196) | present | absent | absent | **Confirmed in part.** The site says 206, matching 206 catalog rows (E-001 to E-206, none skipped). The counting rule is now on the home page and in release.json. |
| F5 | Safety page lacks hazards G210 to G215 | present | absent | absent | **Confirmed.** A table was added, and the CSV now matches the Sheet tab: G212 struck and updated to DR-81; G215 included. |
| F6 | Safety page lacks the failure-case results | present | absent | absent | **Confirmed.** A table by operating state was added: nominal, single failure (design basis), double failure (beyond design basis) and evacuation or mission end, the last marked not defined (OI-258). |
| F7 | Five levels of evidence not distinguished | present | absent | absent | **Confirmed** (also R-03 C10). Each occupancy hold now shows its level. Nothing is above level 3 (checked by calculation), and the written test that lifts each hold is named. |

## The release gate (finding 6 of the review)
- `tools/release_gate.py` runs at the end of every site build (`fpf.py`) and writes `release.json`. The manifest records:
  - the project, release id, build time, drawing revision and sheet count;
  - the package file and its sha256, and the catalog's sha256;
  - the latest experiment, the record count and the counting rule;
  - the hold counts, safety status and approval status.
- **The build stops unless:**
  - there is exactly one package;
  - every sheet in it carries the same revision;
  - every page label matches the revision and sheet count;
  - every sheet card and package link matches;
  - the home page count equals the catalog;
  - the hold counts on the drawings page equal D-003 and D-005.
- **Decoy test (planted errors in a copy of the site).** A stale "Rev DN (52 sheets)" label, a "101 holds" count and a second package file: all three were caught. The real site passed: release 2026-11-29-RevDX-E-206.

## Points accepted without a site change today
- **E-204 limits stay visible.** The room air is treated as mixed, and controller performance is not modelled. TP-12 to TP-17 and P7 hold the tests.
- **Water and nutrients are not a closed loop.** The food system depends on habitat water (about 169 kg/d, up to 356) and on nutrient cargo (IR-13, IR-14). TP-12, TP-15 and TP-16 measure those interfaces.
- **The Earth twin must not test only normal running.** The review's six stages map onto the 26 written procedures:
  1. **Component and material qualification:** TP-01 to TP-06, TP-08 to TP-11, P1 to P5.
  2. **Subsystems:** TP-12 to TP-15, P6.
  3. **Integrated rooms:** TP-07, TP-16, TP-17.
  4. **Failure injection:** T1 to T6, TP-13, TP-14.
  5. **Human operations:** TP-18, TP-19, P7.
  6. **Independent review:** DR-25, before each stage closes.

  Failure injection is already a stage of its own.
- **Claim-to-evidence dashboard (review section 11).** Agreed as the next large site piece. It is the same need as R-03 C10, ~~which stays open~~ **done in E-212 (2026-11-29): the Claims and evidence page traces the 20 headline claims through all eight of the review's fields; 4 claims corrected, 9 found with no physical test (OI-260).**

## Not accepted
- None.

AI safety gate not passed; human review required (DR-25).
