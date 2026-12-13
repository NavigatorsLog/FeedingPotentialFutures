# E-400 preregistration: tray root-zone specification (OI-529)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-13. Decision DR-133: Christopher's reply "write the tray root-zone specification next" (06:34). TP-29 amendment 1 (A4) cannot start the lettuce shakedown until the tray build is fixed, and OI-529 records that no root-zone specification exists.

## Question
For each of the eight P10 crops, what root zone goes in the 0.55 × 0.60 m tray (channel layout, depth, media, plants per tray, flow, slope)? Does each one fit the tray, stay inside the 20 kg loaded limit, and rest on a source that grew that crop to harvest that way? And does the specified tray hold the 50 L of water per lit m2 that the freeze-hold and warm-hold models assume (C-268)?

## What we measure with (fixed before running)
- **Crop areas and cycles:** E-287 P10 (params_p10.json). **Fresh yields:** E-132 FRESH.
- **Tray:** 0.55 × 0.60 m (E-132), loaded limit 20 kg (D-415, OI-335), hatch 0.56 m (E-139).
- **Root-zone methods and plant spacing:** primary sources SRC-181 to SRC-189, one per crop (inputs_E400.json lists them).
- **Flow and slope:** 1 L/min per channel (band 0.5 to 2), slope 2% (also reported at 1%), from SRC-190.
- **Film depth:** laminar falling film (Nusselt, SRC-192) at Earth, Mars and Moon gravity.
- **Media:** arcillite 0.64 to 0.68 kg/L, water held 39 to 65% by volume (SRC-191).
- **Choices by Claude [CL]:** tray body 2.0 kg (band 1 to 3, no source, opens a hold); wall allowance 0.01 m; plants per tray and channel counts as listed; pump head 30 to 100 kPa (mid 50) and efficiency 0.5.
- **Freeze model:** E-376's current copy of e068_freeze.py, run in a sandbox with only the tray water value changed.
- **Files:** inputs_E400.json and run_E400.py, hashed in FROZEN_E400.txt with this file.

## Decision rules
- **R1 (fit):** PASS if every crop's channels plus walls fit 0.55 m and the tray passes the 0.56 m hatch. Depths are reported; the fit to the tier height is checked only if a tier clearance is on record.
- **R2 (mass):** PASS if every crop's loaded-tray lower bound (tray body, wet media, film water at the worst gravity, flow and slope, edible fresh mass at harvest) is at or under 20 kg. Flag any crop over 16 kg (80%), because stems, leaves, roots and root-mat water are not in the lower bound.
- **R3 (backing):** PASS only if every crop's method is graded direct (a primary source grew that crop to harvest that way) and its planting density sits inside the source band (2% rounding allowed). Partial grades are listed and an open item is raised.
- **R4 (area):** PASS if each crop's trays cover its P10 area and the total excess is under one tray per crop.
- **R5 (flow):** PASS if the circulation at 1 L/min per channel needs no more pump power than the smaller E-386 duty (2.14 kW) at the 50 kPa mid head, in every room. Report whether the 100 kPa end crosses it.
- **R6 (water):** PASS if the best case (most film water, media water at 65%, plus the full tank) reaches 50 L per lit m2 in every room. If not, every result that uses 50 L/m2 is overstated.
- **R7 (rerun):** rerun the current freeze model with the best-case and low-case water. Report the Mars hold with 50 mm aerogel, the Moon holds and whether each site stays achievable; scale E-064's tray water bridge by the same ratio. If a site that passed now fails, the drawings that carry it are redone (DR-116).
- **R8 (gravity):** report film depth at each gravity, flat trays and channels, at 2% and 1%.

## Controls and decoy
- **C1:** plants per tray equal density × tray area (arithmetic identity).
- **C2:** film mass balance: mean speed × depth × width equals the flow, in every case.
- **C3:** every film is laminar (film Reynolds number under 1,000) at the high flow and low slope.
- **C4:** the sandbox freeze model at 50 L/m2 reproduces E-376 exactly (Mars hold 6.74 h; Moon 105.2 h at 3× MLI).
- **Decoy:** white potato in deep water culture (5 cm standing solution). It must be rejected by R3 (SRC-182 found tubers severely inhibited in solution culture), even though its standing water would help R6.

If a control fails, the results are reported but not used. The outcome is reported whichever way it lands.
