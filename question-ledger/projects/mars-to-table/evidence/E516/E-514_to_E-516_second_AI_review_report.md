# E-514 to E-516: an outside AI review of Rev GA (R-12), checked point by point
2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. The review is by ChatGPT, supplied by Christopher. It was treated as something to check, not as instructions. An AI review is not the human review this project needs.

## In plain words
- **It was useful.** It lists 26 items. Seven were right and are fixed here. One was right that a test was wrong, but had the reason backwards; fixed too. Four are partly answered. Thirteen were already on record as open items, holds or known limits. One is not so.
- **Its most serious item, the water cut:** it said our simulator test removes the crew's thirst, so the base could pass falsely. We ran it. The opposite happens: all 15 people die within a week beside full tanks. The test closed the taps, not the supply. Corrected, and a real 90-day supply cut leaves everyone alive.
- **Its best question, does each food come in when the menu needs it:** nobody had checked. Weekly picking does supply every meal. But the menu eats the whole harvest, to within half a percent, so whatever spoils must come from Earth food. The crop plan keeps 4.8% in hand against the rule that Earth food is at most half (E-213), but nothing is set aside to replace a loss. That is new (OI-607).
- **The claims page was behind.** Checked against Rev GB, 14 of the 20 claims stand as written or are not drawn; 6 needed a correction. A check now runs at every release.

## E-514: the water cut
| What was cut on day 20 | Alive at the end | Lowest drinking water |
|---|---|---|
| Nothing | 15 of 15 | 7,500 L |
| Crew's and crops' taps, 7 days (the old test) | **0 of 15**, first death after 36 to 42 h | 8,100 L, untouched |
| The make-up supply, 90 days, everyone still asking | 15 of 15 | 1,400 to 6,400 L |
| The supply and the crops' grey water, 7 days | 15 of 15 | 7,400 to 10,500 L |

Two runs each. BioSim keeps count of what each person needs; closing the tap does not switch that off. The review was right that the crops still drew grey water (410 to 460 L in the week). The tank sizes are the simulator's allowances, so this does not say how long the real base lasts.

**We had caught this before and lost the fix.** The first live run of 2026-11-23 cut the crew's water too; its amendment said so and changed it to a cut of the crops' top-up (E-052, A1). That change stayed in one notebook and never reached the package, which every later copy carried on. No result still in use rests on the old test: the quick model's water figures (C-262) come from its own code.
**Also found:** the settings for the bigger crop plan still carried the earlier plan's power, 267.78 kW instead of 283.44. Rerun with the right value: no difference. Corrected.
The package is now v0.6.6, with a README that says which plan it runs, that it has been run live, and what stands in for what.

## E-515: harvest against menu, food by food
| Crop | Harvest in 14 sols, kg | Menu uses, kg | Oldest eaten, picked weekly | Storage life, low end | Pick at least every |
|---|---|---|---|---|---|
| Kale | 3.15 | 3.15 | 8 sols | 10 days | 7 sols |
| Lettuce | 5.40 | 5.40 | 8 | 7 | 4 sols |
| Pepper | 8.19 | 8.19 | 8 | 7 | 4 sols |
| Mushroom | 14.9 | 15.0 | 8 | 3 | 1 sol |
| White potato | 104.1 | 104.6 | 8 | months | 7 sols |
| Sweet potato | 83.5 | 83.4 | 8 | months | 7 sols |
| Wheat | 51.6 | 51.9 | 8 | dry | 7 sols |
| Dry bean, peanut | 3.8, 2.5 | 3.8, 2.5 | 8 | dry | 7 sols |

- The picking rule in the last column is adopted [CL]. It uses the careful end of published storage lives.
- To start, the store needs up to about 43 kg of potatoes, 42 kg of sweet potatoes and 24 kg of wheat in hand.
- If planting starts only when the crew lands, 3 of the 36 dishes can be cooked for the first 90 days, 20 by day 118 and all 36 by day 132. The plan is to plant 132 days ahead; if that fails, there is no bridge menu (OI-608).

## E-516: claims, counts and older pages
| Claim | What was wrong | Now |
|---|---|---|
| Water, Mars page | 2,340 kg a day, from the earlier crop plan | 2,512 (D-300) |
| Getting out | Longest walk 10 minutes, 20 at a careful pace | That is with both ways open; with the first corridor segment on fire, 11.7 and 23.7 (D-700) |
| Cooling, Earth | Saves 9.5 t of water a day; HOLD 120 open | 10.5 t (D-402); hold settled |
| Power, Earth | "Generator not yet sized"; HOLD 84 open | 100 kW diesel (D-202); hold settled |
| Air for the crops, Moon | The 9 kg of CO2 is on no sheet | Said so |
| Rooms, Mars | 7.7 m across | The metal shell; 7.85 m over the insulation (D-802) |

Also fixed: the data file that said Rev FR and 53 sheets, the 53 on two pages (57), and the two older connection pages, which now say they were drawn from Rev EG.

**Found on the way, by the ledger's own blind readers:** the site map still said 29 drawings, and the count check could not see it. Both are fixed. And of the 161 releases since E-296, 58 were never checked against the live site, though our answers said each one was. The answers now say so. The claims page also said 10 claims had been corrected when 12 have; the page, its table and its data file are now compared at every release. And "do the public counts match?" is now answered No until this release has been checked on the live site.

## Every point of the review
| Item | Verdict | Where |
|---|---|---|
| A-001 baseline file stale | Right, fixed | E-516 |
| A-002 claims page at Rev DZ | Right, fixed. The page did say so | E-516 |
| A-003 water test removes thirst | **Wrong way round**, but the test was wrong; fixed | E-514 |
| A-004 crops' grey water stays on | Right, fixed | E-514 |
| A-005 README and labels say P9, "no live run" | Right, fixed | E-514 |
| A-006 pepper and kale stand-ins | Known (C-259). Now sized: 10.3 m2, 1.2% of grown calories | README |
| A-007 mushrooms not in BioSim | Known. 1.4% of grown calories | README |
| A-008 power totals need boundaries | Mostly on record: E-340 defines 11 totals. They are now on the claims page. Still open: losses, and a list of real machines | OI-263, OI-591 |
| A-009 harvest against menu | Right, a real gap. Done | E-515 |
| A-010 make-up water is an allowance | Known; the site's water supply is somebody else's part | README |
| A-011 drawings page says 53 | Right, fixed | E-516 |
| A-012 room loads differ by 8% | On record | HOLD 180, OI-591 |
| A-013 water in crop residue 16 to 66 kg a day | On record; needs a test | HOLD 181 |
| A-014 recovered nutrients unproven | On record; needs a test | HOLD 146 |
| A-015 safety channels may share a fault | On record | HOLD 72, OI-267 |
| A-016 floor and racks | On record | HOLD 186 |
| A-017 floor openings | On record; next in line | HOLD 187, OI-603 |
| A-018 hatch mock-up | On record; needs hardware | HOLD 174 |
| A-019 vessel margin and proof test | On record | HOLD 65 |
| A-020 second connector | On record | HOLD 64 |
| A-021 older walkthrough pages at Rev EG | Right that they are old; they said so. Now they name the current set too | E-516 |
| A-022 no schedule for each room | Not so: D-100, D-300, D-301, D-310, D-311 and D-321 list G1 to G4 one by one | None |
| A-023 are the two nutrient pumps really separate? | Partly answered: they are on separate essential buses (E-067). One shared suction, filter or controller is not ruled out | OI-267 |
| A-024 air, coolant and CO2 not one model | Partly: each is worked out per room, but no single model joins them | OI-606 |
| A-025 control links left out of the older pages | Known and stated on the pages; they are on D-210 and D-600 | None |
| A-026 can people reach and swap parts? | Partly: the newer walkthrough places parts at real sizes (E-513); reach for repair is not checked | OI-606 |

**Taken up next: its one-number test.** Raise the light in room G4 by 10% and see whether every number that should move does (OI-606). Christopher describes the project's measurements as nodes that talk to each other. This is the way to find out where they don't.

**Not followed:** its first advice, to stop designing and find human reviewers. Christopher answered that in the review itself. Human review stays the gate on everything (DR-25).

## Limits
The simulator is one model. Storage lives come from extension tables for Earth cold rooms, read by extract. Agreement with a drawing does not prove the drawing right.
