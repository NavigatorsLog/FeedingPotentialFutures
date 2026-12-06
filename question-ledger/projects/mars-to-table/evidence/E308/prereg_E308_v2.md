# E-308 preregistration, amendment 1: put DR-97 (licence) and DR-98 (contact route) on the site and in the repository, with entry points (OI-342)

Date: 2026-12-06. AI safety gate not yet passed; human review required (DR-25).

Decisions by Christopher on 2026-12-06: DR-97, documents and drawings CC BY 4.0 and code Apache-2.0 (R-08 D1 option A, recommended by Claude [CL]); DR-98, contact through the repository's public issues page and a link to his portfolio site, chnavigator.netlify.app (R-08 D2, his own combination). He also named his email address as the contact. A privacy guard in this workspace refuses any script that holds that address, so he chose (2026-12-06) to publish without it; his portfolio site is the route to it.

Amendment 1, made before any run: the first preregistration and evaluation (prereg_E308.md a6e7c8b1, eval_e308.py 3278cec2) required the address on every page. They are superseded and withheld from the published evidence because they contain the address. Changes: R1 drops the mailto requirement; R4 becomes "no email address appears on any page or report". The other rules are unchanged.

## Instrument
eval_e308_v2.py reads the built site and the repository. apache_reference.txt is the unaltered Apache License 2.0 text (58d1e17f).

## Decision rules
- R1: every page with the site footer (more than 20) carries CC BY 4.0, Apache-2.0, the portfolio link, the issues link, DR-97 and DR-98.
- R2: the repository LICENSE is byte-identical to the reference Apache-2.0 text. R2b: LICENSE-docs names CC BY 4.0 and links its legal code.
- R3: the home page "Where to start" block names the four audiences (reviewer, researcher, sponsor, adopter) with at least 8 local links, all of which resolve to files.
- R4 (privacy control): no email address appears on any page or report.
- Decoy: with --decoy a broken link is planted in the home block; R3 must then FAIL.
- The release gate and glossary check pass.

## Report either way
All results are published in E-308. This is a site and repository change, not a finding; maturity does not apply.
