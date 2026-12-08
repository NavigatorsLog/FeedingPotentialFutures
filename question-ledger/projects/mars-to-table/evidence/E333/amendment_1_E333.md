# E-333 amendment 1 (before any hold was drawn or reviewed)

Written by Claude [CL] on 2026-12-08 after checking R1's evidence for HOLD 164 and before building Rev EI or staging the blind review. AI safety gate not yet passed; human review required (DR-25).

While checking HOLD 164's evidence, D-409's note was found to take the food-system load (272.7 kW) from D-202, the Earth twin power one-line. D-202 prints 272.7 kW, the chiller load, the 389 kW utility service and the solar sizes, all on the basis before DR-87 (E-213 gives 283.4 kW design load). None of holds 151 to 159 names D-202 (HOLD 151 covers D-100 and D-200; HOLD 155 D-200 and D-205).

Change: HOLD 164's scope widens from Earth cooling alone to "Earth twin loads and cooling re-sized for the bigger crop plan (DR-87)", drawn on both D-202 and D-409. R1's evidence for it now covers both sheets; R5's list of changed sheets adds D-202. Nothing else changes.

Evidence found for R1 (recorded here because it was gathered before this amendment):
- HOLD 162: no Mars module, spine-segment, far-end or crossover hatch size is printed on any Rev EH sheet (search of all 53 sheet records: only the Earth chamber's 1.0 m hatch); no record decides one (catalog and decision search; HOLD 93 and OI-226 hold HT-SP-01 only; E-139 shows an 800 mm IDSS hatch passes trays and crew but not a cart).
- HOLD 163: no record gives the first connector's length (E-332 F2; search of catalog and decisions).
- HOLD 164: D-409's duty 275.5 kW (E-138, from E-094 R2, 2026-11-25) and D-202's 272.7 kW predate DR-87 (2026-12-01); E-213 gives 283.4 kW (+5.8%) and 127.1 kW of light (+7.5%), so the duty is about 286 to 296 kW against the 275.5 kW that two of the three 137.8 kW chillers carry.
- R4 control passed: derive_volume.py on sizing_dr46.json reproduced today's printed block exactly; on sizing_dr88.json it gives 3,903 m3, 52.3 t, 42.0 t added, 35.9%. The same file's volume block also carried the old tier mass (1.329 t; DR-88's tier block gives 1.343 t), now taken from the tier block.
