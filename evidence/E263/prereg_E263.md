# E-263 preregistration: where does the water go? A water balance of the BioSim model

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any run. Christopher: "Continue". Basis: E-262 (the crew die of thirst around day 56; the post hoc trace showed the loss is not in growth-room humidity).

## Instrument (fixed now)
- **Model:** m2t_biosim v0.3.0, exactly as frozen in E-262 (config.py 4fbfd6fa).
- **The planted leak:** one test module is added only for this experiment, an Injector that moves 10 L/h from Potable_Water_Store to a sealed "Leak_Test_Store".
- **What is logged, hourly, for the first 60 days of case B0:**
  - every module's actual water flow on every water consumer and producer (crew, crops, galley, water processor, oxygen generator, dehumidifiers, the leak);
  - every water store level (potable, grey, dirty, leak);
  - the water vapour in both rooms, converted to litres at 18.015 g per mole.

## The balance
Over the run, the change in all stored water (stores plus vapour) must equal the sum of all logged inflows minus outflows.
- Anything left over (the residual) is water that BioSim moves without reporting it as a flow, for example water inside crew or plant bodies, or in food.
- Each flow term is reported as litres per day.

## Controls
- **K1 (planted leak):** the trace must show the Leak_Test_Store gaining 240 L/day ±5%, and the leak term must appear in the balance at that size.
- **K2 (closure):** stores plus vapour must reconcile with the logged flows within 2% of total throughput, or the residual is reported as the unexplained term.

## Decision rule (what counts as "found")
- **A sink is identified** if one named term, or the residual, accounts for at least 50% of the net potable-and-grey loss over days 0 to 54 (before any death). The next fix then targets that term.
- **If no term reaches 50%,** the top three are reported and no fix is chosen from this run.

Reported either way.
