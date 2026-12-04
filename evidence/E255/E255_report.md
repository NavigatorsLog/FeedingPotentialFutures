# E-255 report: hand placement of the 618 unplaced questions

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before the list was built or any placement made: prereg_E255.md, sha256 7e08ffe0. Frozen: e255.py dee459bf, audit_layers_v3.json fdf40eaa.

**Verdict: PUBLISHED at screen maturity. Every question in the ledger is now linked: 903 by hand to a single general question, 2,252 by heading to an area. The consistency control passed, but it is weaker than planned (see Limits).**

## Plain-language summary

- **Placement.** The 618 questions that headings could not place each now sit under one of the 71 general questions. I placed them by hand, mixed with 30 questions I had already placed in E-253 and shown without their earlier answer.
- **The control.** I put all 30 control questions where I had put them before (30 of 30; the rule needed 24).
- **One question had nothing to sit under:** Q-2712, "Why is it No?", a follow-up whose subject depends on an earlier question.
- **What the 30 of 30 shows.** It shows I am consistent. It does not show I am right, and part of it is memory: this was the same session as E-253, and I recognized several of the control questions. The links stay labelled "placed by hand by Claude; not checked by anyone else" until an outside reviewer checks a blind sample.

## Results

| Check | Rule fixed in advance | Result |
|---|---|---|
| R1 Completeness | All 618 placed or NOFIT | 617 placed, 1 NOFIT. PASS |
| R2 Consistency on 30 controls | At least 24 of 30 same parent | 30 of 30 same parent, 30 of 30 same area. PASS |

**The 617 by area:**

| Area | Questions |
|---|---|
| I (operating modes and resilience) | 105 |
| G (inputs, outputs and balances) | 77 |
| H (subsystems, materials and interfaces) | 46 |
| J (safety, hazards and risk) | 44 |
| Q (governance, release and decisions) | 40 |
| D (evidence and provenance) | 38 |
| C (configuration, baselines and change) | 37 |
| M (people, operations and maintenance) | 32 |
| K (testing, verification and validation) | 29 |
| A (purpose and scope) | 28 |
| F (models, estimates and simulations) | 27 |
| L (uncertainty and sensitivity) | 27 |
| B (requirements and acceptance) | 24 |
| O (alternatives and trade studies) | 21 |
| E (calculations and first principles) | 18 |
| P (claims and communication) | 18 |
| N (software, data and tools) | 3 |
| R (documentation and navigation) | 3 |

## Limits

- **Memory inflates the control.** E-253 and E-255 were placed by the same rater in the same session, about an hour apart. Some control questions are distinctive ("M1 — Reduced...", "Is the demonstrator's intended purpose explicitly defined?") and I recognized them. Two raters, or a gap of days, would test consistency more fairly.
- **No reasons for most placements.** To save tokens, the 617 carry no written reason; the preregistration allowed this where the fit is plain from the two texts. A reader can judge each link from the two texts side by side on the audit page.
- **One inconsistency I noticed while placing.** Two questions about emergency supplies being physically reachable went to different general questions: one to M5 (access) and one to I4 (single points of failure). Both are defensible. I left them as placed rather than edit after the fact.
- **Not checked for correctness.** None of this shows the links are right. That needs an outside reviewer on a blind sample (OI-325, held until Christopher says go).

## Effect on the record

- **Ledger.** audit_links.json holds 903 hand links and 2,252 area links, and none are unassigned.
- **Audit page.** audit.html shows every hand-linked question under its general question.
- **Open item.** OI-325 is narrowed to the outside check of a blind sample of the 903 hand links, and to a fairer heading rule for the 2,252 area links.
