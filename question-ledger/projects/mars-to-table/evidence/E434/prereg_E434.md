# E-434 preregistration: first scale-down tiers for NASA's near-term Moon Base (OI-553, DR-159, DR-160)
AI safety gate not yet passed; human review required (DR-25). Frozen before the run. [CL] marks Claude's choices.

**Question:** how big a piece of our design fits NASA's published Moon Base power, and what would carrying it through a shadow take if the power depended on sunlight?

**Tiers [CL]:**
- **T0:** a 1 m2 crop research payload, aimed at NASA data gap DN-056 and long pole ULP-9.
- **T1, T2 and T3:** 10%, 25% and 100% of the diet for 4 crew.

**Scaling (crude first pass, stated as such):**
- Lit area per crew and peak kW per lit m2 are taken from the full design (355.3 m2 for 15 crew; 329.3 kW at peak). Lights-off survival kW per lit m2 is taken from E-386 (47.7 kW).

**Rule (fixed now):** each tier gets a power class:
- fits a 3 to 5 kW NASA node if the peak is no more than 5 kW;
- fits NASA's central site if no more than 10 kW;
- fits the 20 kW nuclear class if no more than 20 kW;
- otherwise needs its own power, as our full design does.

**Shadow energy:** if the supply depended on sunlight, the tier carries its lights-off survival load through 120 and 354 h shadows. That energy is reported in kWh.

**Control:** T3 scaled to 15 crew must reproduce the full design's 329.3 kW and 355.3 m2 within 1%.
