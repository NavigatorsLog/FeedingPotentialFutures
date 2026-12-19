# E-433 preregistration: main heat rejection in sunlight (OI-552, DR-160)
AI safety gate not yet passed; human review required (DR-25). Frozen before the run.

**What is checked:** the area of the main radiators, at the current peak of 329.3 kW, sized by the E-174 sunlit method instead of E-057's sunless effective sky. It is run at the main loop's 300 K, for both sites, flat and upright, and clean, dusty and (on Mars) cleaned.

**Reference:** E-057's method at the same load gives a range from the 150 K sky to the 250 K sky.

**Rule (fixed now):**
- **PASS** at a site if the flat dusty sunlit area is no more than the reference upper end.
- **PASS WITH CLEANING** if it passes only with the cleaned absorptance (Mars, as DR-66 already requires for the emergency radiator).
- **FAIL** otherwise.
- Upright panels are reported, not scored, because DR-66 already put radiators flat.

**Control:** the run reproduces E-174's Moon flat clean net flux (360.7 W/m2 at 290 K) within 1%.

**Also bounded:** the sunlit heat gain through the shell blanket, as a share of the peak load.
