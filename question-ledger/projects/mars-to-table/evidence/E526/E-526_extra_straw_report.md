# E-526: what extra wheat straw does to the waste unit, the CO2 store and the oxygen loop
Navigator's Log R&D, 2026-12-29. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Open item OI-613, from E-522.

**Why.** Wheat measured by NASA and Utah State grows 1.4 to 2.3 times as much plant as our tables plan (E-522). More plant means more straw to get rid of and more CO2 taken in.

## In short
- **None of the six ways out on my list passed every rule.** That is the result under the rules I froze.
- **The waste unit is too small for more straw.** Sending it all to the digester overloads it at every rate. Burning it instead loses too much nitrogen. Baling it leaves the crops short of CO2 at the two higher rates.
- **The real worst case is smaller than I feared.** The highest cases assumed that all extra growth is straw. Measured wheat turns 29 to 44% of the plant into grain. If we sow only as much wheat as the grain needs, extra straw stops at about 3 kg a day, however fast it grows.
- **A mix handles that case:** 8.8 kg a day to the digester and 1.7 kg dry to the burner. The digester stays as drawn. The fan, relief valve, gas scrubber and burner get bigger.
- **The CO2 store can run dry in the first months.** Young crops lock carbon away before any straw comes back. Sowing wheat every 10 days instead of every 7 in the first round prevents it, at the cost of about 5% of the first stay's wheat.
- **Two findings that do not depend on wheat.** With only four people in the first phase, the crops run about 0.7 kg of CO2 a day short. And planting 132 days before a crew arrives takes 1.5 to 2.2 t of CO2, not 1.4 t.

## Did my model reproduce the record?
| Check at today's plan | Mine | On record | |
|---|---|---|---|
| Digester gas, m3/h (design, high) | 0.193, 0.290 | 0.194, 0.291 | passes |
| Gas extraction, high, m3/h | 38.3 | 38.5 | passes |
| Drying and burner heat, kW | 0.373, 1.288 | 0.37, 1.29 | passes |
| Oxygen make-up, kg/d | 4.80 | 4.70 (E-217), 4.81 (E-373) | **fails** against E-217, matches E-373 |
| Oxygen peaks, kg/h (out, in) | 0.070, 0.481 | 0.036, 0.502 | passes at 0.05, a loose limit |
| CO2 left over, kg/d | 5.13 | 4.99 | passes |
| Decoy: carbon in standing plants left out | no draw on the store | | behaves as it must |

The two records use different waste figures, which is where the 0.1 kg comes from. I knew that before the run and should have written it into the rules.

## The ways out, extra growth all straw
Waste today is 7.3 kg dry a day. The extra is 3.1, 5.7 and 10.4 kg at 78, 96 and 129 g of oxygen a m2 a day.

| Way out | 78 | 96 | 129 | What stops it |
|---|---|---|---|---|
| O1 all to the digester | fails | fails | fails | load 3.4 to 5.8 g a litre a day (limit 3.0), fan, relief, burner, scrubber |
| O2 extra straw to the burner | fails | fails | fails | only 42, 34 and 25% of the nitrogen comes back (needs 50%); burner |
| O3 all wheat straw to the burner | fails | fails | fails | 14 to 9% of the nitrogen comes back; burner; dryer if the straw is wet |
| O4 bigger digester | fails | fails | fails | fits the load, but the fan, relief, burner and scrubber as drawn do not; 0.4 to 2.6 t more water |
| O6 bale and keep | passes | fails | fails | CO2 short by 3.7 and 11 kg a day |
| O5 less wheat, if the grain comes too | passes | passes | passes | only under the other reading: 72, 58 and 43% of today's wheat area |

Burning extra straw evenly over the day would push the oxygen to be taken out to 0.13 to 0.27 kg/h (limit 0.1). Burned in the 11 to 16 hours when crops make most oxygen, it stays at 0.06 or less.

## After the fact: what measured wheat says
This part was not in the frozen rules. The share of the plant that is grain was 29, 30 and 40% in NASA's chamber (SRC-418) and 41 to 44% at Utah State (SRC-38). "All extra growth is straw" means 29% at 78, 23% at 96 and 17% at 129. The last two are outside anything measured. At 29% and wheat sown to the grain we need, extra straw is 3.0 kg a day at any growth rate. So the waste unit is sized for **10.5 kg dry a day**.

| Waste unit at 10.5 kg a day | Drawn now | Needed |
|---|---|---|
| Digester 2.75 m3 | 2.4 g a litre a day | 2.9, with 8.8 kg a day in it |
| Containment fan FN-C1-02 | 60 m3/h | 70 |
| Relief PSV-C1-01 | 1.9 m3/h | 2.1 |
| Scrubber SCR-C1, 180 days | 35 L | 42 (or 35 changed every 150 days) |
| Burner TOX-C1, mean heat | 1.3 kW | 1.9, and 4.1 m3/h of air |
| Nitrogen that comes back | 60% | 50.4%, just inside the limit |

If wheat really made 129 with only 17% grain, nothing here would be enough.

## The first months
Lowest level of the 370 kg store, crew of 15 from day 0, one sowing a week, waste carbon back after 37 days:

| Wheat, g of oxygen a m2 a day | 56 (plan) | 78 | 96 | 129 |
|---|---|---|---|---|
| Lowest level, kg (below zero means short) | 196 | -95 | -363 | -891 |
| Days short | 0 | 12 | 29 | 46 |

A second sum with smooth sowing gives the same draws within about 10%. More CO2 would mean 95 to 891 kg more, plus tanks. Slower sowing costs no landed mass, so it wins under the frozen rule, but 2.5 times slower is still not enough at 129 with all-straw growth.

**A rule that works in all ten wheat cases tried [CL]:** sow wheat every 10 days in the first round. In week 5 read how much CO2 the wheat takes up, and stop sowing at the area that 29% grain needs. At the first harvest weigh the grain and correct. The store then never falls below 20 kg, and wheat grain in the first 514 days is 89 to 129% of plan. The smallest margin is thin.

## Predictions
Right: O1 fails at all three rates; early planting takes over a tonne. Partly right: the steady CO2 balance stays positive with all-straw growth, but goes negative at 129 if grain comes too. Wrong: I expected the store to empty at 129 and perhaps 96. It also empties at 78.

## What changes
- DR-213: size the waste unit for 10.5 kg a day with the mixed route, burn straw only in the ten brightest hours, and use the sowing rule above.
- The new sizes are not on the drawings yet (OI-620). They go on with the pipe routes in the next drawing revision.
- OI-621: four people in the first phase. Sow 14% less, bring 0.26 to 0.36 t more CO2 for a 514-day stay, or send five.
- Extra growth also takes 0.2 to 0.35 t more plant food salts over 500 days at 78.

## Limits
No plant or digester has been run at 56.5 kPa. Straw share, moisture, heating value and return times are planning values. The scripts of the older waste reports are not at hand, so their sums were rebuilt from the reports. Carbon from toilets and kitchen scraps is not counted. The sowing rule was found after seeing the results.

Sources: SRC-38, SRC-399, SRC-415 to SRC-418. Evidence: `question-ledger/projects/mars-to-table/evidence/E526`.
