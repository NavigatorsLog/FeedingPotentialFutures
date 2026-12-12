# E-392 report: Earth twin standby generator rating (OI-200, HOLD 84)

AI safety gate not yet passed; human review required (DR-25).

Release: 2026-12-11-RevFF-E-392. Decision behind it: DR-127. Preregistration: prereg_E392.md, frozen with the inputs and script in FROZEN_E392.txt. Amendment 1 followed a crash and is disclosed below.

## Plain-language summary
- **The generator's steady job is modest:** about 38 to 65 kW, which a 100 kW generator covers with room to spare.
- **Starting the chiller is the hard part.** Started the ordinary way, its big compressor motors pull a surge that pushed the size to 175 kW under the rule I fixed in advance.
- **A 175 kW generator would then run at only about a fifth of its rating** on a cool day. Diesels run that lightly for long stretches tend to clog up ("wet-stacking"). So the planned check failed.
- **Two fixes keep it at 100 kW** (exploring after the fact): soft starters on the chiller's compressors, or a chiller with four or more smaller compressors.
- **Fuel at 100 kW:** at worst about 19.5 litres an hour, roughly 470 litres a day.
- **Your choices (OI-526):** how the chiller starts, the fuel, and how long the generator must run without a refill.

I also found that the Earth power sheet never shows the converters between the ac supply and the 160 V dc buses (OI-527).

## What I measured with (fixed before running)
- **Survival loads:** E-389's insulated cases (DR-126).
  - The chiller, dry-cooler fans and plant pumps are ac.
  - The rest goes to the 160 V dc essential buses through a rectifier at 95% efficiency [CL].
- **Ratings:**
  - 0.8 power factor kVA (SRC-177).
  - Running load at most 80% of the standby rating [CL].
  - Standard sizes of 60 to 200 kW [CL].
- **Compressor start:**
  - The chiller's roughly 53 kW full-load draw is split over 2 to 4 compressors [CL].
  - Starting needs about 6 kVA per hp (NEMA code G, SRC-178).
  - Practical rule: preload plus half the starting kVA, accepting a 35% dip, which most contactors tolerate (SRC-177).
  - Conservative rule: preload plus the full starting kVA.
- **Light load:** a diesel running long below about 35% load can wet-stack (SRC-177).
- **Fuel:** generic diesel chart (SRC-179).

## Controls
- C1: E-389's extremes are read back exactly. PASS.
- C2: the fuel interpolation hits the chart points. PASS.
- C3: with no motor start, the running rule alone picks the size. PASS.

## Results as frozen
| Item | Value |
|---|---|
| Running load at the generator | 37.5 to 65.4 kW (running rule alone: 100 kW) |
| Compressor, 2-compressor chiller | 39.6 hp each, 238 kVA to start across the line |
| Compressor, 4-compressor chiller | 19.8 hp each, 119 kVA |
| R1 rating, practical start rule | **175 kW** |
| R1 rating, conservative start rule | over 200 kW (none in the list) |
| R2 lowest load / rating | 21%: **FAIL** (wet-stacking risk) |
| R3 fuel at 175 kW, worst | 5.4 gal/h; tanks 494, 988, 1,481 L for 24, 48, 72 h |

## Post hoc (exploratory, after seeing R1 and R2)
This run leaves out the starting compressor's own share of the preload, where the frozen run kept it in. A soft starter halves the starting kVA, on Kohler's example of 595 to 280 kVA.

| Starting choice | Rating | Lowest load |
|---|---|---|
| 2 compressors, across the line | 150 kW | 25% |
| 2 compressors, soft start | 100 kW | 37.5% |
| 4 compressors, across the line | 100 kW | 37.5% |
| 4 compressors, soft start | 100 kW | 37.5% |

At 100 kW the worst-case fuel is 5.15 gal/h (19.5 L/h). Tanks would be 468, 935 and 1,403 L for 24, 48 and 72 h.

## Run-time background (SRC-180)
- NFPA 110 classes set the minimum run time at rated load without refuelling: 5 min, 15 min, 2 h, 6 h, 48 h or "X" (as required).
- Level 1 applies where failure could cost lives. Level 2 applies where failure is less critical.
- The Earth twin's survival loads protect crops, not people, so no class is forced by that standard [CL]. The run time is a choice.

## What changes
- **OI-526 opened:** a decision for Christopher, with two parts.
  - Starting:
    - (a) 100 kW with soft starters [CL recommended];
    - (b) 175 kW across the line;
    - (c) 100 kW and require a chiller with four or more compressors.
  - Fuel and run time: diesel for 24, 48 [CL recommended] or 72 h, or natural gas.
- **OI-527 opened:** the Earth sheet does not draw the ac-to-dc rectifiers, or how the standby chiller is fed.
- **Sources:** SRC-177 to SRC-180 added. All are secondary: manufacturer white papers, a vendor chart and articles about NFPA 110.
- **Not changed:** no drawing and no answer. HOLD 84 stays until OI-526 is decided.

## Limits
- Not recorded (all [CL] assumptions):
  - the chiller's compressor count and electrical draw;
  - the rectifier efficiency.
- The sizing rules are manufacturer rules of thumb, not a vendor sizing run.
- The fuel chart is generic, not for a chosen engine.
- The 35% limit is for long running. Short monthly exercise runs can use a load bank.
