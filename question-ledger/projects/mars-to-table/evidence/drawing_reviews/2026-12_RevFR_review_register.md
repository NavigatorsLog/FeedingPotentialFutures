# Rev FR drawing reviews: what they found and where each fix stands

Date 2026-12-28, updated 2026-12-29 (Rev FW). AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

Two AI reviews of the Rev FR drawings were made on 2026-12-20 (sheet D-400, 10 findings) and 2026-12-21 (all 53 sheets, 32 findings). They sat in Christopher's Drive and were not logged until today. That was Claude's miss. Neither is a human check. The batches come from the plan Duet wrote on 2026-12-28.

"Checked" means Claude compared the finding with the drawings or records. "Reported" means only the review and Duet say so, and it gets checked when its batch comes up.

## The 32 findings of 2026-12-21

| # | Finding | Batch | Status |
|---|---|---|---|
| F1 | Escape times on D-611 use rooms larger than D-400 draws | 1 | **Done** (E-475, Rev FS) |
| F2 | The switch that proves dust extraction sits on the purge branch, not the milling loop (D-500) | 3 | ~~Reported~~ **Checked, right. Done** (Rev FW, E-487): the switch sits between the fan and the tee |
| F3 | The emergency stop misses three powered stations; D-412 and D-413 disagree | 2 | **Checked, right. Done** (E-483, Rev FT): own hardwired contactor K-STO2-HV-Gn |
| F4 | Safety functions credited against catastrophic hazards have the lower level on D-610 (SF-46, SF-19, SF-42; Duet adds SF-07, SF-28, SF-26) | 1 | **Done** (Rev FS); SF-09, SF-10 and SF-24 had no level either and got one |
| F5 | The G4 feeder needs a 700 A breaker; D-206 names a range that stops at 630 A | 5 | ~~Reported~~ **Checked, right. Done** (E-488, Rev FW): two 350 A feeders |
| F6 | Four coolant line numbers each name two pipes (D-320, D-311) | 4 | ~~Reported; part was already in OI-417~~ **Checked, right. Done** (Rev FW): discharges are -21 and -22, reliefs -23 and -24; cold-plate tees drawn |
| F7 | CO2 to the commons has no source on any sheet | 3 | ~~Reported~~ **Checked, right. Done** (E-487, Rev FW): drawn from SK-CO2-HAB; store 370 kg |
| F8 | The thermal-mass water loop is not carried through the set | 1, 4, 5 | ~~Panels labelled on D-400 (Rev FS); the rest reported~~ **Done** for line number, load and shed list (Rev FW); fill, drains and leak check in OI-535 and OI-547 |
| F9 | The Earth twin supplies 10 C coolant where the loop needs 4 C | 5 | **Checked, right** (E-138 used 10 C, E-195 set 4 C). **Done** (E-488, Rev FW): 4 C; HOLD 120 resolved |
| F10 | 14 trips have no set point and no HOLD | 2 | **Checked, right. Done** (E-483, Rev FT, D-612); five wait for one maker value, HOLD 172 |
| F11 | The title blocks name a check from 43 revisions ago | 1 | **Done** (Rev FS) |
| F12 | The Mars power sheet carries earlier loads (D-203) | 5 | ~~Reported~~ **Checked, right. Done** (Rev FW) |
| F13 | Three resolved HOLDs are still used as open | 3, 4, 5, 6 | ~~Reported~~ **Checked, right. Done** (Rev FW) |
| F14 | A placeholder was printed as a value (D-210) | 5 | ~~Reported~~ **Checked, right. Done** (Rev FW): a line of the program sat behind a comment mark |
| F15 | The battery's one hour is described two ways | 5, 6 | ~~Reported~~ **Checked, right. Done** (Rev FW): survival loads about 1.3 h on one unit, 2.6 h on both; whole bus about 25 min. HOLD 25 reworded. The finding's own arithmetic used nameplate energy, and so did my first fix |
| F16 | Safety feeders are drawn but not in the schedule (D-205) | 5 | ~~Reported~~ **Checked, right. Held:** HOLD 184, OI-596 |
| F17 | The one-line drawings leave out devices other sheets need | 5 | ~~Reported~~ **Checked, right. Done** (Rev FW): D-200 Detail 1 and D-210 |
| F18 | D-600 shows one sensor where other sheets show voting | 2 | **Checked, right. Done** (Rev FT) |
| F19 | The room heater trip breaks the sheet's own rule (D-612) | 2 | **Checked, right. Done** (E-483, Rev FT): 16.0 degC |
| F20 | Four tags name more than one item, or one item has two tags | 2, 3, 5 | ~~Ethylene filter done (F-TC-Gn, Rev FT); the rest reported~~ **Done** (Rev FT and Rev FW) |
| F21 | Three commons services are described but not drawn | 3, 4 | ~~Reported~~ **Checked, right. Done** (E-487, Rev FW, D-501 Detail 1); condensate path HOLD 182 |
| F22 | Galley water differs by about a third (148 against 109) | 4 | ~~Reported~~ **Checked, right. Done** (E-488, Rev FW): 154 kg/d |
| F23 | Radiator area is given twice, from two old loads | 3, 5 | ~~Reported~~ **Done** (E-485 and Rev FW): 813 to 1,473 m2 on both sheets |
| F24 | Five notes contradict work that is now drawn | 2, 3, 5 | **Checked, right. Done**, all five (Rev FT) |
| F25 | The Lookout is drawn on the wrong vessel (D-401) | 3 | ~~Reported~~ **Checked, right. Done** (Rev FW) |
| F26 | Heater gas gauges have two reading intervals | 1, 2 | **Done** on D-611 (Rev FS) and D-340 (Rev FT) |
| F27 | Galley light dimming goes to a controller not shown to dim lights | 5 | ~~Reported~~ **Checked, right. Done** (Rev FW): each CTL-Gn |
| F28 | Earth heat rejection leaves out the commons' 5 kW | 5 | ~~Reported~~ **Checked, right. Done** (E-488, Rev FW): 296.1 kW |
| F29 | Eight safety sensors are drawn outside the room they measure | 3 | ~~Reported~~ **Checked, right. Done** (Rev FW) |
| F30 | Four sheets keep earlier crop-plan figures without saying so | 5, 6 | ~~Reported~~ **Done** (Rev FW): updated or labelled as the earlier plan |
| F31 | Smaller numbers that disagree | 1, 3, 4, 5, 6 | ~~Route and margins on D-610 done (Rev FS); the rest reported~~ **Done** (Rev FS to Rev FW) |
| F32 | Housekeeping: tag ranges, unit note, cut-off text | 4, 5, 6 | ~~Reported~~ **Done** (Rev FW); tank and pump sizes HOLD 183 |

## The 10 findings on D-400 of 2026-12-20

| # | Finding | Status |
|---|---|---|
| A1 | The spine volume (234 m3) leaves out its end cap; with it about 239 m3, total 3,908 | **Done:** the rule is stated, 234 kept (Rev FS) |
| A2 | Cylinder and overall lengths don't add up as printed (13.7 is 13.67) | **Done** (Rev FS) |
| A3 | The sheet doesn't say which wall the volumes are inside (the 0.03 m skin) | **Done** (Rev FS); tested in E-475: with the liner instead, times fall about 6% |
| A4 | Printed source E-117 and linked source E-128 differ for 3,903 m3 | **Done:** E-333 (Rev FS) |
| A5 | Two "before" volumes, 1,612 and 1,270 m3, with no explanation | **Done:** row reworded (Rev FS) |
| A6 | Note 6 uses 50 mm aerogel while HOLD 63 still holds the insulation | ~~Batch 6~~ **Done** (Rev FW): note says 50 mm is a planning value |
| A7 | HOLDs don't give a range, a decider or what changes | ~~Batch 6~~ Open: OI-597. Each hold names its open item, which says who decides; most have no range |
| A8 | Nothing says how the 27 m spine is shipped | ~~Batch 6~~ **Done** (E-484, Rev FU, D-801): shipped in pieces |
| A9 | No tolerances stated | ~~Batch 6~~ **Done** (Rev FW): the sheet says none are set |
| A10 | No temperature range or thermal movement for the spine | ~~Batch 6~~ **Done** (E-488, Rev FW): 72 mm on Mars, 114 mm on the Moon |

## Found while checking [CL]

- **The site's Q&A page said a 25 mm hole leaves "at least 24 minutes".** It is as little as 14. Neither review looked at the site. Corrected.
- **D-400 calls the 100 mm hole the design hole; D-611 calls it beyond design.** Fixed in Rev FS.
- **The program that draws the sheets after Rev FL was missing.** Rebuilt the same day (E-476). All sheets and their full text records for every revision are safe.
