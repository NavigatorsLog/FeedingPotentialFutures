# How answers are shown to reviewers: plan for iterations before automating (v1)

AI safety gate not passed; human review required (DR-25). Drafted by Claude [CL] on 2026-12-03 for Christopher to decide. Nothing in this plan has been run yet.

**Plain-language summary.** Reviewers get a list of about 70 answers and the whole repository. They say what they did with it. They checked some evidence and skimmed the rest. They often spotted planted wrong answers because the text did not fit the question, not by checking the evidence. They sometimes could not tell what a Yes meant on a question about a problem. The proposal is to give each reviewer fewer answers, with the evidence and the candidate fixes printed next to each one, a fixed checklist, and planted answers that read as on-topic. Then test the new format against the old one before anything runs on its own.

## What the eight packets showed (P111 to P118)

Every point below is from the reviewers' own reports or from the scoring logs (question-ledger/projects/mars-to-table/reviews/log/).

| Finding | Seen in | Effect |
|---|---|---|
| Planted answers give themselves away. Their basis is borrowed from another question, so it reads off-topic. | Opus P113, P114, P116; Sonnet P116, P114 | Catching a planted answer may measure reading fit, not checking evidence. The catch rate overstates how hard the test is (OI-320). |
| Reviewers spot-check. Sonnet said its agrees rested on spot checks, and asked that its 63 agrees not be treated as fully verified. | Sonnet P114, P115, P116 | An agree may mean "nothing looked wrong", not "I checked the evidence". |
| Fixes are judged loosely. Reviewers named fixes they let through though only related (OI-274, OI-258, OI-292, OI-291). | Opus P114, P115; Sonnet P117 | Wrong fixes survive. 8 of the 19 answers corrected after P111 to P118 had named the wrong fix (b077: Q-2356, Q-2393, Q-2515; b079: Q-2483, Q-0587, Q-1037, Q-1066, Q-2679). |
| Polarity confuses. One reviewer flagged Q-1824 ("Can both safeguards fail?"), where a No reads as "they cannot". | Opus P114 | The wrong answer direction can pass. |
| Cited files were missing from the reviewers' copy. | P114, P116, P117 | Fixed for tools (fix 7). The decoy file is still out of the copy by design. |
| About 70 items per packet. Opus took 4.6 to 7.0 minutes and 194,000 to 226,000 tokens per packet. Sonnet took 0.8 to 2.3 minutes and 94,000 to 151,000. | agent run records | Depth per item is low, especially for Sonnet. |

## Proposed changes, each testable

1. **Evidence printed next to each answer.** For each cited ID, the packet carries the record's own text (catalog row, decision, hazard row, sheet notes), trimmed to the relevant lines, with its hash. Reviewers still have the repository for searching. Purpose: checking becomes reading, so an agree means something.
2. **Candidate fixes beside the named fix.** Show the named open item's text and the three open items whose text best matches the gap. Purpose: catch loose fixes, the most common error so far.
3. **Polarity stated in words.** For example: "On this question, Yes means a problem exists." Purpose: stop wrong-direction answers.
4. **A fixed checklist per item.** Four answers per item: does the cited evidence exist, does it say what the basis says, is the answer the right size (no overclaim), and is the fix the right one. Then the verdict, with the record the reviewer actually opened. Purpose: make spot-checking visible and measurable.
5. **On-topic planted answers.** Build each planted answer from the real one with a single change, of one of four kinds:
   - a stronger claim than the evidence supports;
   - a neighbouring open item named as the fix;
   - a superseded value from a struck-through record;
   - Yes and No swapped, keeping the topic.

   Purpose: a reviewer can only catch these by checking.
6. **Smaller packets, grouped by topic.** About 25 items, grouped so related answers sit together (oxygen, power, food). Purpose: more depth per item, with less context to reload.
7. **One reviewer from another maker (option).** Christopher pastes one packet into Gemini by hand, so the pair is not two Claude models. Purpose: the first look that counts as independent under the maturity gate. It costs his time, not money.

## How to test before automating

Each iteration is one small, preregistered experiment. The same 25 real answers go out twice: once in the old format and once in the new format. Both versions carry the same 6 new-style planted answers. Each version is read by one Opus reviewer.
- **Measure:** planted answers caught, real faults found (confirmed by me against the record, per item), and tokens used.
- **Decision rule (proposed):** keep a change if the new format finds at least as many confirmed real faults and catches at least as many on-topic planted answers, at no more than 1.5 times the tokens.
- **Cost:** about 400,000 tokens per iteration, so one iteration every few days keeps the month workable.

Proposed order: changes 5 and 1 first (planted answers that need checking, and evidence printed beside each answer), then 2 and 3, then 4 and 6. Change 7 can join any iteration Christopher has time for.
