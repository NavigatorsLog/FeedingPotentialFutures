# E-351 preregistration: finish the DR-93 label fix; re-answer Q-1322

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 before the fixes.

## Why
E-350's sweep covered decision files and ledger answers only. A check while answering Q-1322 found five catalog rows still using DR-93 for the pre-planting decision (now DR-107): E-274, E-290, OI-327, OI-328, REQ-034. E-350's preregistration said pages using the old label would be corrected; these were missed.

## Instrument (fixed now)
scan_E351.py: every catalog row, requirement, decision and site page; a hit is "DR-93" not inside struck text (~~ ~~ or <s>/<del>) with "plant", "precursor", "A2", "lead" or "whole-stay" within 120 characters.

## Rule
- Each hit is corrected as ~~DR-93~~ DR-107.
- Ledger answers whose cited records change are re-recorded and go to blind review.
- After the fix, the scan must return 0 hits.

## Controls
- Before the fix the scan must find the five known rows (positive).
- Uses of DR-93 for the oxygen floors (for example Q-0507, Q-1484, Q-2466, Q-1792) must not be hits (negative).

## Q-1322 (Are initial conditions justified?)
Re-answered on its merits after blind review P268 (split): the reviewer said the cited records state the starting conditions but do not justify them.
