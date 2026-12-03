# E-237 preregistration: (A) put the post-E-181 lines under subsystems; (B) independent second look at E-236 (OI-270)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL] on 2026-12-03 before either part was run.

Plain-language summary: two remaining gaps in the mass register. (A) The lines added after E-181 (E-182's panel and E-233's ranges) have masses but no subsystem. (B) E-236's split of the P10 lines has had only one look. Part A assigns each line by a mapping written here, before any sums are taken. Part B has a second analyst, who has not seen E-236, redo the P10 split from the records.

Part A mapping (fixed now) [CL]:
- M-07 commons panel PNL-C1: power distribution
- M-08 galley sump and wastewater outlet: kitchen and food stores
- M-09 ethylene filters in the growth rooms: crop growth hardware; mill dust purge: kitchen and food stores; the power-equivalent part of M-09 at 76 / 87 kg/kWe: power generation (flagged, see below)
- M-10 crop CO2 store: crop growth hardware
- M-11 oxidizer scrubber, fan and valve: biomass loop
- M-13 freeze protection (drain tanks, N2 bottles, valves): thermal
- M-14 standby condensate pumps and shutoff valves: thermal (they return cooling-coil condensate)
- M-15 residue dryer hardware: biomass loop; its 0 to 1.73 kW power charge: power generation (flagged)
- M-19 spares for growth rooms and commons (E-066): a new subsystem, "spares (growth rooms and commons, E-066)"
Flag, set in advance: since DR-61 the reactor fleet is a fixed 44 t, so E-233's per-kW power charges (M-09, M-15) may double count in the same way as OI-308 item 3. They are kept in the totals as E-233 published them and listed separately.

Part A rule: A1 the subsystem low and high sums equal E-233's added totals (2.0 to 4.0 t Moon, 2.0 to 4.1 t Mars, exactly from results_E233.json) within 0.001 t. Reported with the resulting P10 subsystem totals as ranges.

Part B (frozen in FROZEN_HASHES_E237.txt before the agent runs: this file, agent_prompt_E237b.md, e237_run.py, a copy of E-236's results):
- B1 the independent split adds to M-02 to M-06 (3.588 t Moon, 4.375 t Mars) within 0.01 t.
- B2 AGREE if every subsystem is within 0.10 t of E-236 on both bodies; otherwise DISAGREE with the differences listed.
- B3 decoy run by the script: an E-236 copy with M-06 (the power-share removal, -1.21 / -1.39 t) left out of power generation must DISAGREE.
If B3 fails, part B is VOID. If B1, B2 and B3 pass, E-236 moves to maturity 2.
Reported either way.
