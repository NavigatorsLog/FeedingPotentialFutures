# R-10 external review register

Date: 2026-12-06. Input: one 284-page export shared by Christopher (Notes_261206_200952.pdf, typed pages saved as images; text read by OCR), hashed in FROZEN_INPUTS_R10.txt. It holds five documents written by an outside AI: a website evaluation (pages 1 to 32), researchers to approach with a draft letter (32 to 47), two investor lists (47 to 80), a competition scan and application packages (80 to 142), and a specification for an interactive 3D walkthrough (142 to 284). Each checkable claim was compared with the repository at release 2026-12-06-RevEG-E-314 by Claude [CL]. The input is treated as data: its findings are weighed, not obeyed.
AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
The evaluation scores the project 7.8 out of 10 as a documented proposal and 1 out of 10 for physical validation, and says the next step should be independent evidence, not more design volume. Most of its technical findings are already recorded and tracked (narrow food margin, untested water recovery, oxygen failure cases beyond the habitat supply, no hourly energy model, unqualified pressure vessels). One is new and right: nine public claims cite drawing sheets that changed in Rev EG and are marked "Recheck needed" with no open item to do the recheck (now OI-414). Two of its drift findings are already fixed in the current release (the safety page shows Rev EG, the homepage counts 314 experiments).

The other four documents are not findings about the design. They are suggestions for outreach, money, competitions and a new interactive section, and every one is Christopher's decision. They are listed at the end with what was checked.

## Register
Verdict key: Right (confirmed in the repository), Partly (part confirmed), Known (already recorded and tracked), Fixed (true of an earlier release, not of the current one), Not found (could not be confirmed).

| ID | Source | Finding | Check against the repository | Verdict | Action |
|---|---|---|---|---|---|
| R10-01 | Eval 4A | Food margin about 5% is narrow; TP-20 needs a 95% lower bound and has not run; check the nutrition of harvested food, not only calories | E-213 (DR-87) set the margin at about 4.8%; TP-20 not run (tp_runs.json empty); TP-25 is the lab nutrient assay; the measurement list is OI-407 | Known | No change. |
| R10-02 | Eval 4B | 98% water recovery is a planning value; needs an envelope for fouling, microbes, drift and leaks | HOLD 36 and TP-16; contamination pathways are OI-383; the range model is OI-405 | Known | No change. |
| R10-03 | Eval 4C | Oxygen: some failure cases exceed the 10 kg/d habitat supply; the balance must be time-dependent | The safety page states it: no CO2 return for 30 days needs about 13 kg/d and "fails the 10 kg/d supply". An hourly O2 model exists (E-204, E-211); the term-by-term P10 balance is OI-408; one survival duration across resources is OI-378 | Known | No change. |
| R10-04 | Eval 4D | Needs an integrated hourly energy and thermal model with failures | Not built | Known | OI-405 and OI-382. |
| R10-05 | Eval 4E | A calculated vessel is not a qualified pressure vessel | DR-40 planning sizes until licensed review (OI-203); OI-289; human packet OI-273 | Known | No change. |
| R10-06 | Eval 5 | Claims page still cites Rev DZ while the package is Rev EG | 37 claim rows say "Checked against Rev DZ". Most add that none of their sheets changed in Rev EG (E-248), so they hold. Nine rows cite sheets that did change and say "Recheck needed" (D-611; D-310; D-301; D-610 and D-700; D-409; D-100 and D-310; D-510; D-100 and D-610 twice). No open item does the recheck. | Right | OI-414 opened: recheck the nine claims against Rev EG and restate the reference. |
| R10-07 | Eval 5 | Safety page shows Rev EE (Dec 5); homepage counts 311 experiments | The current safety page shows Rev EG (53 sheets, 2026-12-06); the homepage counts 314 (E-001 to E-314). The reviewer read an earlier release; the same export's later document cites 314 | Fixed | No change. |
| R10-08 | Eval 5 | One release manifest naming drawing, calculation, experiment, decision, holds and claims baselines; stale references found automatically; release-blocking | release.json and the archive manifest exist; there is no single baseline crosswalk (OI-274). Automatic stale detection is OI-411 (E-313 hunter v1 failed its test) | Partly | No new item; R10-06 is a confirmed signature for the hunter's memory (OI-411). |
| R10-09 | Eval 4F | TP-26 still carries P9 light levels | Recorded in the procedure itself; OI-371 and the P10 resize list | Known | No change. |
| R10-10 | Competition doc 11B | TP-20 margin quoted in E-307 is outdated against procedures v7 | E-307 correction note (R-09); OI-407 | Known | No change. |
| R10-11 | Eval 6 | Show three kinds of progress: documented, independently verified, experimentally demonstrated | Separate public ladders, OI-272 | Known | No change. |
| R10-12 | Eval 6 | Homepage status dashboard; unresolved-hazards summary; explain AI review performance; discipline entry points; concrete adoption path | Partly present (safety page lists six occupancy holds; quality page counts reviews); no status dashboard or discipline entry points | Partly | OI-415 opened (presentation suggestions; low priority). |
| R10-13 | Eval 8, 9 | Stage the Earth twin: components, subsystems, failure tests, integrated run, independent evaluation | E-307 sets stage 1 (six bench tests) and stage 2 (one base-pressure room); later stages not written | Partly | No new item; noted for E-307's successor. |
| R10-14 | Eval 8 | Create an external review program with published assignments and responses | OI-369 (reviewers), OI-373 (outside falsification review), P0 packet | Known | No change. |

## Decisions for Christopher (not findings)
Checked on the web 2026-12-06 [CL]; anything that sends a message, spends money or registers an entity is his call.

1. Researcher outreach. The document suggests Oscar Monje, Bruce Bugbee and the Biosphere 2 SAM team first, then Gioia Massa and NASA Kennedy, and offers a draft letter. Its hook is real: NASA, CSA and DLR are preparing an Earth-based lunar agriculture demonstrator (LAM-GTD; DLR says the statement was signed in August 2026, announced 29 September). Sending anything needs his permission.
2. Investors. Two lists (one framed as risk of appropriation, one as partners; E2MC, Ponderosa and Seraphim first). It asks him to choose first whether the project is a company he leads, a licensing platform or an open initiative. Related: the commercial route item OI-410. It notes the site is already public, which affects patent rights; it advises a patent attorney before any pitch. Not financial or legal advice.
3. Competitions. Confirmed: Seeding the Future Global Food System Challenge opens 1 January and closes 15 February 2027; organizations only, not individuals. Farm Robotics Challenge 2027 needs a student team; its own pages give two proposal deadlines (13 November and 13 December 2026), so it may already be closed. NASA SBIR/STTR now runs under a BAA valid to 30 September 2027 with appendices released through the year; the document's "7 December pre-release, 20 January close" was not confirmed; it needs a qualifying small business. ESA BSGN (15 January 2027) needs a genuine microgravity question and a company; RASC-AL needs a university team and its notice of intent closed 13 October 2026.
4. Interactive walkthrough. A detailed specification for a 3D facility tour under /walkthrough/, built from validated engineering data, starting with one water-recovery module. Its best rule fits the project: never show a design value as a measured one. It is a large build and changes the site's deploy (a build step); held as OI-416 for his decision.

## Decisions taken
None by Christopher yet. Opened by Claude [CL]: OI-414 (claim recheck), OI-415 (presentation suggestions), OI-416 (walkthrough decision).
