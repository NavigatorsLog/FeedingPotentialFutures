---
title: "R-01. External review intake register (ChatGPT website and project assessments, 2026-11-28)"
date: 2026-11-28
author: Christopher Blake Head, Navigator's Log R&D (triage by Claude [CL])
status: AI safety gate not passed; human review required (DR-25)
---

# R-01 External review intake register

## Plain-language summary
- **What this is:** Christopher had ChatGPT review the website twice, a site evaluation and a deeper project assessment. This register lists every actionable finding, what was done about it, and what is queued.
- **Its weight:** this is another AI review, so it adds no human safety review. DR-25 still stands.
- **Biggest real finding:** the site's own numbers disagreed with each other. The homepage said Rev BG, 23 sheets and 129 experiments; the drawings page said 29 sheets and Rev BB; the current figures are Rev CZ/DA, 46 sheets and 183 experiments. Fixed today: the site now reads every headline number from one file (`baseline.json`).
- **Its central advice:** consolidate, get human review, and run real experiments rather than expand the concept. That matches DR-25. Most of the larger items need Christopher's direction and are queued.

## How to read this
- **Status values:**
  - **Fixed:** done on 2026-11-28.
  - **Queued:** worth doing, not yet started.
  - **Christopher:** a decision or action that is his.
  - **Verify:** the reviewer's claim has not yet been checked.
- **Reviewer claims are not taken as fact.** They are its readings of the site, some made from older cached pages.

## Findings
| # | Finding (reviewer) | Our check | Status |
|---|---|---|---|
| 1 | Headline numbers inconsistent: 23 vs 37 vs 29 sheets, 129 vs 182 experiments, Rev BG vs BB | Confirmed on the live site: hand-typed numbers in the site builder | Fixed: `baseline.json` (revision, sheet count from the package, experiment, decision and open-item counts) drives the homepage and footer; drawing notes no longer hard-code counts |
| 2 | Can't tell which drawing package is authoritative | Confirmed: five old packages (Rev BG to BK) were still in the current files folder | Fixed: moved to the superseded folder; the current folder holds one package |
| 3 | No single current mass figure (Q&A says about 121 t, out of date) | D-205 carries the current totals (201.2 t Moon, 209.1 t Mars ESM), but the Q&A wording may still point to the old figure | Queued: update the Q&A answer to the D-205 totals |
| 4 | Document-status classes (Current, Proposed, Open, Superseded, Unverified) | The site uses strike-through and holds, but no labels | Queued |
| 5 | Integrated resource model: mass, water, gases, energy, nutrients, crew time must close together | Parts exist (BioSim E-050 to E-052, ESM roll-ups), but no single reconciled balance | Queued (major); a good next research block |
| 6 | Water balance: about 2,340 kg/d transpired, 98% recovered; needs a demonstrated balance | Correct reading of the design numbers | Part of 5; physical test in the Earth twin |
| 7 | Phase the Earth twin: research bench, then integrated demonstrator, then pressure chamber | The current Earth page goes straight to the full facility | Christopher: a strategy decision; a proposal draft can be prepared on request |
| 8 | Menus page thin; make the 14-sol menu browsable | Menus were made browsable on 2026-11-26; the reviewer may have seen an older page | Verify |
| 9 | Public project dashboard (revision, counts, pass and fail, holds, human-reviewed items) | `baseline.json` is the start | Queued |
| 10 | Library search in plain language | Not tested | Queued |
| 11 | Methodology and provenance document: who did what, AI review, blinding, decoys, what counts as validated | Practices exist ([CL] marks, preregistration, decoys) but are not written up in one place | Queued; strong value |
| 12 | Export-control wording on the Adopt page should not read as a blanket legal assurance | Plausible; the page says legal review is outstanding | Queued: soften the wording; legal review is Christopher's |
| 13 | Mars mission radiation (E-014 about 955 mSv against a 600 mSv comparison) should be a mission-level issue | E-014 finding is real; whether it is a tracked open item needs checking | Verify, then queue as an open item if missing |
| 14 | Independent human review: safety, fire, pressure vessel, life support, food safety | Same as DR-25 | Christopher |
| 15 | Split into fundable work packages; university partners first (UC Davis CEE Lab, Fresno State); NSF 27-501 robotics | Partner and solicitation facts not checked | Christopher; Verify before use |
| 16 | Accessibility and mobile audit | Not done | Queued |
| 17 | Partner two-page briefs | None yet | Queued, after 3 and 5 |

## Reviewer statements not adopted
- **Scores (8.2 and 8.5 out of 10):** a reviewer's opinion. Not used as evidence.
- **"Artemis III Earth-orbit test 2027, Artemis IV landing 2028":** this matches the site's own sourced timeline and was not re-checked here.

AI safety gate not passed; human review required (DR-25).
