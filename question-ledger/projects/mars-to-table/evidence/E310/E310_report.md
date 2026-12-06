# E-310 report: can a frozen word-overlap screen find ledger answers that point to the wrong open item?

AI safety gate not yet passed; human review required (DR-25). Desk experiment by Claude [CL], 2026-12-06. Preregistration hashed before any output existed (prereg_E310.md 99ba1007).

**Verdict: FAIL.** The screen is dropped. But the blind review behind the test turned up a bigger problem than the screen was meant to catch.

## Plain-language summary

- **The question:** every No answer in the ledger names an open item meant to fix its gap. Blind reviewers kept finding answers whose item does not fit. Could a cheap automatic rule find them?
- **The screen passed its practice test:** it caught 8 of the 11 known mistakes and wrongly flagged 2 of 11 known-good pointers.
- **It failed the real test.** Two blind reviewers checked 20 flagged and 20 unflagged answers, mixed together, plus 4 planted wrong ones. Both reviewers caught all 4 planted wrong ones.
  - Flagged answers had a wrong pointer 6 times in 20 (30%); unflagged ones 2 times in 20 (10%).
  - That difference could be chance at this sample size, so the screen is dropped as the preregistration says.
- **The bigger finding:** together, the sample suggests that roughly one No answer in six points to the wrong open item.
  - That's a rough estimate. Weighting the two groups by their size gives about 17%, but with only 40 items checked the true rate could be well above or below that.
  - Whether to sweep all 2,152 No answers that name an open item is now a decision (OI-345).
- **Fixed now:** the 8 wrong pointers found. Two had no fitting open item at all: Q-1129 (comparing modular and integrated designs; OI-344 added) and, as the follow-up review showed, Q-0740 (alternative tools; OI-346 added).

## Rules

| Rule | Result |
|---|---|
| K calibration: flags at least half the known-wrong pairs, at most a fifth of the known-right | PASS: 8 of 11 and 2 of 11 (18%) |
| Reviewers count only if they catch at least 3 of 4 decoys | Both counted: opus 4 of 4, sonnet 4 of 4 |
| R flagged wrong-pointer rate exceeds unflagged, one-sided Fisher p < 0.05 | **FAIL**: 6 of 20 (30%, Wilson 95% 15 to 52%) against 2 of 20 (10%, 3 to 30%); p = 0.118 |
| Reviewer agreement (reported, no pass mark) | 36 of 44 |

Disclosures:
1. The known-right labels are pointers I chose when correcting those answers, and I reworded their reasons in the new item's terms. That flatters the screen's calibration. The blind test does not share this bias.
2. The frozen scoring script crashed when printing its result, because a numpy true/false value cannot be written as JSON. A copy with only the print line changed produced the numbers above (e310_score_printfix.py; the diff is that one line).

## Corrections made (each goes to normal blind review)

| Question | Was | Now |
|---|---|---|
| Q-2175 restoring production in time | OI-293 | OI-265 (day-by-day food model) |
| Q-0949 documented reasons for tool choices | OI-298 | OI-324 (software register); reviewers split with OI-291, OI-324 chosen [CL] |
| Q-0740 alternative tools for critical work | OI-282 | ~~OI-291 (model credibility files)~~ OI-346 (new): blind review P165 found OI-291 does not name alternative tools |
| Q-0732 every software tool identified | OI-282 | OI-324 |
| Q-2576 emergency generation independent of normal | OI-285 | OI-128 (backup source independence) |
| Q-2323 protecting emergency food | OI-296 | OI-301 (stores and consumables) |
| Q-1129 modular against integrated architectures | OI-288 | OI-344 (new) |
| Q-2370 an emergency starting inside the refuge | OI-258 | OI-311 (fire and escape scenarios) |

## Decision for Christopher (OI-345)

- **A. Sweep every No answer that names an open item (2,152) [CL recommended].** Batches of about 44, each with two blind reviewers and planted wrong answers, correcting as we go. It costs about 50 review rounds of time and computing, and no money.
- **B. Sweep only the 791 flagged answers.** Cheaper, but on this evidence the flag barely separates the two groups, so it would miss most wrong pointers among the unflagged.
- **C. No sweep.** The second looks in each review packet keep catching one or two at a time.

## Files

prereg_E310.md, e310_flag.py, scores_E310.json, e310_sample.py, key_E310.json, e310_score.py, e310_score_printfix.py, e310_verdicts_opus.json, e310_verdicts_sonnet.json, score_E310.txt, FROZEN_HASHES_E310.txt.
