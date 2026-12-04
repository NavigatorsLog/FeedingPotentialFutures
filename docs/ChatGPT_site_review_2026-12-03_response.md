# Response to the outside website review (ChatGPT, 2026-12-03)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03. The review was supplied by Christopher. Each finding below was checked against the site as built on 2026-12-03, before anything was changed. The review is treated as input to check, not as instructions.

**Plain-language summary.** The review is fair and useful. About half of its specific findings described an older copy of the site: there is no "proven first in a twin" line, no 340 m² and no "Rev DY" in the current build, and the site counts 249 experiments, not 217. Four findings were real and are fixed:
- a homepage caption that read as present-tense testing;
- "five hundred days" where 500 sols was meant;
- a story line saying the twin "gets proven";
- claim records that still named drawing Rev DZ.

That last one is now handled honestly. Each claim says it was checked against Rev DZ and that none of its sheets changed in Rev EA. The Adopt page gains the review's plain table of what is offered and its status. Almost every larger recommendation was already an open item.

## Specific findings

| Finding | On the current site? | Action |
|---|---|---|
| Homepage: "proven first in a twin on Earth" | No. The lede was already corrected to "an integrated preliminary design proposal". | None needed |
| Homepage concept-art caption: "Everything tested before it flies" | Yes. It reads as present-tense testing. | Struck through. Now reads: "Planned: everything tested here before it flies ... Not built yet; no test has run." |
| "five hundred days" vs 500 sols | Yes, on the Why page | Struck; now "five hundred sols (513.75 days)" |
| Earth story: twin work "gets proven on the ground" | Yes. The story is labelled as an imagined day, but the verb overstates. | Struck; now "is to be tested on the ground" |
| 340 m² vs 355 m² | No. 355 m² (P10) throughout; 340 appears only as superseded history. | None needed |
| 217 experiments | No. The site says 249. | None needed |
| Revisions: homepage and Safety at Rev DY | No. Every page footer and the homepage say Rev EA. | None needed |
| Claim records name Rev DZ | Yes: all 20 claims show "Drawing, Rev DZ" | The claims were not re-checked, so they were not relabelled EA. Each claim with sheets now says: "Checked against Rev DZ. None of these sheets changed in Rev EA (E-248), so the references hold." The only sheets that changed from DZ to EA were D-001, D-004, D-005 and D-321 (E-248), and no claim cites any of them. The note is computed, so a future change flags "Recheck needed". |
| "26 listed test procedures" | Stale. There are 35 written procedures (FACT-04), none run. | None needed |

## Larger recommendations

| Recommendation | Already on record? | Action |
|---|---|---|
| Separate analytical and physical maturity | Yes: OI-272, "desk maturity, human review and hardware test shown as three scales" | Kept open. The review's point, that no claim may inherit physical status from analytical status, matches the site's rule that no level is called validated (E-225). |
| Release manifest authoritative across pages | Partly: release.json and the release gate already refuse a build where pages, package and manifest disagree. Claim records carry their own checked revision. | Covered by OI-274 (release reconciliation). The claims note above is one piece of it. |
| Timeline items with dated sources and status | Yes: OI-279 | Kept open |
| Mission-wide resource balance (water, carbon, nutrients) | Yes: OI-297, with OI-312 for trace gases | Kept open |
| Food model detail (startup, variability, losses, amino acids) | Partly: day-by-day model E-220 (OI-265 done); amino acids now OI-323; contamination and disease OI-293 | Kept open |
| Independent human review | Yes: OI-185 (DR-25) | Kept open; it is the main limit on everything |
| Interface verification plans | Yes: OI-278 | Kept open |
| Regulatory and certification roadmap | Yes: OI-273 (code and qualification paths) | Kept open |
| Evidence reconstruction package | Yes: OI-282 | Kept open |
| Harvest-cell demonstration plan, crew workload | Yes: OI-237, OI-295; drills now OI-322 | Kept open |
| Adoption offer boundary | Partly: the Adopt page already said "nothing has been built, fitted or flown" and "nothing here is a partner's qualification" | Added the review's table of what is offered and its status, framed as an invitation to collaborate on review, testing and development. |
| "Iteration 90A" configuration reconciliation | Partly: today's checks did several of its work packages (revisions, stale references, claim sheets). | OI-274 and OI-321 carry the rest. A full cross-page number check is the next step. |

## What this review shows about the process

Half of the specific findings were about an older copy of the site. Outside reviews need a stamp of which release they read. The footer shows the release, and reviewers should be asked to quote it.
