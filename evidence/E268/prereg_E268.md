# E-268 preregistration: growth-room condensate on a local loop (DR-71) in BioSim (m2t_biosim v0.5.0)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Basis
- **E-267:** with the dehumidifier at the design 70% RH, crops transpire and 99.7% is recovered. But it all goes to the habitat dirty-water store, the habitat water processor (2,000 W, about 133 L/d in BioSim) falls behind (5,272 L backlog by day 100), and the crew die of thirst on day 100.
- **The design never sends growth-room condensate to the habitat processor.** DR-71 (E-185 option A, chosen by Christopher) keeps it on a local loop in each room, treated by a 5 um filter and UV (E-187). E-185 found the habitat route infeasible (2,290 kg/d load).

## The change (one): v0.5.0 config
- **Condensate tank.** The growth-room dehumidifier fills its own condensate tank, GH_Condensate_Store (2,000 L).
- **Condensate unit [CL].** GH_Condensate_Treatment, a BioSim WaterRS, treats up to 100 L/h into the potable store. The crop shelves draw potable after grey. The 100 L/h rate is the design transpiration 2,337 kg/d (C-253) divided by 24, rounded up.
- **Why a WaterRS stands in for filter and UV.** BioSim's only module that turns dirty water into usable water is WaterRS. Movers cannot change a water type, and dehumidifier outputs are typed (development, dev_log_E268.md).
- **Power allowance [CL].** WaterRS costs 1,540 W per 4.26 L/h, so the unit runs on its own 36,150 W Condensate_Power_Allowance. That is a model artifact, kept off the design generator, and its size is reported.
- **Simplification.** Treated condensate joins the single potable store. The design returns it to the room's nutrient reserve; BioSim has one potable store, and shelves draw grey then potable.
- **Everything else as E-267.** That includes the exp fix, the dehumidifier at 0.03487, the shelf allowance and the counters. Growth-room CO2 is not changed (E-269).

## Pass rule: B0, full 513.75 days (as E-266 and E-267)
- R1: all 15 alive.
- R2: grown food rises, then falls.
- R3': O2 16 to 23 kPa while crew alive.
- R4: potable never zero.
- R5: CO2 at most 1.0 kPa while crew alive.

## Mechanism test T2 (reported separately)
CONFIRMED if both hold:
- Over days 0 to 120, the condensate unit returns at least 95% of the growth-room dehumidifier's output.
- The habitat dirty-water store stays under 500 L on day 100. E-267 had 5,272 L.

## Control
- **C1:** v0.4.0 config (E-267's), same BioSim build. A crew member must die before day 200.
- **No crop-power-off decoy this time.** It failed three times for model reasons (E-265 to E-267: BioSim crops transpire in the dark and the rooms saturate). It is retired until redesigned, which is a limit of this test.

## Reported either way
- First death day and cause.
- Where the water is on the death day, or on day 513.
- Condensate unit energy (the allowance).
- Potato standing water.
- Grown food.
