# E-556 and E-557: who shuts the corridor's air openings, and do the small loads fit?

Written 2026-12-31, before either program was run. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Why
OI-641: since Rev GQ each piece of the corridor has one air opening out and one back, 48 m3 an hour, with a hand shutter. No rule says what happens in smoke, in a meal or in a night boost. E-553 said the corridor "lasts 1.5 hours" without air. But a double sitting lasts 137 minutes (DR-94), and the 1.5 hours count from clean air, not from air in which two people have already worked. So that sentence may be too kind. And seven small loads are in no power total.

## E-556: the openings
**What I measure with.** (a) One piece of corridor as one mixed volume, carbon dioxide from two people at work, minute by minute over three days, the worst one-hour average. (b) The room oxygen model of E-522 with the damper rule of E-522 A4 and the lamp rule of E-544, unchanged; only the air left for the rooms is new. (c) Smoke that passes an opening: flow times the time until a device shuts it, by E-540's rule.

**Ways.**
- A: always open, no device (as drawn, nobody shuts them).
- B: shut by hand or clock in every meal and every boost.
- C: a small spring damper in each opening. It opens when its piece reaches 2.3 mmHg of carbon dioxide and shuts at 1.8 (the sensor is there already). Smoke or loss of power shuts it. Only pieces with people in them take air.
- D: like C, but also shut in meals and boosts.

**Rules.**
1. Two people at work in one piece, at any hour and for as long as they like: at most 3.0 mmHg of carbon dioxide as a one-hour average, meals and boosts included.
2. The commons keep their 670 m3 an hour in a meal.
3. In every case of E-544 (4 wheat figures, 3 dark shares, 2 air paths; each room boosted in turn, and now the meals) no other room rises more than 0.5 point over the corridor, with the lamps allowed to dim. In the cases with wheat at 96 the lamps lose at most 1% of the day's light [CL].
4. Smoke: with any one device stuck, at most 1.65 m3 of smoky air passes from one space to another by way of an opening.
5. Nothing opens by itself after smoke.
6. Of the ways that pass, the one with the fewest parts.

I judge C with people in one piece (48 m3 an hour) and report two and three pieces (96, 144) without judging them.

**Control.** With the air of E-522 and no opening the room model must give E-522's and E-544's own numbers. **Decoy.** An opening stuck shut must fail rule 1.

**What I expect.** P1: A fails rule 2. P2: B and D fail rule 1. P3: C passes, and the lamps lose less than 0.3% of the day's light. P4: smoke is no issue for any way, because the duct valves of E-543 already shut first.

If no way passes, the corridor gets a rule for people instead (nobody works there during meals), and the record says so.

## E-557: the small loads
**What I measure with.** run_E539_A1.py, unchanged, with the seven loads of inputs_E556.json and the winner's dampers added to its inputs; the class list gets one new name, SL-SP-01 (the surface lock, no power of its own).

**Rules.** (1) Every machine name on the 75 sheets has a class. (2) Worst hour with all small loads on at once: at most 95% of four reactors on both worlds; with a cooking burst at most 100%. (3) Crop light with a reactor out moves less than 0.5 point against Load_shed_plan_v9; else the sheets are redrawn. (4) The printed totals of D-200 are changed if they no longer round to the same number.

**Control.** Without the new loads the program must give E-539's results exactly. **Decoy.** One class taken out must leave names over.

**What I expect.** P5: 0.1 to 0.4 kW on average, at most 0.5 in the worst hour; the worst hour on Mars comes within 0.5 kW of its limit but holds. P6: light moves less than 0.2 point.
