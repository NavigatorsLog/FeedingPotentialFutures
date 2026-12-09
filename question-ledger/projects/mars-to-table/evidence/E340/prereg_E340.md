# E-340 preregistration: the power chain for the bigger crop plan (HOLD 151 and HOLD 155), and one load roll-up (OI-263)

AI safety gate not yet passed; human review required (DR-25).

Plain-language summary: the room-by-room loads, the light-schedule peak, the feeders, breakers and the main bus are still sized for the old crop plan. This run reruns each script that produced them, unchanged, on the bigger crop plan. Before any new number is used, each script must reproduce its own published result from its original inputs. Then one table puts every reported power total side by side on the same basis (OI-263).

Instrument: the original scripts, byte for byte, run in sandbox copies where only their input files are swapped. Hashes of every script and input file in FROZEN_HASHES_E340.txt.
- S1 room split: E-049 e049_run.py with E-046's P9 fields replaced by E-213 O1's (the plan DR-87 chose).
- S2 room peaks: E-058's rule (every light in a crop's area on at once, BVAD photoperiods), per room from S1.
- S3 allowance split: E-062 e062_calc.py Part A on S1 and S2.
- S4 light-schedule peak: E-205 e205_run.py with S1's per-room areas.
- S5 feeders and main bus: E-150 e150_run.py with the aluminium inputs of sens_al160 (DR-57), on S1 to S3.
- S6 as-drawn layout runs: E-151 e151_run.py (layout C, DR-58) on S5's loads.
- S7 commons feeders: E-177's R2 code on the P10 commons load, if it reads that load.

Controls (each must pass before its P10 output is used): every script, run in its sandbox on its original inputs, reproduces its published output exactly (numbers equal to the precision stored), and S2's rule reproduces peaks_e058.json within 0.01 kW. A decoy: S1 with every crop area doubled must fail E-049's own fit check or double the floor, never pass silently.

Decision rule:
- If every control passes, the P10 outputs replace the old ones on the power-chain sheets: D-310's module table, D-200's load schedule, D-205's feeder and main bus schedule, and the peak and light-schedule figures on D-100 and D-200. HOLD 151 and HOLD 155 are resolved if every value they cover is replaced; any value left on the old basis keeps its hold and is named in the report.
- Thermal, air, water and harvest sheets keep their values under HOLDs 152, 153, 154 and 156, which own those re-sizes; the report lists any power-chain value they print.
- If a feeder fails its sizing rule on the bigger loads, that is reported as a finding and the feeder is held, not resized by hand.
- The roll-up table (OI-263) lists, for P9 and P10, every reported total, its definition, its operating state and what it sizes, computed by the same code.
