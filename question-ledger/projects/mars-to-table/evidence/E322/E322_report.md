# E-322 report: walkthrough fixes from outside review R-11

Date 2026-12-07. Built by Claude [CL] under DR-101, from outside review R-11. AI safety gate not yet passed; human review required (DR-25). Checklist frozen before building (prereg_E322.md bd313f07); scripts and page hashed before the test run.

Verdict: PASS (first attempt).

## Plain-language summary
An outside review of the walkthrough found that module 2 still called itself module 1 in places, and that the drawing problems found while building it were not shown anywhere in the walkthrough. Both are fixed. Parts touched by an open drawing question (OI-417) now carry a red ring, their panel explains the question and links to it, and each module lists its open drawing questions. Off-sheet ends can be followed to the matching part in the other module. A table lists every connection as text, for anyone not using the 3D view, and the panel is announced to screen readers. Every part now says plainly that its ratings, size and material are not established in the reviewed records, rather than showing nothing.

## Checklist
| Check | Result |
|---|---|
| B1 title and heading name the module; module 2's scope note is correct | PASS on both modules |
| B2 every drawing question names parts present in its module and cites OI-417; every named part is marked and its panel explains it | PASS: module 1, 3 questions on 8 parts; module 2, 3 questions on 15 parts |
| B3 validator rejects a planted question naming a part not in the module | PASS |
| B4 connections table, one row per record | PASS: 48 and 98 rows |
| B5 off-sheet ends open the other module at the matching part | PASS: D-310 (HX-Gn) opens module 2 at HX-Gn; D-300 (TK-CD-Gn) opens module 1 at TK-CD-Gn |
| B6 "not established in the reviewed records" on every part; panel announced; canvas labelled | PASS |
| B7 regression, E-321 checks on both modules | PASS |

## Not done here (OI-418)
Ratings, sizes and materials where the record holds them, operating modes, one view across all systems, a formal data schema, and tests on real phones, other browsers and a screen reader.
