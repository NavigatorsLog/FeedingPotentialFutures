# E-316 preregistration: walkthrough phase 0, connection extraction v2

Date 2026-12-07. Follows E-315 (FAIL: D-300 carries the condensate return across a gap by a "to TK-NS-Gn" label and a shared line id). Build route decided by Christopher 2026-12-07: built here, finished files committed to the site (DR-101 addendum). Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Instrument v2 (frozen before any output)
extract_E316.py runs the Rev EG generator (hashes as in E-315) with Sheet.sym, Sheet.line and Sheet.t wrapped, for sheets D-300 and D-310. Joins, in order:
1. a line end within 0.15 in of a symbol's box joins that symbol (as E-315);
2. a line end within 0.03 in of another line joins that line (as E-315);
3. new, shared id: a loose end of a line with a non-empty id joins every other line with the same id that also has a loose end [CL];
4. new, label: a text of role "ref" reading "to X", within 0.3 in of a loose end, where X is a symbol tag on the same sheet, joins that line to X [CL].
Every join made by rule 3 or 4 is listed with its rule. Every connection stays "derived from drawing geometry, not reviewed".

## Fixed truths (written from notes before running)
Regression (seen in E-315, so not evidence of generality): K1 P-CD-Gn through UV-CD-Gn to TK-NS-Gn on CD-Gn-02; K2 LCV-SP-208 to TK-W-RES; K3 P-W-RES through CV-W-RES to a water line.
Fresh, from D-310's notes (its geometry not yet extracted): F1 FN-Gn-A joins BDD-Gn-A; F2 FN-Gn-B joins BDD-Gn-B ("each with its own backdraft damper"); F3 both FN-Gn-A and FN-Gn-B reach HX-Gn over air lines ("move air through both coil bodies"), other symbols allowed between.

## Decision rules
- R1 coverage: every equipment tag on D-300 and D-310 (as E-315's rule) appears as an extracted symbol tag. Pass: 100% on both.
- R2: K1, K2, K3, F1, F2 and F3 all reproduced.
- R3 decoys: DA, a copy with the tank-end CD-Gn-02 segment renamed CD-Gn-99 and the "to TK-NS-Gn" label removed, must fail K1; DB, a copy with BDD-Gn-A not drawn, must miss BDD-Gn-A in R1 and fail F1.
- R4 reported, no pass mark: joins added by rules 3 and 4, and loose ends left, per sheet.
- PASS only if R1, R2 and R3 pass. Reported either way.

## What a PASS allows
Building the first walkthrough module (one growth module's water and air loops) from the extracted registers, each connection labelled "from drawing geometry, not reviewed", with the rule 3 and 4 joins and loose ends listed for review.
