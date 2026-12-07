# E-312 report: a follow-up branch on No answers (pilot)

Date: 2026-12-06. Idea: Christopher ("if no - why no - and what can be done to improve it - instead of the question simply ending"; questions as nodes of a nervous system). Pilot design by Claude [CL].
AI safety gate not yet passed; human review required (DR-25).

Verdict: PARTIAL (by the rule written before review).

## Plain-language summary
A No answer in the ledger says what kind of gap it is and names an open item, then stops. E-312 tried adding five short follow-up fields to 42 No answers: why the gap is still open, what would make it Yes, the smallest next step (who, and whether it costs money), what it links to, and when to look again. Two blind AI reviewers judged both versions.

The branch did what it was meant to do: no current answer stated a checkable condition for Yes or a concrete next step, and every extended answer did (both reviewers, 0% against 100%). It missed the accuracy bar with one reviewer: opus found something the records do not support in 10 of the 42 extended answers (76%, bar 90%); sonnet found 2 (95%). Of opus's 10, 4 were errors already in the existing answer that the branch carried along, and 6 were slips by the writer (a wrong reviewer name, a test procedure described wrongly, a miscounted folder). So the branch is worth having, but only with the same blind check every ledger answer already gets.

The review also caught four published ledger answers whose reason was wrong. They were corrected and sent through blind review.

## Instrument, frozen before writing and before review
- prereg_E312.md, sample_E312.py and the sample (hashes in FROZEN_HASHES_E312.txt) before writing; build_review_E312.py, score_E312.py and the reviewer instructions frozen before any review; the writer's output hashed before the review set was built.
- Sample: Q-0006 and Q-0007 (Christopher's examples) plus 40 No answers drawn with seed 312 from the 2,166 at release 2026-12-06-RevEG-E-311.
- Writer: one Claude subagent, fixed template, working from a copy of the repository without the ledger's working files. It did not see the drafts of Q-0006 and Q-0007 written earlier in chat.
- Review: two blind reviewers (opus, sonnet) each judged 88 entries in a shuffled order (42 current answers, 42 extended, 4 planted decoys with a vague condition and "Complete OI-n" as the step). C1 checkable condition for Yes; C2 concrete next step beyond the open item; C3 anything the repository does not support. The answer key was held outside the reviewers' reach.

## Result (reported as it landed)
| | opus | sonnet |
|---|---|---|
| Decoys caught | 4 of 4 | 4 of 4 |
| Current answers: C1 / C2 yes | 0% / 0% | 0% / 0% |
| Extended answers: C1 / C2 yes | 100% / 100% (Wilson 91.6 to 100%) | 100% / 100% |
| Extended answers: nothing unsupported (C3 no) | 76.2% (61.5 to 86.5%) | 95.2% (84.2 to 98.7%) |
| Meets the extended bars | no (C3) | yes |
| Gap to current answers, C1 and C2 | 100 points | 100 points |

Rule: WIN needs both reviewers to meet every bar; one passing gives PARTIAL. Verdict PARTIAL.

Split of opus's 10 C3 flags on extended answers (done after seeing the results; does not change the verdict): 4 repeat an error already in the answer's basis (Q-0198, Q-1584, Q-1963, CQ-25; opus flagged the current versions of all four too), 6 are new slips in the follow-up (Q-1466 integrity class cited to D-600, not D-610; Q-2817 says a units bug was caught by hand, E-178 says the decoy exposed it; Q-1545 says two options, DR-57 lists four; Q-1044 says only TP-01 tests materials; Q-1272 says ten ledger tools, there are eleven; Q-1403 calls TP-28 a life-support test). New-slip rate about 6 of 42 (14%).

## What the branch showed
- Why the gaps are open: 38 of 42 "not done yet", 3 "cannot be done at this stage", 1 "blocked by another item", 0 "outside scope".
- Who can take the next step: 32 of 42 next steps are desk work Claude can do now; the rest need Christopher, an outside reviewer, a lab or a supplier. The writer marked 40 of 42 as costing no money; the reviewers did not test that claim, so it stands as the writer's estimate.
- Network (descriptive): 122 linked records; 12 are shared by 3 or more of the 42 answers (OI-291 and E-066 by 5; E-220, OI-282, Q-2033 by 4). A next step at one of these hubs moves several answers at once. In the whole ledger, 218 No answers say nothing has been tested; Q-0007's next step (run the cheapest of the six tests E-307 named that need no Earth twin) is the same step for all of them.

## Ledger answers corrected as a by-product
Both reviewers' C3 checks on the current answers, confirmed against the repository by Claude [CL]: Q-0198 cited TP-06 for a retest it does not state (TP-02, TP-04, TP-05, TP-08, TP-10 do); Q-1584 said Gemini reviewed in R-03 (R-03 names ChatGPT and Grok); Q-1963 said spares are absent (mass register v1.7 has spares line M-19); CQ-25 said mass lines lack five fields (v1.7 has all five on every line; the No now rests on four lines with no uncertainty value). Answers and fixes kept; basis corrected with strike-through; sent through ledger blind review. These four had passed earlier blind review, which is itself a finding: a question that asks what would make the answer Yes makes reviewers check the record more closely.

## Decision for Christopher (none taken)
Whether to add the branch to all 2,166 No answers, to a subset first (for example the 218 "not tested" answers and the hub items), or not at all. Any rollout would run through the same blind check, since the writer slips about one time in seven.

## Maturity
One pilot, 42 answers, two AI reviewers from one model family. The 0% to 100% gap is large and clear; the accuracy rate needs a second look before anyone relies on it.

## Files
prereg_E312.md, sample_E312.py, sample_E312.json, FROZEN_HASHES_E312.txt, build_review_E312.py, score_E312.py, REVIEW_E312_template.md, extended_E312.json, key_E312.json, verdicts_opus.json, verdicts_sonnet.json, score_E312.json, network_E312.txt, fix_basis_E312.py, RUN.md.
