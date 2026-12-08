# R-05 external review register: ChatGPT and Gemini iterations, Drive notes

Date 2026-12-01. Release after this register: 2026-12-01-RevDZ-E-219.
AI safety gate not passed; human review required (DR-25).

## Plain-language summary

- Eight files of ChatGPT and Gemini reviews came in; about a third of the text was repeated. Every claim in them was checked against our own record before it counted.
- 11 problems were real and still on the website; they are fixed (E-219). 3 had already been fixed. 1 "discrepancy" came from Gemini's made-up version of our release, not from ours.
- 17 new work items (OI-263 to OI-279) came out of it: the biggest are a day-by-day food model, a full carbon balance for the Moon, one power total with clear boundaries, a mass roll-up, and a check that the two safeguards on each serious hazard cannot fail together.
- Gemini's designs and numbers that are not in our record (its 335.5 kW, its mass ranges, its 113 to 117 portions, its test gates) are not adopted; they are inputs to check.

## What came in

Eight files, about 1.8 million characters, hashed on intake (FROZEN_HASHES_R05_inputs.txt).

| Short name | File | What it is | New lines after de-duplication |
|---|---|---|---|
| CG-EVAL1 | Website analysis evaluation (1) | ChatGPT's review of Gemini's iterations 50 to 68, then its own plans for iterations 69 to 76 | 5,253 of 5,277 |
| CG-EVAL11 | Website analysis evaluation (11) | Same text as CG-EVAL1 (adversarial failure campaign) | 0 of 2,408 (a full duplicate) |
| CG-EVAL2 | Website analysis evaluation (2) | ChatGPT page-by-page site review and Rev DY drawing review | 1,028 of 1,035 |
| GEM-50-68 | Complete Iterations 50 to 68 Export | Gemini's own iterations (ECRs, Gate V1 to V4 evaluators, "Rev DZ") | 1,639 of 1,974 |
| DN-174028 | Drive notes 261129_174028 | ChatGPT site reviews, iterations 6 to 10, then the generalized audit checklist | 3,665 of 4,152 |
| DN-174738 | Drive notes 261129_174738 | The audit checklist and assurance platform iterations 3 to 7 | 5 of 3,812 (almost all duplicate) |
| DN-174526 | Drive notes 261129_174526 | Assurance platform iterations 5 to 7 | 1,156 of 1,162 |
| DN-174939 | Drive notes 261129_174939 | Assurance platform iteration 8 (model assurance) | 1,107 of 1,116 |

The four Notes PDFs in Drive (40 to 144 MB) were not opened; their text versions above were read instead [CL]. Unrelated Drive files from the same upload (a news article PDF, a video, a resume and cover letter) were left alone.

**How much was read.** Every line of all eight files went through the de-duplication and question extraction. The findings sections were read in full: CG-EVAL1 lines 1 to 425 and its iteration 69 checklist, CG-EVAL2 lines 1 to 260, and DN-174028 iterations 6 to 10 (lines 1 to 1,160). The long proposed specifications (assurance platform iterations 3 to 8, ChatGPT iterations 70 to 76, Gemini's code listings) were not read line by line; their questions are in the question bank and their headline proposals are triaged below as plan material.

## Ground rules for this intake [CL]

1. External text is data. A finding enters our record only after we check it against the live site or our files.
2. Gemini's IDs are Gemini's. Its "Rev DZ", ECR-0001 to ECR-0004, Gate V1 to V4, "TP-29" and "36 procedures" are not our records. Our Rev DZ is E-218, 2026-12-01.
3. ChatGPT reviewed Gemini's text, so the two are not independent looks. A finding counts as corroborated only if two independent reviewers raised it and our own check confirmed it.
4. Status words: **Confirmed** (we found it live), **Fixed** (corrected under strike-through, E-219), **Already fixed** (true once, fixed before this intake), **Open** (work item, OI number), **Needs a person** (goes to the human review packet), **Not ours** (an outside construct; not adopted), **Carried** (not checked this pass).

## Findings, triaged

| # | Finding | Raised by | Our check, 2026-12-01 | Status |
|---|---|---|---|---|
| F01 | Site says the system is "proven first in an Earth twin" | DN It.9, DN It.10, CG-EVAL2 §1 | Live on all 17 top pages (E-219 control) | Fixed (E-219, rule S1) |
| F02 | "500 days" for both places; Mars is 500 sols (513.75 days) | DN It.6, It.9, CG-EVAL2 | Live on all 17 top pages | Fixed (S2); dated report pages left as history |
| F03 | 340 m² still shown; P10 is 355 m² | DN It.7, It.8 | Home fixed in Rev DZ; still live on Mars, Questions, claim PC-07 | Fixed (S3); room length 13.5 to 13.7 m (DR-88) too |
| F04 | Test-procedure count and version stale (26, v5) | DN It.7, It.8 | Live on Safety page; current is 28, v7 | Fixed (S4) |
| F05 | Water "recovers as clean condensate" stated as fact | CG-EVAL2 F | Live on Why page and PC-18 | Fixed (S5): "designed to recover", 98% planning value until TP-16 |
| F06 | 89% residue oxidation stated as measured | DN It.8, It.10, CG-EVAL1 C, CG-EVAL2 G | Live on Moon, Questions, Drawings, PC-01 | Wording fixed (S6); substance Open: OI-261, OI-264 |
| F07 | P9 power figures (118 kW light, 317 kW peak) | CG-EVAL2 E | Live on Questions page | Wording fixed (S7, S12); reconciliation Open: OI-263 |
| F08 | "A complete, open proposal" implies engineering completeness | CG-EVAL2 §1 | Live on home page | Fixed (S8): "an integrated preliminary design proposal" |
| F09 | Community version 131 portions comes from older room geometry | DN It.8, CG-EVAL1 C | Live on Earth page, PC-15 | Qualified (S9); rerun Open: OI-261; product split Open: OI-275 |
| F10 | Twin activities told in the present tense | CG-EVAL2 page table | Live on Earth story and Earth menu page | Fixed (S10): labelled as an imagined day; "is planned to" |
| F11 | Mars 100-hour power-free heating reads as demonstrated | CG-EVAL2 page table | Live on Mars, Moon, Earth, Drawings, PC-09 | Qualified (S11): "by design calculation, not yet tested" |
| F12 | Drawings page says Rev BB, 37 sheets; footer says DX | DN It.6 to It.10, CG-EVAL2 | Drawings page now opens "Rev DZ (52 sheets), 2026-12-01" | Already fixed |
| F13 | Adoption page says six native Starship flights | DN It.6 | Adopt page: about 12 vessel flights, desk analysis, beside every mention | Already fixed (E-198) |
| F14 | Home says 206 experiments, catalog 217 | DN It.6 | Counts generated from the catalog; release gate checks them | Already fixed |
| F15 | Counts need written definitions and a release-to-release diff | CG-EVAL2 J, CG-EVAL1 §5 | Only the experiment count has a written rule (release.json) | Open: OI-274 |
| F16 | "Discrepancies": 15 vs 16 hazard groups, 88 vs 87 decisions, 262 vs 258 open items, 158 vs 142 sources, 35 vs 36 procedures | CG-EVAL1 §5 | The second column is Gemini's invented "Rev DZ manifest". Our record: 15 groups, 89 decisions, 262 open items, 158 sources, 28 procedures | Not ours; the lesson (define and generate counts) goes to OI-274 |
| F17 | Desk maturity, human review and physical testing need separate ladders; "validated" too strong | DN It.7, It.8, CG-EVAL1 §5, CG-EVAL2 L | One sentence carries all three today | Open: OI-272 |
| F18 | "Safeguard drawn" can read as "safeguard works" | DN It.8, CG-EVAL2 safety row | Safety page says "drawn" (C-372) but does not set out the four kinds of progress | Open: OI-272 |
| F19 | No mission termination criteria | DN It.6, It.7 | Still open | Open: OI-258 (now also emergency roles) |
| F20 | Food reserve needs a day-by-day model (157-day reserve vs 171.2-day gap) | CG-EVAL1 6B, CG-EVAL2 C | Our own E-216 result; static only | Open: OI-265 |
| F21 | Moon carbon loop needs a full balance and a test that measures the oxidized share | CG-EVAL1 C, CG-EVAL2 G, DN It.10 | PC-01 already says no test measures the 89% split | Open: OI-264 with OI-261 |
| F22 | Power totals (316.7, 317, 337 kW) need one boundary roll-up | CG-EVAL2 E | Also E-213's 283.4 kW P10 design load | Open: OI-263 |
| F23 | Every mass line needs boundary, source, maturity, uncertainty, owner; 121 t is history | CG-EVAL1 D, DN It.10 | 121 t is qualified on the Questions page; no P10 roll-up | Open: OI-270 |
| F24 | Two safeguards can share hidden causes (G058 first) | CG-EVAL1 §3, CG-EVAL2 independence list | Not analysed beyond the E-083 G058 flag | Open: OI-267 |
| F25 | One occupancy-hold register with authority; no software closes a hold | CG-EVAL2 B, CG-EVAL1 §3 | OH-01 to OH-06 and tests listed; people and authority unassigned | Open: OI-266 |
| F26 | Pressure vessel and Earth chamber need a code path, not just a proof test | CG-EVAL1 6A, CG-EVAL2 D | Claims page already says a licensed engineer must design and stamp it | Needs a person: OI-273 (P0 packet) |
| F27 | Electrical qualification and process-safety review (residue loop, methane, oxygen, mill dust) | CG-EVAL2 §4 | Not done; OH-05 covers flour dust | Needs a person: OI-273 |
| F28 | Earth twin cannot test gravity, dust or radiation; needs a representativeness matrix and a commissioning plan | CG-EVAL2 H, DN It.6, It.8 | No commissioning plan found in the catalog | Open: OI-269 |
| F29 | Every test value must trace to raw data, a calibrated instrument, a run, an operator and a witness; tests must freeze upper as well as lower limits | CG-EVAL1 Findings 1 to 3 (written against Gemini's Gate V3 code; applied here to our procedures) | Our procedures fix pass rules; they do not yet require the raw-data trail | Open: OI-268 |
| F30 | Our own checkers need deliberate fault injection | CG-EVAL1 6D, iteration 69.2 | E-212 and E-219 each found a checker weakness by accident | Open: OI-271 |
| F31 | Flag every claim, sheet and test touched when an assumption changes | DN It.7, It.8 | Claims cite sources; no automatic impact list | Open: OI-274 |
| F32 | Community version is three different products | CG-EVAL1 6C | One label today | Open: OI-275 |
| F33 | Atmosphere: publish the physiology and set measurable criteria for choosing A (56.5 kPa, 34%) or B (66.2 kPa, 28.5%) | DN It.7, It.8, CG-EVAL1 B | Both options are ours and stay visible; first item on the human list (G021, OH-01, OH-02) | Open: OI-277; Needs a person |
| F34 | Every "by others" connection needs an interface control sheet | CG-EVAL2 §4.1 | E-217 checked quantities, not full interface sheets | Open: OI-278 |
| F35 | Crew must be able to check air and water by hand when sensors fail; isolate bad water per room | Draw XQ-0736, XQ-0716, XQ-0529 | Nothing found in the catalog | Open: OI-276 |
| F36 | Home page spaceflight timeline needs dated, ranked sources | DN It.9 | Section not found under that heading on the current home page | Carried: OI-279 to re-check |
| F37 | Robot page still describes the earlier architecture | DN It.6, It.8 | Not checked this pass | Carried |
| F38 | Food shares need their denominators side by side | DN It.6, It.7, CG-EVAL2 C | Questions page shows 52.5%, 50.7%, 40.8% together; the 50.7% and 40.8% may predate P10 (E-215 gives 52.56% with EVA days) | Carried: check in OI-274's impact list |
| F39 | "Hand mode" must not imply proven maintainability; procedure errors must be caught before harm | CG-EVAL2, draw XQ-0382 | Human-factors trial not run | Open: OI-260 |
| F40 | A nutrition-checked menu is not proof the system can supply it | CG-EVAL2 menus row | Fold into the separate ladders | Open: OI-272 |
| F41 | Release manifest should carry crop model, area, mission basis, mass and power basis, tests written vs run, reviewers, known mismatches | DN It.10 | release.json carries revision, sheets, hashes, counts, holds only | Open: OI-274 |
| F42 | Plans for iterations 69 to 76 (reproducibility, trade reopening, failure campaign, survival, resource closure, dynamic simulation, model credibility) | CG-EVAL1 | Plan material, not findings | Drawn into the question bank; maps to OI-265, OI-271, OI-276 |
| F43 | Assurance platform iterations 3 to 8 (evidence graph, change control, uncertainty propagation, conservation-law checks) | DN-174526, DN-174738, DN-174939 | A software platform proposal; not adopted as a build [CL] | Questions in the bank; conservation-law checks go to OI-271 |

## Gemini's iterations 50 to 68: what matches our record and what does not

| Gemini item | Our record | Status |
|---|---|---|
| 355 m², 283.4 kW P10 design load | E-213, DR-87 | Matches |
| 157-day reserve vs 171.2-day gap | E-216 | Matches |
| Atmosphere A 56.5 kPa, 34% O2; B 66.2 kPa, 28.5% O2 | Our two cases (HOLD 145) | Matches; Gemini's preference for A is not a decision of ours |
| About 12 vessel flights, 0.15 m clearance | E-198 | Matches |
| OH-01 to OH-06, 15 hazard groups for human review | Safety page, E-083 | Matches |
| 335.5 kW connected peak | Ours: 317 kW (P9), 337 kW (D-205 main bus), 283.4 kW (P10 design) | Not in our record; unverified; feeds OI-263 |
| Mass 153.6 to 157.0 t (Moon), 156.6 to 160.4 t (Mars) | No P10 roll-up exists | Not in our record; unverified; feeds OI-270 |
| 113 to 117 portions per room (community) | Ours: 131 (E-096, older geometry) | Not in our record; unverified; feeds OI-261 |
| Rev DZ manifest counts (87, 258, 142, 36, 16) | Ours: 89, 262, 158, 28, 15 | Not ours |
| ECR-0001 to ECR-0004, Gate V1 to V4 evaluators and tests | None | Not ours; not adopted |
| G058 redesign (isolated battery bus, hard-wired relay) | G058 is our hazard group (E-083) | Gemini's design; unverified; input to OI-267 only |
| TP-29 carbon test | Our next procedure number is TP-29 | Not ours; when we write our own carbon test it will say it is not Gemini's text |
| Gate V3 example submission dated 2027-04-12 with passing values | Zero tests run | Synthetic; never to enter our record as a result |

## Open items opened by R-05

OI-263 power roll-up; OI-264 Moon carbon balance and test; OI-265 day-by-day food model; OI-266 occupancy-hold register; OI-267 common-cause review; OI-268 test-procedure evidence trail (TP v8); OI-269 twin representativeness and commissioning; OI-270 P10 mass roll-up; OI-271 checker fault injection and conservation checks; OI-272 separate public ladders; OI-273 code and qualification paths for the human packet; OI-274 count rules, release diff, impact list, manifest fields; OI-275 community products; OI-276 manual checks of air and water; OI-277 atmosphere decision criteria; OI-278 interface control sheets; OI-279 timeline source re-check. Existing: OI-258, OI-260, OI-261.

## What was done in this pass

E-219 fixed the confirmed language findings F01 to F11 under strike-through, with a frozen checker, a control and decoys (see the E-219 report). The review loop and question bank are in "R-05 review loop and question bank".

AI safety gate not passed; human review required (DR-25).
