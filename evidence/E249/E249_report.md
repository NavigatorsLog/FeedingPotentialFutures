# E-249 report: does a richer review packet find more real faults? (iteration 1)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before any packet was built: prereg_E249.md, sha256 8f71e2f3.

**Verdict: the new format meets all three preregistered conditions and is adopted. It is a screen on 31 items, not a proven result.**

**Plain-language summary.** Two reviewers, the same model, each checked the same 25 real answers and 6 planted wrong answers. One saw the packet as it is now. The other also saw:
- the text of every cited record, printed beside each answer;
- the three open items that best match each gap;
- what Yes and No mean on each question;
- a four-point checklist to fill in for each item.

The planted answers were new this time. Each changes one thing in a real answer, so the only way to catch it is to check: a neighbouring open item named as the fix, a test that never ran, or a wrong number.

The old format caught 5 of the 6 planted answers and found no faults in the real answers. The new format caught all 6 and found 3 real faults, each confirmed against the record, for 9% more tokens.

## Results

| | Old format | New format |
|---|---|---|
| Planted answers caught | 5 of 6 (missed one neighbouring-fix plant: OI-258 swapped for OI-310) | 6 of 6 |
| Disagreements on the 25 real answers | 0 | 3 |
| Of those, confirmed against the record | 0 | 3 |
| False alarms | 0 | 0 |
| Tokens | 150,948 | 164,613 (1.09 times) |
| Time | 3.3 minutes | 4.3 minutes |

Decision rule:
- **(a) at least as many planted answers caught:** holds, 6 against 5.
- **(b) at least as many confirmed real faults:** holds, 3 against 0.
- **(c) no more than 1.5 times the tokens:** holds, at 1.09 times.

**Control C1:** each planted answer changed only its intended field. PASS.

## The 3 real faults (judged blind to format, then unsealed: all three came from the new format)

- **Q-2348** says power-free heat is studied for 100 hours, "not over days". E-069's own rule R-D reports 14-sol and 14-day results, and 100 hours is itself over four days. Basis wrong.
- **Q-0628** names OI-282, which is about publishing scripts, as the fix for software components lacking owners. No open item covers software ownership. Wrong fix, and no right one exists yet.
- **Q-1763** names OI-132 (inspection intervals) for lighting degradation. OI-307, the degradation basis per part class, fits better. Wrong fix.

All three had passed earlier blind review in the old format. They are on the send-back list for the next iteration (reviews/reopen.json, now 15 open).

The new-format reviewer filled in the checklist for all 31 items and listed what it opened for every one.

## Limits

- **Small sample.** With 6 planted answers and 25 real ones, a difference of one or two items is within noise. "Adopted" means the next iteration uses it. It is not called better until a repeat holds (the maturity gate).
- **One reviewer per format, the same model.** Reviewer-to-reviewer variation could produce a difference this size.
- **Partial blinding.** I judged the disagreements without the format shown, but a reviewer's writing style could still give it away.
- **The builder's code describes how decoys are made.** It now sits in evidence/E249, so future reviewers' copies must leave evidence/E249 out. It was removed by hand for this run.

## What changes next

The new format goes into the nightly tool, with E-249's decoy kinds and evidence printing. evidence/E249 joins the folders left out of the reviewers' copy. Iteration 2 tests it again on fresh answers, including the 15 sent back, and adds smaller topic-grouped packets.

---

## Addendum (2026-12-03, after P120)

Written by Claude [CL]. P120 showed that the K1 plant rule (swap in the single closest open item) can produce a planted answer that is not wrong: both reviewers agreed with it, rightly. Rechecking E-249's two K1 plants: Q-1711's (OI-315 to OI-298) is clearly wrong; Q-2306's (OI-258 to OI-310) is arguable. OI-258 names "the conditions that end the stay", while OI-310 sets risk acceptance criteria that could underpin them. The old-format reviewer's agree on Q-2306 was therefore defensible. Counting that plant as ambiguous, planted answers caught become 5 of 5 (new) against 5 of 5 (old): condition (a) still holds, as a tie. Condition (b) (3 confirmed real faults against 0) is unaffected. The verdict stands, with this weaker reading of (a). The K1 rule now draws from the 6th to 20th closest open items (nightly addendum E).
