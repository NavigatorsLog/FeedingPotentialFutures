# E-345 report: the blind-review reopen queue, triaged and cleared

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The reopen queue overstated what was outstanding.** It lists every answer a blind reviewer disagreed with, and it showed 152 open entries. But 149 of those answers had already been re-answered and then agreed by both reviewers in a later packet. They had never been marked closed.
- **Those 149 are now closed by a written rule, and checked two ways.**
  - In a random sample of 10, every reviewer objection was actually addressed.
  - All 149 carry an agreeing two-reviewer review from a later packet.
- **Three entries were genuinely open,** meaning the published answer was still the one the reviewers rejected. I re-answered them, and both reviewers agreed with each:
  - **Q-2660** (which uncertainties need a specialist) moves from Yes to No. The claims page names a reviewing discipline for each of the 20 headline claims, but nothing does for the open holds or model inputs (fix OI-266). The first re-answer said "no list" at all, which was also wrong, and a reviewer caught it.
  - **Q-1117** (test results update the models) moves from N/A to No. A test programme is planned, so having no results yet means the practice isn't shown (fix OI-349; the OI-445 pattern).
  - **Q-0006** (a qualified reviewer has checked the work) stays No, with its fix moved to OI-369 (naming qualified human reviewers).
- **Open now: 1.** That is Q-1076, a second look from the last packet (P260).

## Method and controls
| Step | Result |
|---|---|
| Rule (preregistered): an entry is superseded if the answer, basis or fix differs from what its packet reviewed | v1: 149 superseded, 3 open, 0 missing |
| C1: Q-1721 (P248), Q-1061 (P252), Q-0359 (P257) must be superseded | PASS |
| C2 decoy: Q-0006 (P256), untouched, must be open | PASS |
| Weakness found in my rule: any basis change counted, including a bracketed re-record note | v2 (post hoc) ignores those notes: same 149 and 3 |
| Seed-345 sample of 10 superseded entries checked by hand against the reviewers' reasons | 10 of 10 addressed |
| Every superseded answer reviewed "agree" by both models in a later packet | 149 of 149 |

## Ledger
- **Ledger PASS:** Yes 857, No 2,172, N/A 126.
- **Blind review:** P259 (3 first looks; Q-2660 split, then re-answered) and P260 (1 first look). Every decoy was caught.

## Maturity
One look (maturity 1).
