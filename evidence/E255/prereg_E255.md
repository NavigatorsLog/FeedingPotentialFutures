# E-255 preregistration: hand placement of the 618 unplaced questions, with a consistency control

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, before the list was built or any placement made. Christopher: "Continue with recommendation" (hand placement, after E-251, E-252 and E-254 showed headings and shared words are too weak).

## Design (fixed now)
- General layer v3 (71 questions; audit_layers_v3.json, identical to E-254, sha256 fdf40eaa).
- The 618 questions marked "unassigned" in audit_links.json each get, by my hand, one general question: the one whose check, done fully, would answer it. If none fits, NOFIT with a reason. A reason is optional where the fit is plain from the two texts (to keep the token cost down), and required for NOFIT.
- Control: 30 questions I already linked by hand in E-253 (seed 255) are mixed into the list in random order. Items are shown by number and text only, with no ID and no earlier parent; the key is held outside the folder until placing ends.

## Claims and decision rules
- R1 Completeness: every one of the 618 has a valid general question or NOFIT.
- R2 Consistency (within one rater): on the 30 controls, my new parent matches my E-253 parent for at least 24 of 30 (80%).
  - Pass: the 618 new parents and the 285 earlier ones are published as single parents, labelled "placed by hand by Claude; not checked by anyone else".
  - Fail: both sets are published at area level only, provided the areas match for at least 27 of 30 (90%). If even that fails, nothing new is published.
- Reported: same-area agreement on the controls; which controls changed and how; counts by area; the NOFIT list (it feeds a v4).
- Within-rater agreement shows the links are repeatable, not that they are right. An outside check of a blind sample is still needed (held).
