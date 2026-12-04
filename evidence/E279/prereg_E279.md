# E-279 preregistration: where the arrival water goes, mission days 0 to 60

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Basis
In six effectively equal runs (E-277 WE and E-278):
- drinking water fell from 4,000 to 7,500 L at arrival to almost nothing by about day 70 to 120;
- three crews died of thirst before day 75.

The question is which pathway takes the water.

## Setup
- **Exactly E-278's model and settings:** v0.6.1, Earth food in calorie units, make-up water 59.8 kg/d, P10, 132-day lead, precursor mode, controller v2, all BioSim fixes.
- **Logging window:** the runs log from arrival to mission day 70 and then stop.
- **Hourly logging:**
  - every water flow of the crew, crops, food processor, water processor, O2 maker, both dehumidifiers, condensate treatment and make-up, by store connection;
  - crew counters;
  - shelf counters;
  - stores;
  - room vapour.
- **Runs:** three, two at a time on separate local servers (127.0.0.1, computation only).

## Pathways (water out of potable + grey, net of what the same pathway returns)
- **Crops:** shelf draw (grey + potable gathered) minus condensate-treatment return minus food-processor water.
- **Crew:** potable drunk minus grey and dirty water produced minus habitat-dehumidifier recovery. These return via the water processor.
- **O2 maker:** potable taken in (no water return).
- **Water processor:** in minus out.
- **Dirty-water and condensate store build-up.**

## Decision rule (frozen)
DRAIN FOUND if all of these hold:
- the same pathway is the largest in all three runs;
- in each run it is at least 50% of (fall in potable + grey + make-up added) over mission days 0 to 60.

Otherwise NOT FOUND, with the full table.

## Control check (sanity, reported)
The pathways should sum to the water to explain within 5%. In development they summed to 338 against 338 L.

## Development (dev_log_E279.md)
- 1-day lead, 2 days of logging. Crops 289 L, crew about 1 L, O2 maker 48 L; total to explain 338 L.
- The crew pathway was first written without dirty and recovered-vapour returns (overstating the crew). It was corrected before freezing.
