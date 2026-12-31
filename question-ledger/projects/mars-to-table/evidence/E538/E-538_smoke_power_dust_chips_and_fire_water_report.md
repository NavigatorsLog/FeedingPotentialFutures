# E-538: what the new things in the commons still lacked
AI safety gate not yet passed; human review required (DR-25). 2026-12-30. Methods written down and fixed before the run; one amendment, dated.

## In short
- **Stair cover:** a magnet holds the cover of stair A open. Smoke, a power cut or a hand lets it go, and its weight and a spring shut it in about 6 seconds, on Earth, Mars and the Moon. There is no latch. From below it takes a push of 40 N on Earth, less elsewhere.
- **Fire water is a large weight that nobody had counted.** With a bottle in every room, as the drawing showed, it would be 2 to 12 t. Two shared sets, each big enough for any one room, do the same for 0.6 to 2.8 t. The spread is that wide because nobody has tested how much mist a fire needs in our air.
- **Power:** the new machines fit on the commons feeder only if they share the 13.5 kW that cooking may use. They then wait a few minutes during the largest cooking bursts. Simply added on top, they would overload the breaker rule.
- **Grain dust:** the thresher gets its own fan and filter. It cannot be filled with CO2 like the mill.
- **Metal chips:** aluminium, stainless steel and brass only, at most 100 g in the tray. No nitrogen bottle may stand in the repair room: one that leaked empty would take most of the oxygen out of it.

## What was asked, and what came out

| Question | Rule fixed before | Result |
|---|---|---|
| Does the cover shut by itself? | With no power, in 3 to 10 s, everywhere | Yes, 6 s with a damper. The turning force on the Moon is 4.9 N m against 1 of friction |
| Can someone below lift it? | 67 N at most on Earth, spring included | 40 N on Earth, 18 on Mars, 10 on the Moon. The old 14 kg cover fails |
| Is the hole shut? | At most 0.01 m2 open with both covers down | First 0.016: failed. With a ledge and a 1 mm gap 0.008: passes (A1) |
| Can it cut people off from air? | A leak upstairs must lift it below 0.5 kPa | It lifts at 0.12 kPa or less |
| Does the commons feeder hold? | D-205's own rule for breakers | Added on top: 200 A needed, fails. Under the cooking limit: 175 A, passes |
| What does it cost in crop light with a reactor out? | Over 0.5 points is flagged | 0.24 points. On Mars the CO2 freezers can wait 14 days on the store. After that they cost 0.8 points more: flagged |
| Can the thresher be filled with CO2? | At most 20% of the crew's CO2 to the habitat (3.1 kg a day) | No: 11 kg a day |
| Does a fan do it? | At most a quarter of the lean limit, 3.7 g/m3 | Yes, with 200 m3 an hour: 3.0 g/m3 at worst |
| May a nitrogen bottle stand in the repair room? | Oxygen may fall 2 kPa at most | No: 13 kPa in that room, though only 0.7 in the whole commons |
| Which way of storing fire water? | Ten minutes with no power; one loss leaves no other room dry; lightest | Two shared sets with two separate pipes |

**Controls.** The breaker rule gives today's 175 A and 300 A, as printed. The cooking line needs the least water, as it must. The stair as drawn and the old cover both fail.

**Predictions:** five of six right. P1 half right: the cover passed in all three places, the gap round it did not.

## Fire water, two nozzles for ten minutes

| Space | Low rate | High rate |
|---|---|---|
| One growth room | 158 L | 877 L |
| Commons floor | 160 L | 892 L |
| Cellar | 116 L | 645 L |
| One piece of the corridor | 150 L | 833 L |
| Cooking line | 36 L | 200 L |

- **Ten minutes** is what the water mist standard asks for at least, or twice the time the fire takes to go out (SRC-451). TP-02 also wants ten minutes with no new flame.
- **0.9 L on each m2 a minute** is a maker's figure for offices (SRC-452), **5** is the US Coast Guard's for ship store rooms (SRC-450). Both were tested in ordinary air. In ours the need may be higher than either.
- **E-537's 5 minutes in the cellar is replaced** by these 10.
- **Nozzles:** the 3D model draws 8 in a growth room. At 9 m2 each it would take about 13.

## What went wrong, and is kept
1. The first gap round the covers was too wide (A1).
2. One shared pipe would have drained both sets if it broke. I had not thought of that before the first run. There are two pipes now, each with its own check valves, and a flow limiter on every branch (A1).
3. E-536 passed the commons feeder on an 80% rule of its own. By D-205's rule the same loads, added on top, fail. Its result stands only because the loads now share the cooking limit.

## What this does not show
- No fire was lit. How much mist puts out a fire at 34% oxygen, and whether chips and dust burn there, needs TP-02, TP-41 and a dust test. A fire protection engineer has to choose the rate.
- The dust figure is a guess of 1% of the crop, about thirty times what EPA measures for handling grain (SRC-454). Inside the drum the dust can be thicker than in the air that the fan draws.
- The place of the second set and the pipes along the corridor are not drawn. Water in pipes can freeze when power fails (hazard group G041).
- The new loads are not in the food system's power total yet: 0.6 kW on average, 1.8 kW more on Mars, against 288 kW.
- In the 3D model the cover is 0.635 m wide, 2 cm narrower than in the sums, so that it falls clear of the food rack beside it.
- Two blind readers found another weak spot while checking an old answer: each growth room duct has a second valve that could stop smoke if a smoke damper sticks, but it is told to shut only when pressure is lost (D-310, ledger question Q-2185). Not fixed yet.
- Weights, spring, friction and gaps are planning values.

**Open:** OI-615 (controls, a dust test, a fire review), OI-627 (chip fire test, noise, proof tests), OI-632 (rate, time, the second set, a fire engineer). HOLD 189, 195, 198.

Sources: SRC-357, SRC-450 to SRC-455; E-189, E-200, E-475, E-533, E-535, E-536, E-537; D-205, D-513, D-514, D-620 (Rev GK). Files: evidence/E538.
