# E-308 report: licence (DR-97) and contact route (DR-98) put in place, with a Where to start section

AI safety gate not yet passed; human review required (DR-25). Claude [CL], 2026-12-06. Preregistration amendment 1 hashed before any run (prereg_E308_v2.md ecdc6dd2).

**Verdict: PASS.** All five rules passed, and the decoy failed as it should.

## Plain-language summary

- **Licence (DR-97, your decision on my recommendation).**
  - Documents and drawings are CC BY 4.0: anyone may use them, including commercially, with credit.
  - Code is Apache-2.0, which adds a patent grant matching "no patents".
  - The repository now has LICENSE, LICENSE-docs and NOTICE files. Every page footer and the home page state the licence.
- **Contact (DR-98).** Every page footer links the repository's issues page and your site, chnavigator.netlify.app.
  - **Change to what you asked for:** you named your email address, but a privacy guard in this workspace refuses any script that holds it. You chose to publish without it, so your site is the route to it.
- **Where to start.** The home page now has a section for each of the four kinds of visitor: reviewer, researcher, sponsor and adopter. Each one links to its starting pages. This closes OI-342.
- **One correction to R-08.** I said the licence decision would answer three ledger questions. It doesn't: those questions are mostly about the licences of the tools, data and sources the project uses. They stay No, now with the reason stated.

## Rules

| Rule | Result |
|---|---|
| R1 all 22 pages with the site footer carry the licence, issues and portfolio links | PASS |
| R2 repository LICENSE is the unaltered Apache-2.0 text | PASS |
| R2b LICENSE-docs names CC BY 4.0 and links its legal code | PASS |
| R3 home Where to start block names the four audiences, and all its local links resolve | PASS |
| R4 privacy control: no email address on any page or report | PASS |
| Decoy: a broken link planted in the block must fail R3 | Behaved as intended (FAIL on the decoy) |

## Amendment

The first preregistration and evaluation required the email address on every page. After the privacy guard refused it and Christopher chose to publish without it, both were superseded before any run (amendment 1). They are kept in Claude's working folder but withheld from the published evidence because they contain the address. Their hashes are a6e7c8b1 and 3278cec2.

## Ledger

Q-0735, Q-0982 and Q-0421 stay No. The project's own licence is now documented (DR-97), but the licences, costs and availability of the tools, data and sources it uses are not (OI-282, OI-283).

## Files

prereg_E308_v2.md, eval_e308_v2.py, apache_reference.txt, FROZEN_HASHES_E308_v2.txt, eval_real.txt, eval_decoy.txt. In the repository: LICENSE, LICENSE-docs, NOTICE.
