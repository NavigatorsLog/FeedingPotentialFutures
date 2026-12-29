# m2t_biosim v0.6.6: Mars to Table food system model for BioSim

AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

A Python model of the Mars to Table food system (15 crew, 500-sol stay) built to BioSim (github.com/scottbell/biosim,
commit 9a45d55, with this project's patches; rebuild with `evidence E472/build_biosim.sh`).

**Which crop plan is it?** The one named in the parameter file: `params_p10.json` is the current bigger plan (P10, 355 m2);
`params.json` is the earlier plan (P9, 340 m2). The generated BioSim file carries the plan and version, read from these files.

**Has it been run live?** Yes, many times since E-051 (2026-11-23). E-289 is the current full-stay result, repeated in E-472 on a
rebuilt simulator. An earlier copy of this page said no live run had been made; that was true only on the day it was written.

## Two models, not one

| | BioSim runs (`config.py`, `client.py`, `biosim_runner.py`) | Quick Python model (`surrogate.py`) |
|---|---|---|
| What it is | NASA's life support simulator set up as this base | An hourly model of food, light and water written for this project |
| Used for | Can the crew live; air, water, power and food together | Many what-if cases quickly |
| Not independent of the other | Crop stress rules | It copies BioSim's light and water stress rules |

A result from one is not proof of the other.

## What stands in for something else

| In the model | In the design | Why it matters |
|---|---|---|
| Tomato, lettuce | Pepper, kale | BioSim has neither; 10.3 of 355.3 m2, 1.2% of grown calories |
| Mushrooms only in the quick model | 1.4% of grown calories | BioSim totals leave them out |
| Make-up water from a 10,000,000 L allowance store | Water from the site (IR-09, by others) | The model cannot show that a Mars water plant works |
| CO2 before arrival from an allowance store | Mars air capture (OI-328) | Same |
| Habitat of 1,000 m3 | Somebody else's design | Placeholder; affects how fast air changes |
| A water unit on its own power allowance | Filter and UV lamp in each room (E-187) | BioSim has no filter and lamp unit |
| Death of crops in the dark or dry | Not measured for these crops at this air | BioSim's constants cite no plant data (OI-83) |

## Scenarios (`scenarios.py`)

Lights off, make-up water off, crew size, extra work. **Water:** up to v0.6.5 the water scenario closed the crew's and crops'
taps instead of the supply, so the crew died of thirst beside full tanks and the crops still drew grey water (E-514). From
v0.6.6 the supply stops and everyone keeps asking.

Navigator's Log R&D, Mars to Table.
