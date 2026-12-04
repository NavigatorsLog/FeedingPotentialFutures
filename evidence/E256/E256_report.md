# E-256 report: outside blind check of the hand links

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before the sample was drawn or any reviewer ran: prereg_E256.md, sha256 794272c1. Frozen: e256.py 8a50d34f, reviewer_prompt_E256.md c4468256, audit_layers_v3.json fdf40eaa.

**Verdict: PASS. The review is valid (10 of 10 planted wrong links caught), and 55 of the 60 real hand links were rated good or acceptable (rule: 51). The hand links are now "checked on a blind sample by one AI reviewer of another model". Five links are sent back.**

## Plain-language summary

- **The check.** A reviewer on a different model (Sonnet) saw 70 links without knowing which were which: 60 of my hand links and 10 that I had deliberately made wrong.
- **The decoys.** It rated all 10 wrong ones poor, so it was paying attention.
- **The real links.** It rated 55 of the 60 good or acceptable:
  - 29 of 30 from E-253, where each link has a written reason;
  - 26 of 30 from E-255, where most have none.
- **The reviewer's own picks.** Asked to pick the best general question itself, it chose the same one as me 50 times in 60, and the same area 54 times.
- **The five it rated poor go back for re-placement.** I will not simply adopt the reviewer's suggestion; the re-placement is a fresh decision, made in a later round.

## Results

| Check | Rule fixed in advance | Result |
|---|---|---|
| Validity: decoys rated poor | At least 8 of 10 | 10 of 10. VALID |
| R1: real links rated good or acceptable | At least 51 of 60 | 55 of 60 (37 good, 18 acceptable). PASS |
| By set (reported) | | E-253: 29 of 30; E-255: 26 of 30 |
| Reviewer's own pick matches mine (reported) | | Same general question 50 of 60; same area 54 of 60 |

## The five sent back

| Question | My link | Reviewer suggests | Reviewer's reason |
|---|---|---|---|
| Q-2682 "Are water demands separated by quality and use?" | G1 | G3 | It is demand accounting, not a balance |
| Q-2718 "What test or analysis would distinguish the alternatives?" | K2 | O2 | It is decision evidence, not a test control |
| Q-2591 "Are passive heat-transfer paths quantified?" | E1 | E1 | Thermal accounting rather than recomputing (inconsistent: its own pick was the link it rated poor) |
| Q-2360 "Can all crew members reach the refuge?" | J2 | M5 | It is about reach and access, not risk assessment |
| Q-0362 "Can the project identify which parts of the design are essential and which are replaceable?" | A2 | I4 | It is criticality, not scope |

## Limits

- **One reviewer from one other model, one look.** No person has checked any of this.
- **Anchoring.** The reviewer gave its own pick and its rating in one pass, so the pick may lean toward the link shown. For that reason the pick agreement is reported only.
- **"Acceptable" is generous.** 18 of the 55 passing links were rated acceptable rather than good: a better general question may exist for them.
- **A small sample.** 60 of 902 links.

## Effect on the record

- **Ledger.** audit_links.json marks the five as sent back and records the new status of the hand links.
- **Audit page.** audit.html shows the new status, with a "sent back" note on each of the five.
- **Open item.** OI-325 is narrowed to re-placing these five, re-checking the "acceptable" share, and a fairer heading rule for the 2,252 area links.
