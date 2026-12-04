# E-253 preregistration: area links by heading, and hand-assigned parents for the specific questions

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before the area blind test or any hand assignment. Christopher chose this option after E-251 and E-252 (automatic word matching failed twice).

## Design (fixed now)
- General layer: v2 unchanged (audit_layers_v2.json, identical to E-252, sha256 95364730).
- Area links: every project question whose own section headings name an area gets that area, by the E-252 heading rule (no new tuning). General-as-written questions are linked at area level only; no single parent is claimed for them. Questions whose headings name no area are listed as "area not yet assigned" this round.
- Hand parents: each of the 285 project-specific questions (the E-251 word screen) gets, by my hand, the one general question whose check, done fully, would answer it; if several, the one closest to what the question is trying to find out; if none, NOFIT, which goes to a gap list for a v3 of the general layer. Each assignment carries a reason of at most 20 words. Assigned in ID order, in one pass, without looking at the E-252 script parents.

## Claims and decision rules
- R1 Area links (mechanical, so it can be blind-tested): 40 heading-assigned questions sampled with seed 253; each shown with its assigned area and a random other area, order shuffled, key hidden outside the folder until judging ends. Pass: assigned area chosen in at least 34 of 40 (85%). Pass means area links are published; fail means they are not.
- R2 Hand parents, completeness: every one of the 285 has a valid parent or NOFIT, and a reason. Pass means they are published, labelled "assigned by hand by Claude; not yet checked by anyone else".
- Reported, not deciding: how often my hand area agrees with the heading area; how often my parent agrees with the E-252 script parent (expected low); the NOFIT list.
- This test cannot show the hand parents are right; it can show they are complete and traceable. Their maturity stays at "unchecked" until an outside reviewer checks a blind sample (held until Christopher says go).
