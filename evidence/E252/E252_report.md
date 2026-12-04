# E-252 report: area-first parent links, general layer v2

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03. Preregistered before any screen, mapping or judgment: prereg_E252.md, sha256 bd416d67. Frozen: audit_layers_v2.json 95364730, e252.py d262e5f4.

**Verdict: NOT ADOPTED. The general questions (v2) passed again. Word matching failed for the second time, so the links stay unpublished.**

## Plain-language summary

- **The 69 general questions work.** The six reworded ones now apply to the voice-training tool and the garden system. On a fresh project I had not judged before (the Bear Bots curriculum), all 69 have a real answer.
- **The matching does not work.** Even when it first sorted each question into its area using the section heading it came from, the script's parent was the better fit in only 49 of 60 blind pairs (rule: 51). Inside an area, it chose the better of two questions 19 times in 30, barely better than a coin.
- **The fault is the matcher, not the general questions.** A good parent existed in each of these cases, and the matcher chose another:

| Project question | Good parent (existed) | Script's parent |
|---|---|---|
| "Can a reviewer reproduce a result using the original inputs?" | C3 | D2 |
| "Are system boundaries explicitly defined?" | H1 | H4 |
| "Are filters, sorbents and other consumables inventoried?" | G3 | A1 |
| "Are test results independently reviewed?" | Q3 | K3 |

Matching by shared words cannot tell what a question is asking.

## Results

| Check | Rule fixed in advance | Result |
|---|---|---|
| R1 Word screen | 0 flagged; 6 of 6 decoys flagged | 0; 6 of 6. PASS |
| R2 (a) Six reworded questions apply to both E-251 projects (tuned on them; weak) | All six apply | All six apply. PASS |
| R2 (b) Fresh project, Bear Bots curriculum (self-graded, not blind) | At least 62 of 69 | 69 of 69. PASS |
| R3 Blind test, other-area decoy | At least 51 of 60 | 49 of 60. FAIL (E-251: 50) |
| Same-area pairs (reported, not deciding) | Chance is about 15 of 30 | 19 of 30 |

**How areas were assigned.** 2,604 of the 3,155 questions got their area from a heading; 551 fell back to the E-251 method.

**Other details:**
- No question landed under A2, as in E-251.
- In 28 of the first 60 pairs I recorded, before scoring, that neither candidate fitted.
- Q-0003 still maps to C2 rather than C1.

## Limits

- **Self-graded.** I wrote the questions and judged every pair.
- **Not blind on generality.** R2 judgments were not blind, and on the fresh project I read two questions (I1 and E3) generously.
- **One look.**

## What this means for the next step

Two tries at automatic word matching have failed for the same reason, so a third tweak of the same method is not worth running. The options that could work:

1. **Assign by hand where it matters most.**
   - The 285 project-specific questions get a parent assigned by hand, with a written reason for each.
   - The 2,870 questions that are already general sit under their area only (area, then question), with no single parent forced on them.
   - An outside reviewer then checks a blind sample.
2. **Use a model to assign parents.** A reviewer model reads each question and picks a parent, with the same blind check. This costs reviewer tokens.
3. **Keep only the area level for now.** Publish the 69 general questions as a standalone checklist. Each area links to the project questions whose source section names that area, which the heading rule did for 2,604 questions. This makes no claim about single parents.
