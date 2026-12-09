# E-344 preregistration: the HOLD 155 chain on the bigger crop plan

AI safety gate not yet passed; human review required (DR-25).

Written 2026-12-09 before any script is run on the bigger crop plan's inputs.

## Plain-language summary
HOLD 155 still covers the parts of the power system sized on the earlier crop plan. These are:
- the room equipment loads (E-178);
- the diode ORs and panel converters (E-179, DR-68);
- the G1 and G2 heater feeders (E-180, DR-69);
- the ride-through batteries (E-154, E-161, DR-63);
- the electrical mass roll-up.

The equipment loads grow with lit area and transpiration, and every room grew. So the chain starts at E-178. Each script must first reproduce its own published result, then runs unchanged on the bigger plan's inputs.

## Instrument (fixed now)
The original scripts, byte for byte: E178/e178_run.py, E179/e179_run.py, E180/e180_run.py, E154/e154_run.py, E161/e161_run.py. Only their inputs_frozen.json files are swapped.

Mappings from one study's output to the next study's input, fixed now [CL]:
- **E-178 inputs** (per room):
  - lit_area_m2 and transp_kg_d from E-049 R2;
  - nonlight_design_kW from E-062 Part A (E340/E049_results_P10.json, E340/e062_out_P10.json).
- **E-179:**
  - running_kW = E-178 running_kW;
  - dor_loads_bottom_up_kW = CTL + HTR + HTT + P-CD + P-DOS from E-178 equipment;
  - allowance_kW = E-062 non-lighting design;
  - feeder_kW and panel_converter_kW from E-150 on the bigger plan (E340/results_E150_P10_al.json, E-C1-01 from E-177 as E-342).
- **E-180:**
  - reheat_kW = HTR-Gn;
  - uvc_kW = UVC-Gn;
  - other_running_kW = running minus HTR;
  - section_motors_kW = FN-A + P-NS-A + P-CW-A + CF group;
  - dor_other_kW = CTL + HTT + P-CD + P-DOS;
  - allowance_kW as E-179;
  - section_converter_kW = the E-150 essential feeder load;
  - dor_rating_A_E179 from E-179's result;
  - E178_K3_kW and E178_reheat_total_kW from E-178's result.
- **E-154 and E-161:** P_preshed_kW = each essential bus on the bigger plan (E-151 bus_kW, 156.4).
- **Kept as they are, named in the report:**
  - freeze_hold_kW (E-069 room geometry);
  - survival loads (C-253);
  - the plant one-out capacity and relay limits;
  - cell data and factors.

## Controls and decoy
- **M controls:** each mapping applied to the earlier plan's E-178 output must reproduce the frozen E-179 and E-180 inputs exactly (within 0.01 kW). A mapping that fails is not used, and the report says so.
- **R controls:** each script on its original inputs reproduces its published result exactly (E-178, E-179, E-180, E-154, E-161).
- **Decoy:** a wrong section-motor mapping (all motors in the room instead of one of each pair) must fail its M control.

## Decision rule
- If a script's own checks pass on the bigger plan, its values replace the earlier ones on D-205 and D-210 (diode OR ratings, panel converter table, G1 and G2 heater feeders, ride-through strings and mass).
- A check that fails is held, not fixed by hand.
- HOLD 155 is resolved only if every value it covers is replaced and the mass roll-up is re-totalled. Otherwise it stays open, narrowed to what is left.
- Report whatever comes out.
