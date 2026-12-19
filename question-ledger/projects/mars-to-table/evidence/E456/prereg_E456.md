# E-456 and E-457 preregistration (DR-174)
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before any run.

## E-456: the Mars power requirement for two units out (OI-556)
Instrument: the E-220 food model as in E-453, generalised so each crop's harvest follows its average light over its own growing cycle (a constant light from day 0 gives the E-220 formula exactly). Independent unit: one failure sequence. Budget: 2.0 t (M4), and 2.5 t with the collapse reserve.

- **R1 (repair time):** S-a both units fail on day 0 and both return after R days; S-b one unit is lost for the whole stay from day 0 and a second fails on the worst week and returns after R days. Largest R that keeps reserve use over the stay within budget.
- **R2 (late failures):** two units lost for good on day X: earliest X whose use to departure fits the budget.
- **R3 (mass of each way to cover two out to departure):** O1 spare power chain (cable and chain, fixes chain faults only, R1 applies); O2 a fifth unit; O3 four larger units (each 1.5x rating so two carry what three carry now), exponent 0.6 and linear; O4 extra food (E-453 two out minus 2.0 t).
- **Rule:** recommend the lightest option that covers two out to departure without relying on a repair the reactor maker does not design for (SRC-320, SRC-321); repair is reported as an add-on.
- **Controls:** C1 a constant two-out profile reproduces E-453 (3,510 kg paused, 314 days for 2.0 t); C2 R = 0 needs nothing. **Decoy D1:** a "failure" that leaves light at 100% needs nothing.
- **Predictions:** P1 O4 (extra food) is the lightest; P2 R1 S-a with 2.0 t falls between 250 and 330 days.

## E-457: late or missed Mars flight against the M4 reserve (OI-306)
- **L1:** the crew's departure slips; regular Earth food ends on day 514 (sized exactly [CL]); days the reserve then lasts at each power state, from a full reserve and after a whole stay with one unit out.
- **M1:** the crew misses its return and waits for the next flight, assumed 275 days after the planned departure, or 1,055 days if that flight is also missed [CL]; covered or not at each state and budget; the extra food needed to reach 275 days.
- **Controls:** C3 at full power, days = budget / (15 x 1.8 kg x Earth share) by hand; **decoy D2:** a late flight to an empty base needs no reserve.
- **Prediction P3:** neither budget reaches 275 days at full power.
- Results reported whichever way they land.
