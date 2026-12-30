# E-534: a fresh test of the weekly sowing forecast
Navigator's Log R&D, 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher expected that the growing would have to be staggered to the crew that is really there. E-530 found a weekly forecast that did it, but in the same model it was designed in. This is the test it still owed (OI-629).

## In short
- **The forecast as I had it fails.** On new crew calendars in a rougher world it passed 49 of 150. Even where its own beliefs were true it passed only 124.
- **A repaired forecast holds up on calendars it had never seen:** 280 of 300. The lower bound is 0.905 and the bar was 0.90, so it is a narrow pass.
- **It holds up by growing less.** The garden then meets about 32% of the food need, not the 38 to 66% of E-530.
- **A gap nobody had followed up: breath lost outside.** The suits planned for outside work give up their CO2 to vacuum. At 24 hours a week outside, a person loses about 27% of their breath for the plants.
- **Moon and Mars differ.** All 150 Mars calendars pass. On the Moon 130 of 150 do. Of the 20 that failed in all, 19 had a crew that left early and the crops they left behind died. No sowing rule can foresee that.

## How it was tested
The rule's beliefs and the world were kept apart, so the world could surprise it. Each calendar had its own draw of how fast crops grow (wheat at 0.8 to 1.6 times our plan), how much people breathe, 0 to 24 hours outside a week, late and stopped burning, and landings that were cancelled, late, smaller or longer. Crops took up CO2 along the growth curves of NASA's crop model. A calendar passes if at most 100 kg of CO2 has to be brought and at most 5% of the sown area is lost.

| Rule, in the rough world | Calendars | Passed | Lower bound | Food need met, median |
|---|---|---|---|---|
| Forecast as in E-530 | first 150 | 49 | 0.26 | 40% |
| All rooms full (must fail) | first 150 | 0 | 0 | 54% |
| **Repaired forecast** | **new 300** | **280** | **0.905** | **32%** |
| Rule of thumb, 25 m2 a person | new 300 | 275 | 0.886 | 34% |
| Forecast as in E-530 | new 300 | 117 | 0.34 | 39% |

The first 150 were used to find the repair; the new 300 were drawn after it was frozen and used once.

## What hurt most
One thing at a time, the old forecast passed 78 of 150 with only growth varied, 89 with only outside work, 121 with only burning and 124 with only breathing. Without any of these it passed 125.

## The repaired rule
1. Take planned outside work off the breath: 0.087 kg of CO2 for each hour.
2. Sow a batch only if the forecast keeps the store above half, not a quarter.
3. Sow only what the people already there can harvest before the last of them leaves.
4. If the store still falls under a quarter, dim the lights in step, never under 54%.

## Crew hours
With E-407's hand times, small crews (up to 6) spend about 24 hours a week on the garden and stay inside the two specialists' nominal time. They go over the conservative time in 29% of weeks. Large crews on Mars go over the nominal time too; see E-535.

## A full crew of fifteen
With all rooms sown from day 0, the CO2 store lasts a whole stay if people work outside for up to about 12 to 16 hours a week each. At 24 hours, 83 to 135 kg have to be brought (extra sums, not part of the test).

## Predictions
Right: P3 (the rule of thumb fails too, and feeds less where beliefs are true), P5 (holds up, but feeds less than E-530 said), P6 (fits nominal hours, not conservative ones). Half right: P2 (it fails, but growth mattered more than outside work). Wrong: P1 (it fails even where its beliefs are true) and P4 (outside work and dimming were not enough).

## What went wrong in this study
- My list of allowed repairs missed the commonest fault, crops left without people. I added that repair after seeing the first result (amendment A1).
- I tried 84 rules on the first 150 calendars. The winner led by one calendar, so part of its lead was luck. That is why only the new 300 count.
- While writing the inputs I copied one bean constant wrongly. The curve check showed it before anything was frozen.

## Not proven
- **Mars is tested here without its CO2 intake.** The Mars site plan has had one since DR-50 (D-403), and E-530 and this test both left it out. E-535 puts it back.
- Models only. The chances of late, cancelled and early-leaving crews are my guesses, and the pass hangs on them.
- A narrow pass: a few more early leavers and it would fail.
- One suit design is known to vent its CO2. Which suits a base will have is not settled. That bed also takes up water vapour and vents it, which our water sums do not count (OI-630).

**Decision:** DR-222 [CL]. **Sheet:** D-416. **Maturity:** one look at the rule, second at the idea, models only.
