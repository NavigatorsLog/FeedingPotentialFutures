# E-253 report: area links by heading, and hand-assigned parents for the specific questions

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before the area blind test or any hand assignment: prereg_E253.md, sha256 abb918e9. Frozen: e253.py 268aaaa7, audit_layers_v2.json 95364730. Christopher chose this option after E-251 and E-252.

**Verdict: PUBLISHED at screen maturity, with one deviation (addendum A). The general audit page is live with all three layers linked.**

## Plain-language summary

- **The 285 project-specific questions** (the ones like "340 or 355 m²?") each now sit under one general question, chosen by hand with a short reason. Two had no fitting general question, and they are now listed as gaps:
  - software that fails safely on bad or missing input;
  - access for people with limited mobility.
- **The other questions** are placed by the area their own section heading names. This passed a blind check at 34 of 40, the exact threshold.
- **A defect found afterwards.** The heading rule files any heading containing "required" (such as "Required investigation") under Requirements. That put 181 questions in the wrong area. I left those 181 unplaced rather than publish links I know are wrong, a deviation recorded in addendum A.
- **Net result:**
  - 285 questions linked by hand;
  - 2,252 placed by area;
  - 618 not yet placed.
- **The trace runs four layers deep:** area, then general question, then project question, then answer. A question's ID opens its evidence.

## Results

| Check | Rule fixed in advance | Result |
|---|---|---|
| R1 Area links, blind (40 pairs, assigned area against a random area) | At least 34 of 40 | 34 of 40. PASS (at the threshold) |
| R2 Hand parents complete (valid parent or NOFIT, with a reason) | All 285 | 285 of 285 (283 parents, 2 NOFIT). PASS |

**Reported, not deciding:**
- My hand area agreed with the heading area for 34 of 221 questions. That disagreement is what exposed the "required" trap.
- My hand parent agreed with the E-252 script's parent for 23 of 285, which confirms that word matching was not finding what the questions ask.
- Most hand parents fall under operating modes and resilience (85) and inputs, outputs and balances (42). These are failure and reserve questions.

## Limits

- **Unchecked hand links.** All 285 were made by me, in one pass. This test shows they are complete and each has a stated reason; it does not show they are right. They stay labelled "not yet checked by anyone else" until a blind sample is checked by an outside reviewer (held until Christopher says go).
- **Weak area evidence.** The area links passed at exactly the threshold, and a word trap was found afterwards, so they stay at screen maturity. They are not reused for new work until the heading rule is fixed (OI-325).
- **618 questions still unplaced.**

## What is published

- **audit.html.** Areas, the 69 general questions (also as a standalone list to use on another project), the hand-linked project questions with their answers and reasons, the area-level lists, the gap list and the unplaced list.
- **The ledger files** question-ledger/ledger/audit_layers.json and audit_links.json.
