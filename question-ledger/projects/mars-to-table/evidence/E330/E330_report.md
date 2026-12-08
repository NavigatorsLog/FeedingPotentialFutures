# E-330: Does the drawing question bank catch drawing defects it was not written from?

Date 2026-12-08. Desk work by Claude [CL], two blind AI reviewers. AI safety gate not yet passed; human review required (DR-25). Preregistration prereg_E330.md (0c986599); bank, baseline, held-out set, key, prompt and scoring script hashed before any verdict (FROZEN_HASHES_E330.txt).

**Verdict: WIN by the preregistered rule, narrowly, at screen maturity (one look).**

## Plain-language summary
We wrote 93 questions every drawing must answer (DR-103). Many came from mistakes we had already made, so testing them on those mistakes would prove nothing. Instead we took 66 drawing-related findings from ten earlier outside reviews (R-01 to R-10) that the questions never mention, mixed in six planted non-drawing problems, and asked two AI reviewers: would one of our questions have caught this before the reviewer did? We asked the same of a 30-question generic drawing checklist built from standard practice.

Both reviewers agreed that 20 of the findings were drawing defects. Our questions caught 18 of them (90%); the generic checklist caught 1 (5%). Neither reviewer credited either list with a planted problem. The two misses were old drawing packages left beside the current one, and safety sheets that do not say how well proven each safety function is. Both will become new questions in the next revision.

## Result
| | Caught by both reviewers | Of | Coverage | 95% interval | Per question asked |
|---|---|---|---|---|---|
| Bank (93 questions) | 18 | 20 | 90% | 70 to 97% | 0.19 |
| Generic baseline (30 questions) | 1 | 20 | 5% | 1 to 24% | 0.03 |

Rule (written first): WIN if bank coverage is at least 70%, beats the baseline by at least 15 points, and no reviewer credits a decoy. Met: 90%, a margin of 85 points, no decoys credited.

Misses (both reviewers split; neither credited by both):
- R-01 finding 2: five superseded drawing packages were still in the current files folder, so no one could tell which was authoritative.
- R-03 C2: safety functions carry no evidence status (specified, calculated, reviewed, tested, qualified) on the safety sheets.

The generic checklist's one catch: R-04 F2b, a drawing index line reading "current Rev BB (superseded)" (GB-15, notes clear and applicable).

## Limits, stated plainly
- **Small sample.** 20 defects. The interval's lower end (69.9%) touches the 70% threshold; the rule used the point estimate as written.
- **The denominator is a judgement.** The reviewers disagreed on whether 12 items were drawing defects at all (one counted findings about audit errors and web-page wording; the other did not). Only items both classed as drawing defects count.
- **Shallow reviewers.** Each read the three files and judged in one pass (4 to 5 tool calls). One reviewer's notes are two generic sentences, not item-specific. The both-reviewers rule limits what one generous reviewer can add.
- **Labels were visible.** Reviewers saw which list was "bank" and which "baseline"; a preference for the named project list cannot be ruled out.
- **The baseline was written by the same author** (Claude), from published checklist items, knowing the comparison would be made. A published checklist used word for word would be a fairer baseline. Its 5% mainly shows that generic manufacturing checks do not reach this project's typical defects (revision and consistency, provenance, holds, cross-sheet agreement).
- **Size.** The bank has three times as many questions; per question asked it still catches about six times as much.
- **Repeated findings.** The selection kept findings repeated across registers (one three times, one twice); none of them reached the scored set, so the score is unchanged without them. Lesson recorded: deduplicate before freezing.
- **"Would have caught" is not "did catch".** This tests coverage on paper. Whether drawers asking these questions actually find defects is the next look.

## Next look (needed before stronger words)
Apply the bank to real drawings: D-400 (a structures sheet), the Mars walkthrough scene and one concept image, recording each question's answer, and count defects found that no earlier review found. That is a second, independent look at the bank's use, not its coverage.

## Changes from this experiment
- Two candidate questions for bank revision 2 (not added now, so this test stays clean): "Is only the current revision in the current folder, with every older package marked superseded?" and "Does each safety function shown carry its evidence status?"
