# E-363: earlier-plan oxygen and water values corrected; drawing revision Rev ER

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
This release fixes the old crop-plan numbers E-362 found, except the D-300 water table, which waits for a full redraw. It fixes three more that I found by hand.
- **D-310's oxygen note** now says 15.56 kg/d, matching the table printed on the same sheet. It used to say 14.76.
- **D-100's 0.036 kg/h** is now labelled for what it is: the peak hourly oxygen the habitat must remove, after the crew's use and residue burning.
- **D-300's water table** is now marked "earlier plan (HOLD 154)" on the sheet itself.
- **On the site:**
  - claim PC-19 gives 15.56 kg/d of oxygen;
  - the answers page gives the pressure-vessel mass as +42.0 t;
  - PC-18 gives about 2,500 kg of water a day;
  - PC-19 gives the habitat's oxygen top-up as 4.7 kg/d, or 9.4 kg/d with a room lost.

  Old values are struck or labelled, not deleted.

The 25 reviewed answers that cite a changed sheet were rechecked and went to blind review; both reviewers agreed with all 25. The standing deep sheet check ran on the three changed sheets and found two real gaps, now open items: how the fruiting crops get pollinated (OI-499), and what water the Earth twin is fed (OI-500).

One correction to E-362: the D-300 water figures were not undeclared. ~~D-001~~ D-005 already said they stay on the earlier basis under HOLD 154 (E-364 correction: I first named the wrong sheet). D-300 just didn't say so itself.

One decision is yours: which arm of the sheet check to keep (see the end).

## What was frozen
- prereg_E363.md: frozen as 268ac4c4 before any change. Amendment A1, written after reading ~~D-001~~ D-005 (the frozen text says D-001; the note is on D-005) and before any build, adds the D-300 label.
- Rev ER was built from draw_eq.py by counted, exact replacements (patch_er.py). Build command: `M2T_INK=1 M2T_NUDGES=E340/nudges_EM.json python3 draw_er.py revER`. Input hashes are in build_hashes_pre.txt.
- Site edits were made by counted replacements (site_fix.py), with every new value read from its source file.

## Results against the decision rules

| Rule | Result |
|---|---|
| 1. Each new value equals its source | PASS: 15.56 and 2,512 kg/d (E-340), 4.7 and 9.4 kg/d (E-217), 42.0 t (D-400). The script stops on any mismatch. |
| 2. Only the intended sheets change | Control first: a Rev EQ rebuild reproduced all 53 published sheet records. Rev ER differs on D-100, D-300 and D-310 as intended. It also differs on D-001 (the revision index), D-005 (HOLD 154 now lists D-300) and D-006 (history row). D-001 and D-006 hold the revision history the rule allowed; D-005's change was not on the frozen list. All are mechanical consequences of the edits, and the D-005 one is disclosed as a deviation [CL]. |
| 3. Drawing checks D1 to D20 | PASS, after three layout fixes. The longer wording first pushed notes into the title block on D-100 and D-310, and overran the D-300 table title and the D-001 history row. All were shortened to fit. Also, the title-block date first stayed at 2026-12-09 and was corrected. |
| 4. Deep sheet check, runbook v2 | Ran on D-300, D-310 and D-100; results below. |
| 5. E-362 scanner on the new revision | D-310's 14.76 and the answers page's 31.5 are gone. PC-19's 14.76 is still found, because the corrected text keeps it labelled "earlier plan"; the scanner itself flags it as labelled. As written, the rule is met for 2 of 3. D-300's values are still found, as the positive control requires. |
| 6. Hand-found values | 3 (PC-19's 5.2 and 9.7 kg/d, PC-18's 2,300 kg/d). The scanner could not see them because they were never in its registry. This is a lower bound on what it misses, not a rate. |

## Answers rechecked
25 answers cite a sheet or hold record that changed. None quotes the changed wording; I checked each one. All were re-recorded unchanged, with a note saying what changed.

Blind review packets P273 and P274: both accepted, all 25 agreed by both reviewers, and both reviewers caught the decoy in each packet. No reopen entries. Ledger check PASS.

## Deep sheet check (runbook v2), D-300, D-310, D-100

| Sheet | Method arm: needs / both judges not covered | Plain arm: needs / both not covered | Split |
|---|---|---|---|
| D-300 | 6 / 1 | 7 / 0 | 3 (all method arm) |
| D-310 | 4 / 0 | 7 / 1 | 0 |
| D-100 | 2 / 0 | 7 / 0 | 0 |

- The judges agreed on 30 of 33 verdicts. Split rate on "not covered": 3 of 33 (9%). Nothing was flagged as invented.
- Promoted (both judges): OI-499 (pollination, plain arm, D-310) and OI-500 (Earth-twin supply water, method arm, D-300).
- Quarantined (judges split): the weekly ion analysis method and sample point; proof that the condensate UV keeps its dose; cleanliness, flushing and storage of the loops before use.
- Cost: the method arm used about twice the tokens of the plain arm (about 264,000 against 138,000).

## Decision for Christopher: the six-sheet review point
The runbook says that after three more revised sheets, if the method arm's not-covered total over all six sheets is not above the plain arm's, drop the method arm; if it is above, drop the plain arm.

- **As first reported** (E-357 with one judge, plus this run): method 8, plain 6. Drop the plain arm.
- **On two-judge counts throughout** (DR-114; E-357's second judge struck four of the method arm's finds and two of the plain arm's): method 4, plain 4. Drop the method arm.

The rule was written before DR-114 and does not say which counts to use. I saw the numbers before noticing the ambiguity, so I am not choosing. Both arms continue until you decide.

## Limits
- The D-300 water table still shows earlier-plan values. It is now labelled, but not redrawn (OI-497).
- OI-495's oxygen balance table is still to do.
- The three hand-found values show that the scanner misses things. How many it misses is unknown.
