# E-294 dev log (Claude [CL], 2026-12-05). AI safety gate not passed; human review required (DR-25).
- Scanned review registers for findings with no fix or resolution; picked 4 that are disagreements (others are suggestions or strategy).
- Wrote and hashed prereg and classifier; ran control first (20/20), then main run (A1 174, B 206, C 13).
- Hand check of 20 A1 items, seed 294: 14 same quantity; six false matches all small integers. A1 not accepted; all 393 to OI-334.
- Checked Part A on the site; corrected harvest.html lead (fpf_e132.py) with strike-through for Mars (DR-53, DR-56).
- Glossary recheck flagged ZQXV from E-293's report; added as a local token; disclosed in the addendum.
- E-293 process note: during P132 the keys folder was restored one level too deep (ledger_keys/ledger_keys) because .k_hold already existed; fixed before scoring; reviewers' tree never held keys. Hold step now: check .k_hold does not exist first.
