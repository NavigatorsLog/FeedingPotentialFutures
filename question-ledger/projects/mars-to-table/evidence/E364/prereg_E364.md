# E-364 preregistration: design-basis scanner, version 2 (OI-494)

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before the scanner is written or run. Claude's choices marked [CL].

## Plain-language summary
The first scanner (E-362) raised 172 alarms and 10 were real. It paired old and new numbers by loose labels, so it raised alarms on ID numbers and on unrelated quantities that happened to share a label. Version 2 pairs each earlier-plan number with the same quantity on the bigger plan, from the files where the bigger plan was re-run, and skips ID numbers. It is tested two ways: does it find the 13 stale values we already know about, and are at least half of its alarms on today's drawings and pages real, by two blind judges?

## Instrument (fixed now)
1. **Old and new pairs, by quantity:**
   - (A) Every bigger-plan re-run file in E340 and E344 whose name, with "_P10" (and a trailing "_al", "_E344" or "_e058fmt") removed, names an existing file in the original experiment's folder. The two files are walked in step, and numeric leaves at the same path are paired.
   - (B) Every results file in the research folders that holds sibling "P9" and "P10" sections. Leaves at the same path under each are paired.
   - A pair counts when the old and new values differ by more than 0.5%.
2. **Printed forms of an old value:** 0 to 3 decimals, at least 3 significant figures. Also the value rounded to 2 significant figures, but only when the number is preceded by "about", "around", "roughly" or "~" [CL].
3. **Coincidence guard:** a printed form is dropped if it equals any value in a bigger-plan re-run file, or any registry value from E-213 onward, at the same precision.
4. **Scanning:** drawing text lines and site page text, with struck text removed and identifier numbers skipped (E-, OI-, DR-, HOLD and similar, the E-362 run-2 rule). A line counts as "labelled earlier" when it says earlier, P9, superseded, "stays on" or "until re-sized", or carries HOLD 152 to 159.

## Tests and decision rule
- **T1, recall:** on the E-362-era copy (Rev EQ drawings from superseded_RevEQ, site pages from the E-362 release commit), v2 must find at least 10 of the 13 known stale values: E-362's 10, plus E-363's 3 hand-found (PC-19's 5.2 and 9.7, PC-18's 2,300). Disclosed: the 3 hand-found values shaped rule 1(B) and the "about" rule, so they are not an independent test. Recall is reported both ways: on all 13, and on E-362's 10.
- **T2, precision:** on today's Rev ER and site, every hit goes to two blind judges, run apart, using E-362's categories. A hit is real when both say stale_as_current. Precision = real / hits, with labelled_earlier counted as correct-but-not-a-fault.
- **Decision:** v2 joins the release as a listed warning (not a block, because some values are held on purpose under HOLDs 152 to 159) only if T1 finds at least 10 of 13 AND T2 precision is at least 50%. Otherwise it stays a tool, and the result is reported.
- **Controls:** D-300's seven values must still be found on Rev ER (positive). Struck text must not be scanned (negative).
- Any real stale value both judges agree on goes to the register as a fix item, whatever the decision.

## Amendment A1 (after T1 and the hit count, before any judging; disclosed)
T1 found 9 of 13, so the decision rule already says v2 does not join the release. T2 is still run, but to save cost [CL] the two judges see a seeded random sample of 60 of the 236 current hits (seed 364), not every hit. Precision is reported with a 95% Wilson interval. The other 176 hits are listed as unjudged candidates. Stale values both judges agree on still go to the register.
