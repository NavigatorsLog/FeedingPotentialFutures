# E-250 preregistration: does grouping a review packet by topic help? (iteration 2)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03, before any packet was generated or read. The test comes from the review-presentation plan (change 6), and Christopher said "Continue" [CBH].

Plain-language summary: two reviewers check the same 24 answers and the same 6 planted wrong answers, both in the format E-249 adopted. One gets the items in random order, as now. The other gets them in three topic groups, so related answers sit side by side and the shared records are read once. We count which catches more planted answers and finds more real faults, and at what cost.

## Instrument (frozen with this file)

| File | sha256 |
|---|---|
| e250_packets.py (builds both packets, seed 250) | 9c8f13ea68ffa9e71afb270b9feea31eb490ed6875bfefa82777ee36f114d3bd |
| question-ledger/tools/review_format.py (the adopted format, K1 rank band 6 to 20) | 0288cb61ec595b96bb39b73fc8fcd57bcb5736366ee2e384799f7caebcedf565 |
| prompt_A.md (random order) | 06866894c4b85f90743ae13e11cf1af1aa55f192223269fbbf1c54bbd7cde27c |
| prompt_B.md (topic groups: the same text plus one paragraph on working group by group) | 63763c2d983257d6d3f215166a49dc50dc562852030901298acc264f563da744 |
| score_e250.py (the E-249 scorer, paths changed) | 29038311becbae407ff00a321a67c185e7d6a7c67e6b5d90e51719989edf52f6 |

Sample: 24 reviewed answers, excluding those already read in E-249 and those on the send-back list. Planted answers: 2 of each kind (K1, K2, K3), each from a question outside the 24.

Reviewers: one Opus reviewer per arm, each in its own stripped copy of the repository (nightly.py review_tree, with evidence/E249 and evidence/E250 removed), neither told that another arm exists.

Independent unit: one item read in one arm. Fair baseline: arm A on the same items.

## Measures

The same four as E-249:
1. planted answers caught;
2. real faults confirmed, judged by me from a merged, shuffled list without the arm shown;
3. false alarms;
4. tokens.

## Decision rule (fixed now)

Adopt topic grouping in the nightly tool if all three hold:
- (a) B catches at least as many planted answers as A;
- (b) B finds at least as many confirmed real faults;
- (c) B uses no more than 1.2 times A's tokens.

Grouping should not cost more, so the token bar is tighter than E-249's.

If (a) and (b) tie and (c) holds, grouping is neutral: keep random order (no change without a gain). If (a) or (b) favours A, do not adopt.

With 6 planted answers and 24 real ones, this is a screen, not a statistical test.

## Control

- **C1:** each planted answer changes only the field its kind changes. Checked by the builder (E250_decoy_control.json) before the reviewers run.

Reported either way.
