# E-256 preregistration: outside blind check of the hand links

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before the sample was drawn or any reviewer ran. Christopher: "Continue" after I said the outside check was held until he said go.

## Design (fixed now)
- Instrument: one reviewer agent on a different model from me (Sonnet). It is told not to open any files and judges only from the packet. Prompt: reviewer_prompt_E256.md. General layer v3 (fdf40eaa).
- Sample (seed 256): 30 hand links from E-253 and 30 from E-255.
- Decoys: 10 further hand-linked questions, shown with a deliberately wrong link (a random general question from another area). The 70 items are shuffled and the key is held outside the folder until scoring.
- For each item the reviewer gives its own best pick from the 71, a rating of the shown link (good, acceptable or poor), and a reason for any poor rating. Because pick and rating come in one pass, the pick may be anchored by the shown link; this is disclosed and the pick does not decide the verdict.

## Decision rules
- Validity: the reviewer rates at least 8 of the 10 decoys "poor". If not, the review is void and nothing changes.
- R1: the shown link is rated good or acceptable for at least 51 of the 60 real links (85%).
  - Pass: the hand links rise from "not checked by anyone else" to "checked on a blind sample by one AI reviewer of another model" (screen maturity, one outside look).
  - Fail: they stay unchecked, and every real link rated poor is sent back for re-placement.
- Either way, each real link rated poor is re-placed in a later round (the reviewer's pick is not adopted automatically).
- Reported: the rate by set (E-253 against E-255), the reviewer's own pick agreeing with mine (same parent, same area), and the list of poor ratings with reasons.
