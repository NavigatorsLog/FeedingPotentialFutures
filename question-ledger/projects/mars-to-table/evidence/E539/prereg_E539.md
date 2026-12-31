# E-539 and E-540: written and fixed before any run
2026-12-30 21:50 PST. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**What I already know.** I have read D-200, D-201, D-205, load-shed plan v8, E-216 and E-538. I reran E-453, E-456 and E-462 unchanged as a check of the copies here (identical). I have not worked out any new total or any new light figure. I noticed on the way that E-538 took "light now" from E-200 (86.5 to 88.8%), which E-216 had replaced by 80.8 to 82.9%.

## E-539: every electrical load once (OI-633)
**Question.** D-200 prints 288.4 kW for the food system. Which loads on the drawings are not in it, and what do they change?

**Instruments.** (a) A list of every machine name on the 66 sheets, made by a script, each name put in one class: in the total, listed beside it, new, no power, habitat's, build or Earth only. (b) E-216's shedding sum, unchanged. (c) E-453's reserve model, unchanged but for the light. (d) D-205's breaker rule and E-488's Earth cooling sum.

**Rules.**
- R1: no machine name without a class. Decoy: with the class of the commons fan coil taken out, the script must say so.
- R2 controls: with E-216's own loads the sum must give 84.0, 82.9 and 80.8% with one reactor out, 48.8% with two and 13.5% with three, within 0.1 point; Earth must give 296.1, 117.6, 413.7 and 421.9 kW.
- R3, four reactors: the worst hour of the day with every load on, robots at 10 kW, must stay within 95% of the power at the loads. With the largest cooking burst on top it must stay within 100%; if not, the lamps dim for those minutes and I say by how much.
- R4: if either end of the one-out light moves by 0.5 points or more from the printed 80.8 to 82.9%, D-201, D-203 and D-204 are redrawn and load-shed plan v9 says so. The plan is rewritten in any case, because v8 still prints the light of the smaller crop plan.
- R5, food: with one reactor out for a whole Mars stay and robots on, the need must stay within the 2.0 t of DR-36. On the Moon 2.0 t must last 201.2 days with one out. The rest is reported, not judged.
- R6, heat: heat is taken equal to electricity used inside the base, plus what the converters inside the base lose. The converter station's loss is shown apart. The radiator range is E-060's, scaled. Mass is added at 102 (Moon) and 146 kg (Mars) a kW, only for loads never charged before.
- R7: the main breaker (4,000 A) and the freezers' 20 A breaker must hold by D-205's rule, with at most 3% voltage drop.
- Freezers run in step with the light: with fewer crops growing, fewer freezers [CL].

**Predictions.** P1: 3 to 6 kW were left out besides what D-200 lists beside its total. P2: one-out light falls by 0.5 to 1.5 points. P3: R3 holds without a burst and fails with one. P4: the reserve still covers one reactor out. P5: the heat figure on D-100 is at least 8% too low.

## E-540: a second way to stop smoke (Q-2185)
**Question.** Can every duct through a wall be shut against smoke by two separate devices, and does shutting the pressure-tight valves on smoke do harm?

**Options.** A: smoke shuts the smoke damper and the pressure-tight valve at once. B: the valve shuts only if the damper does not report shut. C: as drawn. With A or B, a hand switch by each hatch cuts the current that holds the valves open, so it needs no controller.

**Rules.**
- S1: every duct has two devices that shut on smoke, and at least one can be shut by hand without SIS-01.
- S2: with one device stuck, the smoky air that gets through before the other shuts is at most a tenth of what gets through as drawn.
- S3: shutting the tight valves must not trap anyone: five minutes into the fire the pressure in the room must stay under 17 kPa above the corridor (E-518's lever), and it may be at most 10% higher than with dampers alone. If the second half fails, option B is judged by it.
- S4: in the commons with 15 people the CO2 stays under 0.4 kPa for at least 30 minutes.
- S5: fewest added parts among the options that pass.
- Decoys: option C must fail S1. A valve as leaky as an open duct must fail S2.

**Predictions.** Q1: as drawn, the commons ducts have no device that shuts on smoke. Q2: A passes S3. Q3: A wins.

**Maturity.** 1: a desk sum with controls. No fire is lit and no valve is timed.
