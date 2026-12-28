# E-474: does the priced parts list make a seed cassette that works? (TP-37, DR-192)

Date 2026-12-28. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Desk model only: nothing has been built and no money is approved.

## Plain-language summary

- **No, not as listed.** The cassette is a small box that dries wheat seed, chills it, then waters it on command. Its parts were priced (E-447) before anyone checked that they work together.
- **Three problems:**
  - **It could not dry anything.** A sealed box holds about 0.08 g of water in its air. Between 2 and 4 g has to leave the seed heads.
  - **The heater is far too strong.** If the 50 watt pad stuck on, the box would reach about 80 to 98 C and cook the seed.
  - **The cooler is borderline.** It held 4 C in only 56 of 100 cases.
- **All three have cheap fixes on paper:** two thin vent tubes, a 10 watt pad, and bigger fins with a 120 mm fan.
- **Drawing it in 3D caught a fourth problem.** The tray, fan and fins did not fit in the first box, so it grew from 140 to 160 mm.
- **You can turn it, run it and see the heat, air, water and electricity move:** site page model/seed_cassette.html.

## Results

Share of 20,000 draws in which each job works, with every uncertain number varied across its range. The rule was 95% for "works" and under 50% for "does not work".

| Job | As priced | Version 1 | What changed |
|---|---|---|---|
| J1 Hold 4 C | 56% marginal | 99.5% works | outside fins 0.15 to 0.25 K/W, inside fins 0.2 to 0.4 K/W |
| J2 Hold 28 to 30 C | works | works at 10 W | needs 0.2 to 8 W |
| J3 Dry in a sealed box | 0% does not work | not used | |
| J4 Dry with a 1 L/min vent | works | works | two tubes, 6 mm bore, 100 mm long |
| J5 Stay under 45 C, heater stuck on | 0% does not work | works at 10 W (31 to 39 C) | 10 W pad; the limit is about 15 to 23 W |
| J6 Power supply big enough | 56% marginal | 99.5% works | follows from J1 |
| J7 160 mm is tall enough for 8-day shoots | 71% marginal | 71% marginal | nobody has measured the shoots |

- **The vent needs no valve.** With the fan off, the long thin tubes let in only about 0.08 g of damp over the 4 chill days (limit set at 0.1 g).
- **Energy:** 1.4 to 3.4 kWh for a 9-day cycle.
- **What decides the cooling:** the outside fins and the room temperature matter most, then the quality of the cooler module. The foam hardly matters.

## Predictions

| Prediction | Outcome |
|---|---|
| J1 works | **Wrong: marginal** |
| J3 does not work | Right |
| J4 works | Right |
| J5 fails at 50 W, works at 10 W | Right |
| J7 marginal | Right |

- **Control:** the cooler model's resistance came out at 1.75 ohm against 1.98 printed on the datasheet, inside the 15% limit.
- **Decoy:** the same cooler on a bare metal box held 4 C in under 1 of 100 cases. Caught.

## Limits

- Most ranges are Claude's estimates [CL], not measurements. The first ones to replace: shoot height, the weight and water content of fresh heads, and the real performance of the fins.
- Version 1 uses the same model with better parts. It checks the arithmetic of the design and is not independent evidence.
- The 45 C ceiling for damp seed is an assumption to check before building.
- It does not cover how fast heads dry, whether seed sprouts, mould, or low gravity. The water step also relies on gravity holding the heads down.
- Maturity 1: one desk look.

## What this changes [CL]

1. **TP-37's parts list needs three changes before anyone buys:** a 10 W pad, a tower-type cooler with a 120 mm fan, and two vent tubes. E-447's prices don't include them (OI-565). TP-37 itself is frozen, so this is a note for its first amendment.
2. **One free test settles the box height:** grow ten wheat seeds on wet paper in a tall glass for eight days and measure the shoots.
3. **The method works for other parts.** A 3D drawing at real size plus an energy balance found four faults in a design that had passed review as text.

## Sources

- SRC-349: TEC1-12706 cooler datasheet (HB Corporation). SRC-276 and TP-37 for the drying and chilling steps. E-447 for the parts.
- Made with the process-potential method (Christopher's maker plugin). One note for the plugin: arrows set to run "during" a move keep running after it ends unless "until" is also given.
