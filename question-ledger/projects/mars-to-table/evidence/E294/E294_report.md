# E-294 report: discrepancy register; every known discrepancy now has an explanation or an open item (OI-333)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-05. Preregistration prereg_E294.md and classifier classify_e294.py were hashed before the classifier ran (FROZEN_HASHES_E294.txt: d55495dc, 5919b449; input copy of E-247 run1b 59cd80ad).

**Verdict: PASS by the frozen rule.** All 397 register rows end with an explanation or an open item, and the control placed all 20 planted items correctly.

The PASS is mostly bookkeeping. Only the four review findings were explained. The 393 unconfirmed drawing numbers went to a new open item, OI-334, because the hand check did not support explaining them automatically.

## In plain words

- **What the register is.** One list, register_E294.csv, holding every known disagreement between our records:
  - four findings from outside reviews that had no fix recorded;
  - the 393 drawing numbers that E-247's checker could not match to their cited sources.
- **The four review findings:**
  - three no longer hold (the old mass figure is now given as history, the menus are browsable, and the nitrogen bottles are in the hazard register);
  - one was a real error, now corrected. The robot page said every growth room has a harvest workshop, but on Mars one shared cell sits in growth room G1 (DR-53, DR-56). The old sentence is struck through, not deleted.
- **The 393 drawing numbers:**
  - 174 appear somewhere in a cited source's text;
  - 206 appear only in other records;
  - 13 appear nowhere.
- **Why the 174 are not treated as explained.** By hand I checked 20 of the 174: only 14 were the same quantity. Small whole numbers such as 3, 20 or 24 match by chance. My preset bar was 18 of 20, so they are not counted as explained. All 393 go to OI-334, to be confirmed one by one.

## Instrument (frozen)

**Part A.** Four review findings that disagree with the record and had no fix, record or resolution. I found them by a scan of R-01, R-03, R-04, R-05 and R-05-loop before the preregistration. Each was checked by hand against the current site.

**Part B.** classify_e294.py reads the text of each item's cited sources: report pages, decision records and catalog rows. Each item gets one class:

| Class | Meaning |
|---|---|
| A1 | The number appears in a cited source's text |
| B | The number appears only in another record |
| C | The number appears in no record |

## Decision rule (preregistered)

- **Yes:** if every row ends with an explanation or an open item and the control passes, then OI-333 is addressed and Q-0565 can be answered Yes.
- **A1 counts as an explanation** only if at least 18 of a seeded sample of 20 are the same quantity. Otherwise all A1 items join the open item.

## Control

20 planted items:
- 10 used a number from the cited source's own text, expected A1;
- 10 used a number found in no record, expected C.

Result: 20 of 20 placed correctly. Pass.

## Results

| Part | Rows | Disposition |
|---|---|---|
| A-1 R-01 #3, Q&A mass figure | 1 | Explained: given as history; the current roll-up is OI-270 |
| A-2 R-01 #8, menus page thin | 1 | Explained: resolved since 2026-11-26 |
| A-3 R-03 C8, nitrogen bottles | 1 | Explained: hazard rows G210 and G216 |
| A-4 R-05 F37, robot page | 1 | Corrected now (strike-through; DR-53, DR-56) |
| B, class A1 | 174 (169 mismatch, 5 gap) | OI-334 (hand sample 14 of 20, below the 18 bar) |
| B, class B | 206 (203 mismatch, 3 gap) | OI-334 |
| B, class C | 13 | OI-334 |

**The six false A1 matches** in the hand sample are below. All are whole numbers of 100 or less. This is reported, not deciding.

| Number on the drawing | Matched in the source as |
|---|---|
| 3 (cable count) | "R-03 C7" |
| 100 (kPa) | a sheet number |
| 24 | a clock time |
| 34 (% oxygen) | 34 kA |
| 20 (% slack) | a cabinet size |
| 1 (min) | other text |

**The 13 class C items:**
- 9 are D-205 cable schedule figures: 638 (four times), 527 (twice), 1,215, 3,792 and 15,115, from E-151, E-158 and E-160;
- the other 4 are D-203 366.5, D-320 155.9, and D-400 35.6 and 4.87.

These are likely calculated sums or lengths that no report prints. That is a guess, to be checked under OI-334.

## Limits (reported, not deciding)

- **Scope.** The scope of "known discrepancy" was set by me. Other disagreements may exist that no review or check has found.
- **What PASS means.** It means each row has a home, not that it is fixed. OI-334 now carries 393 unconfirmed drawing numbers.
- **Class B.** Two numbers being equal is weak evidence on its own.
- **Robot page.** The correction is one sentence. The rest of the page was read for the same error but not checked line by line.
- **Prior look.** I had seen 12 Part B items before freezing (disclosed in the preregistration).
- **Maturity 1.** One desk pass.

## Effect on records

- **New OI-334:** confirm the 393 Rev EA drawing numbers against their cited sources. Close by value-level ties (OI-314) or by hand; fix citations (class B); check the 13 class C items.
- **OI-333:** addressed by E-294.
- **Q-0565:** can be re-answered Yes within this scope.
- **harvest.html:** lead corrected for Mars.

## Addendum (same day): the glossary check caught its own test token

- **What happened.** After E-293 was published, rerunning its glossary check while building E-294 flagged "ZQXV". That fake token is planted by E-293's own control, and it now appears on the site because E-293's report names it.
- **Effect on E-293.** Its final check ran before its report page existed, so the published E-293 state would have failed its own rule on this one token.
- **Fix.** ZQXV is now listed in the glossary as a page-local test token, both in the excluded table and in the prefix table, explained as "not a record prefix". The check passes again (gloss_recheck.json). The checker itself was not changed.
