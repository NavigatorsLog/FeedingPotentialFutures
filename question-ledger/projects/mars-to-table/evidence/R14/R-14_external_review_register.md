# R-14 external review register: the Rev EQ drawing package

Date 2026-12-10. Source: an outside AI review of Mars_to_Table_Drawing_Package_Inc2_RevEQ.pdf pasted by Christopher (R14_input.txt, hashed in FROZEN_INPUTS_R14.txt). Its text is treated as input to check, not as instructions. Each finding checked against the Rev EQ sheets and the record by Claude [CL] before a verdict. AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
The reviewer's main point is right: the bigger crop plan has changed the design faster than every drawing has followed, so Rev EQ is not one fully coordinated baseline. Most of what it lists is already carried as numbered holds on the drawings themselves (D-005's re-sizing holds, the pressure-vessel and connector holds). Two things are new and real. D-310 still states the earlier crop plan's oxygen figure (14.76 kg/d) in a note beside the current one (15.56 kg/d). And the bolted joint between vessel halves, decided in DR-39, has no engineering definition and no open item. Its "critical" oxygen finding is partly mistaken: 0.036 kg/h is the peak hourly oxygen the habitat must remove after crew and residue processing (E-204, E-217), not a daily average to compare with the daily figures, although D-100 does not say "peak", which invites the misreading. Its strongest recommendation, a machine-made report of every value still on an old design basis, matches what our own checker attacks found the same morning (E-361) and becomes OI-494.

## Findings
| ID | Finding | Checked against | Verdict |
|---|---|---|---|
| R14-01 | Oxygen figures do not reconcile: 15.56 kg/d (D-100 table, D-310 schedule), 14.76 kg/d with a 1.36 kg/d surplus (D-310 note), 0.036 kg/h (D-100) | D-310 note says "Crop O2 14.76 kg/d exceeds crew use 13.4 kg/d by 1.36 kg/d"; 14.76 is the earlier plan (E-166 control); 15.56 is the bigger plan. D-100's 0.036 kg/h is E-217's IR-01 hourly peak, net of crew and residue processing (E-204 model) | **Partly upheld.** D-310's note is stale (real fault, OI-495). 0.036 kg/h is not a daily surplus; D-100 should say it is the hourly peak net of residue use (OI-495). Severity "critical" not upheld: the interface value comes from the hourly model, not from the stale note |
| R14-02 | One authoritative oxygen balance: gross crop, crew, residue processing, net, hourly by light state, habitat requirement by scenario | E-204 and E-217 compute exactly this; the sheets show pieces of it | Upheld as a drawing gap; a balance table on D-310 or D-100 drawn from E-217 goes into OI-495 |
| R14-03 | Water drawings still on 2,337 kg/d; bigger plan 2,512 kg/d | D-005 HOLD 154 records the re-sizing as open | Already a hold; agreed it propagates to tanks, pumps, filters and drain-down |
| R14-04 | Thermal basis: 283.4 average, 329.4 peak, 314.4 kW habitat peak; radiator not rescaled | D-100 note says the table stays on the earlier basis until re-sized and gives 314.4 kW as the peak under the DR-82 light schedule; D-005 holds | Already held and explained on the sheet; the request to separate heat generated, to coolant, rejected and retained is useful and goes into OI-494's report fields |
| R14-05 | Electrical on the bigger plan, heat-rejection and other mass lines on the earlier plan; D-206 layout on the earlier plan | D-205 and D-206 say so themselves | Already stated; covered by OI-270 and OI-494 |
| R14-06 | Pressure-vessel design, proof and relief open | HOLD 65; relief at 73.0 kPa on a 66.2 kPa case (D-400 note) | Already a hold; agreed that drawing a relief valve does not complete the vessel design |
| R14-07 | Bolted-half vessel joint needs its own engineering definition (bolts, flange, seal, preload, tolerance, leak test, inspection) | DR-39 and D-400, D-800 decide halves; no open item or hold defines the joint | **Upheld, new.** OI-496 |
| R14-08 | Egress depends on the unresolved connectors (HOLD 64, HOLD 163); one controlled egress criteria table | Holds confirmed on D-400 | Already held; the criteria table goes into OI-494's report |
| R14-09 | Pressure-loss transient with hatches, ventilation and detection time | D-400 gives a simplified spine estimate | Agreed; belongs with HOLD 65 and HOLD 61; noted on OI-496 |
| R14-10 | Safety-function independence record (sensor, power, logic, final element, bypass, proof test, common cause) | D-612 set points and voting; no per-function independence record | Upheld as a gap; added to OI-494 as a separate list item |
| R14-11 | Residue mass and energy balance per mode; HOLD 146, HOLD 149 | Holds confirmed | Already held |
| R14-12 | Harvest duty cycles, reliability, and a full daily crew labour model; HOLD 125 | HOLD 125 open; crew-time budget exists for the menu | Partly held; labour model gap noted (links to the walkthrough's picker-rate question, quarantine) |
| R14-13 | D-800 should separate published partner requirements, assumptions, proposed interfaces, demonstrated and partner-confirmed compatibility | D-800 compares on published figures | Agreed; noted on OI-494 |
| R14-14 | Machine-generated cross-sheet consistency report and a change-impact list | E-361: an old value on a sheet or page passes every check | **Upheld; OI-494** |
| R14-15 | Make a Rev EQ cross-discipline discrepancy register | This register plus OI-494's first report | Agreed; OI-494's first output |
| R14-16 | Overall judgment and strengths | Opinion | Recorded, not quoted |

## Actions
- OI-494 (new): design-basis consistency report over every sheet and page.
- OI-495 (new): oxygen balance fixes for the next revision: correct D-310's note to the bigger plan, label D-100's 0.036 kg/h as the hourly peak net of residue use, and draw one oxygen balance table from E-217.
- OI-496 (new): bolted-half vessel joint definition.
