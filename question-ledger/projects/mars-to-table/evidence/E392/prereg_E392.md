# E-392 preregistration: rate the Earth twin standby generator (OI-200, HOLD 84)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Decision DR-127 (Christopher, 17:10): "Rate the Earth standby generator (OI-200)".

## What we measure with (fixed before running)
- **Survival loads:** E-389's insulated cases (DR-126), 35.7 to 63.1 kW.
  - The chiller, dry-cooler fans and plant pumps are ac.
  - The rest feeds the 160 V dc essential buses through a rectifier at 95% efficiency [CL].
- **Generator ratings:** in kVA at 0.8 power factor (Kohler, SRC-177).
  - Running load at most 80% of the standby rating [CL].
  - Standard sizes of 60 to 200 kW [CL].
- **Compressor start:**
  - The chiller's 53 kW full-load draw is split over 2 to 4 scroll compressors [CL].
  - Starting kVA is about 6 per hp (NEMA code G, SRC-178).
  - Conservative rule: generator kVA at least the running preload plus the full starting kVA.
  - Practical rule (Kohler, SRC-177): the preload plus half the starting kVA, accepting a 35% voltage dip.
  - Preload is taken at the worst running load [CL].
- **Light load:** a diesel below about 35% load for long periods can wet-stack (SRC-177).
- **Fuel:** an approximate diesel consumption chart (SRC-179), interpolated by load.

## Decision rules
- **R1:** the rating is the smallest standard size meeting both the running rule and the practical start rule. The size under the conservative start rule is also reported.
- **R2:** PASS if the lowest survival load is at least 35% of the rating; otherwise flag wet-stacking.
- **R3:** report fuel per hour at the worst and lowest loads, and the tank volume for 24, 48 and 72 h at the worst load.
- **Not decided here:** fuel type and run time are Christopher's choices.

## Controls
- **C1:** E-389's insulated extremes (63.1 and 35.7 kW) are read back exactly.
- **C2:** the fuel interpolation returns the chart's own points.
- **C3:** with no motor start, the running rule alone picks the size.

The outcome is reported whichever way it lands.

## Amendment 1 (after the first run crashed)
The frozen fuel table lacked the chart row for 175 kW, the size R1 picked, so the fuel step crashed. The 175 kW row from the same chart (SRC-179) was added; nothing else changed. The crash revealed the picked size before this amendment.
