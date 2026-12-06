# R-08 external review register: six outside AI evaluations of the public site (2026-12-05)

AI safety gate not yet passed; human review required (DR-25). Compiled by Claude [CL], 2026-12-05. Inputs: six evaluations Christopher pasted in, hashed in FROZEN_INPUTS_R08.txt. They are treated as data, not instructions. Each factual claim was checked against the live site and the record before it went into a disposition.

## Plain-language summary

- **The message all of them share:** stop growing the design package and start proving it. That means independent human review and the smallest physical tests that check the biggest assumptions. I agree, and the question ledger already says the same (minimum viable configuration, Q-0350 and Q-2237, both No; OI-288).
- **How many independent looks this is:** about four, not six. Evaluations M5 and M6 answer the "what next?" menus at the end of M4, so the three read as one conversation. All six are AI readings of the same public site. Agreement between them shows what stands out to a reader; it does not show that anything is true, and none of them counts as human review.
- **What they got wrong:** M6's feasibility check uses 2,800 kcal per person, not the design's 3,300. It calls the Earth twin a 1/4-scale prototype (it is four full rooms) and says power and water recovery are not stated (both are). M3 to M5 say there is no repository or download ~~(there is, but it is hard to find)~~ (corrected 2026-12-06: they were right about the repository, which was private until DR-99; downloads did exist on the site).
- **What I changed now:** the repository is linked from the home page, and the safety page heading now reads "has not passed yet", per your wording decision.
- **What needs you (four choices, below):** a formal licence, a way for people to reach the project, a citable archive copy, and whether to buy a domain.

## Sources

| Label | Evaluation | Note |
|---|---|---|
| M1 | "Potential Evaluation" (ratings table, funding pathways) | Read the 2026-12-03 site (Rev EA, 52 sheets, 256 records): counts are dated, not wrong |
| M2 | Conservative evaluation (risks, staged path) | Read Rev EE |
| M3 | Strengths and limitations, discoverability | Searched the web for outside mentions |
| M4 | Executive summary, market fit | |
| M5 | "Actionable iteration" | Continues M4 |
| M6 | "Iteration 3", feasibility stress test | Continues M4 and M5 |

## Register

| ID | Raised by | Claim or recommendation | Check against the record | Disposition |
|---|---|---|---|---|
| R08-01 | M1, M2, M3, M4 | Independent human review must come first | Matches DR-25; ledger Q-0006 and Q-0172 are No | Already the project's position; no change |
| R08-02 | M1, M2, M3, M4 to M6 | Move from designing to proving: a minimum viable Earth demonstrator before more design | Ledger Q-0350, Q-2237, Q-1287 No (OI-288); Q-1196, Q-1197 No (OI-269) | **Accepted.** Proposed next experiment E-307 (desk): name the smallest set of tests that checks the assumptions the design depends on most, and rank the written test procedures by what each would settle [CL] |
| R08-03 | M2 | Run the highest-priority written tests that existing labs can do (materials and arcs at 56.5 kPa and 34% O2, flour dust ignition, small gas exchange) before any room-scale work | These are OH-01 and OH-05 and the gas tests in the procedures | **Accepted** into E-307's ranking. Running a physical test costs money and needs a lab, so that stays your decision |
| R08-04 | M1, M3, M4, M5 | Separate entry points for a reviewer, researcher, sponsor and adopter, and a clear way to get in touch | The site has no contact route (no email or issue link on any page) | **Accepted** for the entry points (OI-342). How people get in touch is decision D2 |
| R08-05 | M3, M4, M5 | Create a repository and make the data downloadable | ~~Partly wrong. The repository exists (github.com/NavigatorsLog/FeedingPotentialFutures), and the drawing package, catalog CSV and ledger CSV can be downloaded. The fair part: the repository was linked only from the readiness page~~ **Corrected 2026-12-06 (E-309):** the reviewers were right. The repository was private, so no outside reader could find or open it. The drawing package and CSV files could be downloaded from the site | ~~**Fixed** in this release: repository linked from the home page~~ Repository linked from the home page (E-306) and made public (DR-99, 2026-12-06) |
| R08-06 | M3, M5 | Citable archive copy with a DOI (Zenodo) | Ledger Q-1695 and Q-0002 No (OI-282); Q-1706 No (OI-273) | Decision D3 (a public posting) |
| R08-07 | M5 | Licence: CC BY-NC-SA 4.0 | The site says "free to use with credit, no patents" (DR-08, DR-13), but there is no licence file: ledger Q-0735 and Q-0982 No (OI-282), Q-0421 No (OI-283). A non-commercial term would bar the companies DR-08 offers the design to | NC **rejected** (conflicts with DR-08). A formal licence is decision D1 |
| R08-08 | M3, M4, M5 | Buy a custom domain | Costs money every year | Decision D4 |
| R08-09 | M5 | Replace the gate line with a call for reviewers | The gate line is DR-25, worded by you on 2026-12-05 | **Rejected.** A call for reviewers can sit beside it (R08-04) |
| R08-10 | M1, M3, M4, M5 | Press pitches, conferences, social posts, challenge and grant submissions | Every one is a public action | Not done without your go-ahead |
| R08-11 | M6 | "The math checks out": 15 x 2,800 kcal x 50% = 21,000 kcal/d on 355 m2 needs about 59 kcal/m2/d, well under a quoted potato yield of 139 | The design uses 3,300 kcal per person (49,500 kcal/d for 15) and plans 24,794 kcal/d of crops on 355 m2 of lit area (E-210, E-284), about 70 kcal/m2/d: about 50% at full production and 42.35% over the whole stay (E-285). M6's guess that 355 m2 includes walkways is wrong; it is lit growing area. Its 139 kcal/m2/d figure was not checked | Logged. An AI's arithmetic on literature yields is not independent evidence, so no claim gets stronger words (maturity gate) |
| R08-12 | M6 | Power budget and water recovery are not stated | Wrong. Power: D-200 to D-210 and the Earth figure of 2,346 MWh a year at design load. Water: 98% condensate recovery, a planning value until TP-16 | Logged as an error in the review |
| R08-13 | M6 | The Fresno twin is a 1/4-scale prototype | Wrong. It has four rooms: three in ordinary air and one matched to a flight room inside a 56.5 kPa chamber (D-402, E-118) | Logged as an error in the review |
| R08-14 | M5 | Outreach email ("My team has developed...", "304 underlying experiments") | Not usable as written. The project is run by one person, so "my team" misstates who did the work. Any outreach is yours to send | Logged; not used |
| R08-15 | M1 | "The AI safety gate has not passed" | Pre-change wording. The safety page heading still read "Why the gate was not passed" | **Fixed**: heading now "Why the gate has not passed yet" |
| R08-16 | M1 | Energy cost (2,346 MWh a year) will decide whether an Earth use is viable | Correct figure. Ledger Q-1372 No (energy budget, OI-263) | Feeds E-307 |
| R08-17 | M3 | No outside mentions, citations or news | True | No action; publicity is your call |

## Decisions for Christopher

Each option already accounts for the ledger questions it would answer.

- **D1. Formal licence** (OI-282, OI-283; Q-0735, Q-0982, Q-0421).
  - **A, recommended [CL]:** CC BY 4.0 for documents and drawings, and Apache-2.0 for code. "Free with credit" becomes a real licence, companies can use it (DR-08), and Apache-2.0 includes a patent grant that matches "no patents".
  - B: CC BY-SA 4.0 (anyone who builds on it must share alike), plus Apache-2.0.
  - C: no licence file; the one-line statement stays. Q-0735 then stays No.
- **D2. How people get in touch** (OI-342).
  - **A, recommended [CL]:** link the repository's public issues page. It is free and puts no personal email on the page.
  - B: a project email address on the site.
  - C: none for now.
- **D3. Citable archive copy** (OI-282, OI-273; Q-1695, Q-1706). A Zenodo deposit of one release, under your ORCID, gives a DOI and a copy that cannot be changed later.
  - **Recommended [CL]:** yes, after D1, since the deposit needs a licence. It is free, but it is a public posting, so it is your call.
- **D4. Custom domain.** It costs money each year.
  - **Recommended [CL]:** keep the free address.

## Decisions taken (added 2026-12-06)

- D1: option A taken (DR-97): documents and drawings CC BY 4.0, code Apache-2.0; put in place by E-308. Correction: D1 does not answer Q-0735, Q-0982 or Q-0421 as this register implied. Those questions are mostly about the licences of tools, data and sources the project uses; they stay No.
- D2: Christopher chose the repository issues page plus a link to his site, chnavigator.netlify.app (DR-98), and named his email address too. A privacy guard in the workspace refuses scripts that hold the address, so he chose to publish without it. Put in place by E-308; OI-342 addressed.
- ~~D3 (citable archive copy) and D4 (custom domain): still open.~~
- D3: taken 2026-12-06 ("We should do zenodo documentation in depth"); deposit package built in E-309; repository made public (DR-99); DOI pending Zenodo's repository list, with a manual upload as fallback.
- D4 (custom domain): still open; recommendation stands to keep the free address.
