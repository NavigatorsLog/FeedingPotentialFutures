# E-522 amendment A1 (2026-12-29 15:38 PT)
AI safety gate not yet passed; human review required (DR-25). Written after the published figures were read, before any room was worked out.

**What was read** (extracts, not the full papers)
- NASA TM 102788 (Wheeler and Sager 1990), 20 m2 of wheat, 86 days, 534 micromoles for 20 h (38.4 mol a day): net 860 g of CO2 a day (1.12 g a mole); about 40 kg of biomass at harvest (0.93 g of CO2 a mole).
- Bugbee and Salisbury 1988, 79 days, 35 to 150 mol a day: at the top light 60 g of grain a m2 a day with 44% of the plant as grain, so about 136 g of biomass (0.91 g a mole, 1.40 g of CO2 a mole); energy efficiency falls from over 10% at the lowest light to 7% at the highest; growth keeps rising with light.
- NASA NTRS 19900007373, 48 days only, not a whole life: kept out of the range.
- Only one high-light figure could be read, so by the rule the range is taken over all stands: 0.93 to 1.40 g of CO2 a mole. At 115 mol: **78 to 129 g of oxygen a m2 a day**.

**What the rule says:** the range holds BioSim's 96 and not our 56, so our plan is too low for gas. The second look holds: 50 g of dry plant a day needs 56 g of oxygen, and BioSim's own 80 g needs its 96. The two differ in how much plant they grow. Our grain (20 g) is what NASA's own chamber got per mole of light at best (DV-064: 0.17 g, 19.6 g at 115 mol), so the food plan stays; what a real stand adds is mostly straw, and the gas that goes with it.

**What must be worked again, as the rule asks: can the rooms take it?** Each room's exchange air was sized so that oxygen runs 0.5 point above the corridor's, on the day's average at 56 g (E-166, DR-75).
- Instrument: `room_o2_E522.py`: oxygen in each room hour by hour, crops lit for their own hours on the DR-82 schedule, dark breathing 30% of the light rate (10 and 50% also; NASA's stand 48%).
- Control: with a steady average and E-166's flows, the rise is 0.50 point within 0.02.
- Rule: at most 34.7% (D-612's promise), with the corridor at its highest, 34.2%. Alarm 34.8, trip 35.0 (lights off).
- Cases: wheat at 56, 78, 96 and 129 g; flows as printed on D-310 (29 to 52 m3/h) and as today's room table gives.
- Then the flow each room needs, and whether the corridor duct (1,164 m3/h, less 670 for a meal) can carry the sum.
- Also: the CO2 valve cap (twice the planned peak uptake) against the highest measured uptake.
