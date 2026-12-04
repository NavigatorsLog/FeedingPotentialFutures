# E-250 report: does grouping a review packet by topic help? (iteration 2)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before any packet was built: prereg_E250.md, sha256 34f92485.

**Verdict: NEUTRAL. The packet stays in random order.**

**Plain-language summary.** Two reviewers checked the same 24 answers and 6 planted wrong answers, both in the format adopted after E-249. One had the items in random order; the other had them in three topic groups.
- Both caught all 6 planted answers.
- Both found the same 2 real faults.
- The grouped packet cost 17% more tokens.

Under the rule fixed beforehand, a tie means no change.

The useful by-product is a second look at the E-249 format: both reviewers caught every planted answer, including the reworked neighbouring-fix kind, and both found real faults that earlier reviews had passed.

## Results

| | A: random order | B: topic groups |
|---|---|---|
| Planted answers caught | 6 of 6 | 6 of 6 |
| Disagreements on the 24 real answers | 2 | 2 |
| Confirmed against the record | 2 (the same two) | 2 (the same two) |
| False alarms | 0 | 0 |
| Tokens | 155,341 | 181,704 (1.17 times) |
| Time | 3.3 minutes | 4.2 minutes |

Decision rule:
- **(a) B catches at least as many planted answers as A:** tie, 6 against 6.
- **(b) B finds at least as many confirmed real faults:** tie, 2 against 2.
- **(c) B uses no more than 1.2 times A's tokens:** holds, at 1.17.

Rule for a tie: grouping is neutral, so random order is kept.

**Control C1:** each planted answer changed only its intended field. PASS.

## The 2 real faults (judged blind to arm; each was found by both arms)

- **Q-2471** says restart currents are included and switching transients are not, which is accurate, but it names OI-285 (recovery times) as the fix. OI-302 names switching transients on transfer and restart (E-184).
- **Q-2458** says nutrition in emergency operation is not assessed. Its fix is OI-296 (rebuilding the reserve); OI-301 names the nutritional sufficiency of the 2.0 t reserve. Arm A also noted that emergency energy (kcal) is assessed (E-220, E-199), so "not assessed" is too broad.

Both had passed earlier blind review in the old format. Both are on the send-back list, now 8 open: 4 from P119 and P120, 2 from P121 and these 2. An earlier status line gave 4 when 6 were already open; corrected here.

## Limits

- **Small sample.** 30 items, one Opus reviewer per arm.
- **Weak grouping.** The automatic groups were loose; their labels came out as common words ("been, underlying, can, units"), so this tests crude grouping, not good grouping. A grouping by subsystem from the question headings might do better, but that would be a new test, not a reason to reopen this one.
- **Same model.** Two reviewers of the same model finding the same two faults is agreement within one maker, not independent confirmation.

## What it adds to E-249

The adopted format now has two looks. In E-249 the new format caught 6 of 6 planted answers and 3 real faults. In E-250 both arms caught 6 of 6 planted answers and 2 real faults. All the reviewers were from one maker, so the format's maturity rises within AI review only.
