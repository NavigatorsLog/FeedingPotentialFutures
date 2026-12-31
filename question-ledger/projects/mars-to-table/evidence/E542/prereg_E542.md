# E-542 and E-543, written before the runs
Date: 2026-12-31, 01:26 PST. AI safety gate not yet passed; human review required (DR-25). Everything marked [CL] is Claude's choice.
Seen before this was written: the figures of E-536, E-538 and E-540, the sheets of Rev GM, and the sources SRC-469 to SRC-484. No sum below has been made yet.

## E-542: can the thresher, the dryer and the root store hurt anyone or start a fire, and what must stop them? (OI-615, HOLD 189)

**Measuring with:** a small second-by-second model of each machine (air, dust, moving part, hot part, power) in which one part at a time is broken. What counts is what the model does, not what I say about it.

**Unit:** one case = one machine design x one thing that goes wrong x one safeguard that is already broken without anyone knowing.

**Thresher designs**
- T0: drum as on D-514 (Rev GM): fan proven by one flow switch, one contactor.
- T1: drum with everything: two different proofs of air, two contactors, brake, bearing switch, magnet at the feed, lid switch with a second latch, a fixed grille under the lid, long feed chute, off on smoke, no restart by itself, runs only while a foot is on the pedal.
- T2: two rubber belts that rub the grain out at 0.45 and 0.90 m/s, one motor for belts and fan, one proof of air, bearing switch, magnet, lid switch with a second latch, a fixed grille under the lid, long feed chute, off on smoke, no restart by itself, foot pedal, two contactors.
- T3: the same belts turned by hand with a crank; only the fan has a motor.
- Decoy T9: T2 with steel rollers at 5 m/s and the flow switch wired to a lamp only. It must fail.

**Things that go wrong:** the fan stops; the filter clogs; a stone or screw goes in; a bearing runs hot; the lid is opened while it runs; smoke in the commons; power goes and comes back; the controller asks it to run with nobody there; a big handful goes in.

**Rules for the thresher**
- A1: where dust can be above the limit in normal work, nothing that can light it may be there by design (metal rubbing or striking above 1 m/s, a surface over 100 degC).
- A2: after any one thing going wrong plus any one broken safeguard, dust above the limit and something that can light it are never there together; no hand can reach moving belts; no power 30 s after smoke; no start by itself.
- A3: the day's crop takes at most 30 minutes.
- Among designs that pass, the least crew time wins, then the fewest parts.

**Explosion sum, for information:** peak pressure of the leanest full burn and of a day's dust in the closed box, by chemical balance (Cantera). Control: in ordinary air at 1 bar it must land within 25% of the 8 to 11.5 bar measured for grain, starch and wood dust (absolute).

**Dryer designs:** Y0 rods and a thermostat; Y1 rods, thermostat, own cut-out switch, fan proven; Y2 flat low-power plates with the cut-out; Y3 elements that shut themselves down as they warm, with the cut-out.
**Rules for the dryer**
- B1: with any one thing going wrong (thermostat stuck on, fan stops, both power faults, smoke) plus any one broken safeguard, no surface goes over 100 degC.
- B2: off within 30 s of smoke, also with one broken safeguard.
- B3: report how warm the crop gets; over 35 degC spoils peanut quality.
- Fewest parts wins.

**Root store designs:** R0 a thermostat; R1 thermostat, second switch that cuts the cooling, one thermometer with a low and a high alarm; R2 thermostat, second switch, two such thermometers, and a cooler of 60 W, which cannot chill the roots fast.
**Rule C1:** after any one failure an alarm comes at least 1 hour before the roots leave 12 to 18 degC, also with one broken safeguard (the switch or a thermometer).

**Predictions**
- P1: T0 and T1 fail A1, because the drum itself strikes faster than 1 m/s where a handful makes thick dust.
- P2: T2 passes; T3 passes A2 but takes over 30 minutes at the slow end.
- P3: Y0 fails; Y1 fails with the cut-out broken; Y2 or Y3 passes.
- P4: R0 fails; with the 0.15 kW machine stuck cooling reaches 12 degC in under 5 hours, and R1 is too fast for its alarm when the switch is broken; R2 passes.
- P5: the peak pressure in the box is between 5 and 8 bar if it is full of dust, and under 0.5 bar for the dust in the air at the limit.

## E-543: the smoke valves (OI-634, HOLD 199, HOLD 72)

**Part 1, how fast.** The 2 seconds on D-310 has no recorded reason. Need time = the longest closing time at which (a) with one of two devices stuck the smoky air that passes is at most a tenth of what passes when a person has to notice, 330 s of flow (rule S2 of E-540, 1.65 m3 for a growth room), and (b) a sound room loses at most 0.5 kPa after the trip through a 100 mm hole next door (largest hole of D-611).

**Part 2, which make.** V1 catalogue spring motor, V2 fast electronic motor with stored charge, V3 spring flap held open by compressed air, V4 spring valve held open by a magnet and wound up by a small motor (own design, motion worked out).
- M1: closes within the need time at its worst (weak spring, dry seal, stiff damper).
- M2: shuts by itself with no power, no stored charge and no compressed air.
- M3: turning force at the seat at least 1.5 times what the seal, bearing and air ask, at worst.
- M4: can be opened again from the panel and by hand.
- Among those that pass: least mass. If none passes, say so. The damper beside each valve needs M1 and M4 only, and should be of another kind than the valve.

**Part 3, wiring.** W0 as drawn: every order goes through SIS-01. W1: the duct detector's own contact also cuts the valve's magnet, without SIS-01. W2: W1 and two room detectors wired the same way.
- N1: smoke in a room plus any one broken part: at least one device shuts in every duct, with nobody helping.
- N2: chance that nothing shuts, at worst figures with common failures: at most 0.01 (D-610, level 2).
- N3: no single wrong signal shuts more than one room or one piece of the corridor.
  The shared return duct has one detector that shuts all four rooms (SF-25). S1 keeps it; S2 puts two there: one alone warns and shuts the way to the habitat, both shut the rooms.
- Fewest added parts wins. Decoy: both relays fed by the same contact must fail N1. Smoke is taken to reach the duct detector, because without flow in that duct little smoke leaves the room.

**Part 4, false alarms.** Trip logic: F0 any one detector shuts everything and turns the room off (as drawn for the duct detector); F1 any one shuts the ducts, two turn the room off; F2 only two shut anything. Opening again: H a person at the hatch; P a person at the panel, step by step, after three signs; A by itself after 30 minutes.
- G1: with any one detector dead, smoke still shuts the ducts, and within the smoke limit of part 1 when all work.
- G2: crops are dark at most 24 h after a false alarm, also in a 14-day stretch with no entry and with no crew at all.
- G3: nothing opens without a person, and one stuck sensor alone cannot make it look safe.
- G4: a shut room stays under its oxygen limit for at least 2 h.
- G5: a smouldering fire is caught again before outside air is let in.
- Among those that pass: least dark time.

**Predictions**
- Q1: the need time is set by smoke, about 5 to 6 s, not by the leak.
- Q2: V1 is too slow, V2 fails M2, V3 fails M2, V4 passes with a spring of 9 to 16 Nm.
- Q3: W0 fails N1 (SIS-01 channel), W1 passes.
- Q4: F0 with H fails G2; F0 or F1 with P passes.

**Reported whichever way it lands. Later changes go in dated amendments.**
