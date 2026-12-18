# E-426 preregistration: UV loop for the thermal-mass water (OI-549, DR-155)

AI safety gate not yet passed; human review required (DR-25). Frozen before the run. Values marked [CL] are Claude's choices.

**Question:** what does each room's slow loop through an ultraviolet unit need: flow, unit, pump, hoses, mass, energy and crew time? And does it still fit E-423's limits?

**Design basis [CL]:**
- Each room's water passes the lamp once a day; 0.5 and 3 days are reported as sensitivities.
- The 143 panels per room are joined in 13 parallel strings of 11.
- Pressure drop 50 kPa, pump efficiency 25%.
- A 5-micron filter ahead of the lamp.

**Rules:**
- **R1 dose:** the chosen unit gives at least 40 mJ/cm2 (NSF/ANSI 55 Class A) at the design flow. Dose is scaled linearly with flow from the datasheet point. A unit with no published dose point is NOT SHOWN.
- **R2 no mercury:** a unit with a mercury lamp fails. A broken lamp in a sealed room is a hazard we don't need [CL].
- **R3 mass:** HDPE panels (2.78 t) plus all loops are no more than 3.17 t per base.
- **R4 energy:** all loops together average no more than 0.1% of the 272.7 kW average base load (273 W) [CL].
- **R5 crew time:** report the hours a week for the monthly sample, the filter change done on the same visit, and lamp swaps, against OI-543.
- **Choice:** the lowest-power unit that passes R1 and R2.
- **Decoy:** the ULR4B rated at 1.7 L/min must fail R1 at the design flow. A low-pressure mercury unit must fail R2.
- **Survival:** the loop is first to shed in battery or survival mode. After any stop longer than 7 days, a composite sample is taken within 7 days of restart [CL].

Every rule result is reported, whichever way it lands.
