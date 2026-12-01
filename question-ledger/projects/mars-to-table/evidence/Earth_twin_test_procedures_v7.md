---
title: "Earth-twin test procedures v7: TP-20 and TP-21 pass marks reset for crop baseline P10 (DR-87, OI-262); otherwise as v6"
date: 2026-11-29
author: Christopher Blake Head, Navigator's Log R&D (drafted by Claude [CL]; programme order decided by Christopher, DR-83)
status: AI safety gate not passed; human review required (DR-25). Paper procedures; no spending; to be reviewed by the lab or engineer who runs each test.
---

# Earth-twin test procedures v7 (v6 with the TP-20 and TP-21 pass marks reset for P10; 35 written)

## Plain-language summary
- **v7 resets two pass marks for the bigger crop plan P10 (DR-87, DR-88).** TP-20's yield mark falls from 98.6% to **95.0%** of the model, a 5% margin, which is what DR-87 bought. TP-21's oxygen mark falls from 97.45% to **94.65%**, because the worst room loss now needs 9.42 kg/d of the habitat's 10 kg/d supply (E-217). Both are worked out by tp20_p10_numbers.py, which first reproduces E-210's 1,588.3 kcal for P9.
- **v6 adds batch 6 (OI-260, from E-212):** tests for the site's headline claims that had none. TP-20 crop grow-out yield at base pressure, TP-21 crop oxygen output, TP-22 Moon dust lock, TP-23 timed escape walk, TP-24 tasting panel, TP-25 potato toxin and lettuce nitrate lab method, TP-26 Moon low-light crops, TP-27 Earth standby generator, TP-28 Earth chamber outside-pressure proof. **TP-20 found the headline claim's real margin:** to keep Earth food at most half the menu (REQ-003) once EVA days are counted, the crops must reach 98.6% of the model's yield, a margin of about 1.4%, not the 2.5 points DR-06 set against the 3,020 kcal base. Still not written: the human-factors trial named on the Earth page (a study design, not a pass-fail test; OI-260 keeps it open).
- **v5 adds batch 5 and completes the set:** P2 power-free burner at Moon and Mars outside pressure, P3 vessel proof test and relief valves, P4 radiation on the power switches, P5 the Mars radiator cleaning robot in Mars dust, P6 Earth-twin throttling, P7 safety-system proof tests. Three of them (TP-09, P4, and the threat side of P3's relief flow) depend on numbers that desk work must fix first; only the form of their rules is fixed now.
- **v4 adds batch 4:** TP-18 timed cooking of all 36 dishes, TP-19 timed tray carry for the Mars shared cell, P1 spine fan coils at cabin pressure, TP-11 moving-machine plastics near Moon and Mars gravity, TP-09 shell impact. Cooking and carrying are scored against the 7.5 h and 102.4 min allowances, not against my estimates. TP-09 cannot run until the shell is chosen (HOLD 60) and its design threat is fixed by desk work.
- **v3 adds batch 3:** crew-health and room tests. TP-16 condensate recovery, TP-17 smoke detection at cabin pressure, TP-05 escape mask offgassing, TP-07 produce microbiology on recycled water, TP-10 harvest motors run to fault. TP-16's pass mark is the 97.1% the 7-day water reserve needs, not the 98% plan value.
- **v2 adds batch 2:** the tests behind the crew occupancy holds. TP-02 water mist, TP-03 flour dust, TP-04 battery cells, TP-06 methane, TP-08 dc arcs and aluminium joints. It also corrects the index: v1 missed six test holds.
- **What this is.** Christopher chose Earth-first (DR-83): before more desk work on the Moon and Mars, turn the design's untested claims into written tests that a lab or partner could run. Nothing here has been run, and nothing here costs money.
- **Batch 1 covers the five tests that block the most:**
  - TP-12 nutrient recovery (HOLD 146);
  - TP-13 coolant drain-down (HOLD 147);
  - TP-14 burning raw residue (HOLD 149);
  - TP-15 the silver and iodine cartridge (HOLD 150);
  - TP-01 materials at 34 to 37% oxygen (occupancy hold OH-01).
- **Every test has the same parts:**
  - what is measured, and with what;
  - a pass rule tied to the design value it closes;
  - a fair comparison or a decoy that must fail;
  - how many repeats;
  - safety;
  - what the design does on a pass and on a fail.
- **The pass rules are fixed now** and hashed, so a result cannot move them later. Values marked [CL] are my planning choices; the lab may tighten them before testing, never after.
- **The index at the end** lists every test the design needs: ~~26 in all. 5 are written here and 15 are still to write~~ 32 entries (corrected in v2): 26 procedures, ~~10 written and 16 still to write~~ ~~15 written and 11 still to write (v3)~~ ~~20 written and 6 still to write (v4)~~ all 26 written (v5); the six Earth-twin failure tests T1 to T6 already have pass marks from E-199. Two of those needed correcting: T3 still described the storage that DR-81 replaced, and T6's pass mark was a prediction rather than the requirement (now merged into TP-13).

## Common rules for every test
1. **Freeze first.** The procedure, the instrument settings and the pass rule are signed and hashed before the first sample.
2. **Report either way.** Every run is reported, including failed and aborted runs and their reasons.
3. **Control or decoy.** Each test includes a case that must come out a known way. If it does not, the test is invalid and is not scored.
4. **Independent units.** Each repeat is a fresh specimen, batch or start, not a re-read of the same one.
5. **Blind where judgement enters.** Plant scoring and visual inspection are done by a person who does not know which group is which.
6. **Human review.** A qualified person reviews each result before a hold is closed (DR-25).

## TP-12 Recovered nutrient quality (closes HOLD 146, OI-99)
- **Claim tested.** The residue loop's return liquor (digest, press, nitrify, polish, dissolve ash, filter) can go back to the crops (E-194, D-501).
- **Article.** A bench loop at about one twentieth scale: a 20 L digester under a CO2 blanket, fed with a dried, chopped residue mix in the P9 crop proportions at the design loading (2.25 g of volatile solids per litre per day, E-193). Then a screw press, a moving-bed nitrifier, ash dissolution and a 5 um filter, as on D-501.
- **Measured.** Weekly composite of the filtered return:
  - total organic carbon, by combustion analyzer (Standard Methods 5310B);
  - ammonium and nitrate nitrogen, by ion chromatography;
  - potassium, pH and EC.
- **Start-up.** 60 days before scoring [CL] (about three residence times); scored over the next 10 weeks.
- **Pass rule.** All four must hold:
  1. In at least 9 of the 10 weekly samples, organic carbon is at most 100 mg/L (E-194 K66) **and** ammonium nitrogen is at most 10% of the nitrogen in the dose.
  2. Lettuce bioassay: 6 trays on recovered-nutrient solution against 6 trays on fresh salts, matched for EC and nitrogen, for 28 days. Mean fresh yield on recovered nutrient is at least 90% of the control [CL].
  3. No toxicity symptom more often than in the control, scored blind.
  4. The decoy fails.
- **Decoy.** Unpolished press liquor (E-194 option N1), diluted to the same nitrogen, must fail rule 1. If it passes, the analyzer or the dilution is wrong and the test is invalid.
- **Safety.** Hydrogen sulfide and methane from the digester: run in a fume hood with an H2S monitor.
- **Pass:** HOLD 146 closes. The return is credited, which lowers IR-14 nutrient cargo by about the returned nitrogen (about 19% of crop need) and potassium (about 146 g/d).
- **Fail:** the return stays off. Liquor goes to the thermal step (N3, nitrogen lost) or to habitat wastewater, decided then. IR-14 stays at the no-return figure.

## TP-13 Coolant drain-down completeness (closes HOLD 147, OI-138)
- **Claim tested.** With no power, each half loop drains through FPV-CW-Gn with a 50 kPa nitrogen push within 24.8 minutes, and leaves too little water to burst anything when it freezes (E-196, D-321 Detail A).
- **Article.** One full-scale half loop for the largest room (G4): HX-Gn coil, HX-CW-Gn plate exchanger, pump P-CW-Gn, check valve and piping, laid out at the drawn elevations. Runs that would fall on Mars are laid flat, so Earth gravity gives no help the Mars layout would lack [CL]. Includes the 2.6 L bottle at 10 MPa and the drain tank.
- **Measured.**
  - Drain time, by a load cell under the drain tank.
  - Residual water, by weighing each component dry, then after each drain.
  - After cold soak, a pressure-hold test at 1.5 times design pressure.
- **Procedure.**
  - Fill at 8 °C, run 30 minutes, cut power.
  - Let FPV-CW-Gn open on its own.
  - Repeat 5 drains.
  - Then 3 cycles: fill, drain, cold soak at -40 °C for 12 hours in an environmental chamber, thaw, pressure test.
  - -40 °C is the practical chamber limit [CL]; the Mars sink is colder, but a drained loop's risk is the residual water, and that is what this measures.
- **Pass rule.**
  1. Every drain finishes within 24.8 minutes (the E-196 R2 limit for Mars).
  2. The residual water in each component is at most 2% of its internal volume [CL].
  3. After 3 freeze cycles there is no leak and no permanent deformation at 1.5 times design pressure.
  4. The decoy fails.
- **Model check (reported, not pass or fail).** Measured drain time against E-196's prediction of 12.2 minutes. This replaces E-199 T6's "12 min" pass mark, which mixed up the prediction with the requirement.
- **Decoy.** A sacrificial copper tube of the loop's bore, filled with water and capped, cold-soaked alongside, must split. If it does not, the soak was not severe enough and the cycle does not count.
- **Safety.** 10 MPa bottle: certified cylinder, guard cage, relief below loop design (G210).
- **Pass:** HOLD 147 closes.
- **Fail:** the warm-keeping and glycol options of E-195 and E-196 are reopened.

## TP-14 Burning dried raw residue with no biogas (closes HOLD 149, OI-99)
- **Claim tested.** During a digester outage, TOX-C1 dries the day's fresh residue and burns it alone at 850 °C for 2 s, through CAT-C1 and the sorbent (E-203, DR-81).
- **Article.** The maker's dryer and combustor, or a lab burner sized to the same duty: 6.88 kg/d dry, about 0.29 kg/h. Includes a catalyst and NOx/SO2 sorbent of the drawn type.
- **Fuel.** Residue in the P9 mix, dried to 10% moisture. No biogas or support fuel after the ignition sequence.
- **Measured.**
  - Ignition success over 10 cold starts.
  - Furnace temperature, logged every second.
  - Exhaust after the catalyst and sorbent: carbon monoxide, nitric oxide, sulfur dioxide and hydrocarbons, by FTIR.
  - Carbon monoxide before and after the catalyst.
  - Ash loss on ignition.
  - Electric top-up power to the dryer, by power meter.
- **Procedure.** Three 72-hour runs [CL] in raw-residue mode, then one 72-hour run in normal mode (digested cake plus a biogas simulant) as the comparison.
- **Pass rule.** All must hold:
  1. 10 of 10 starts light without biogas.
  2. At least 850 °C for at least 95% of each run [CL].
  3. Ash loss on ignition at most 5% [CL].
  4. Catalyst removes at least 99% of carbon monoxide (E-194 basis).
  5. Nitric oxide after the sorbent at most 5.5 g/d at design feed: the raw residue's nitrogen (about 103 g/d) at E-194's 25% conversion and 90% sorbent removal [CL].
  6. The comparison run reproduces E-194: nitric oxide after the sorbent within a factor of 2 of 2.2 g/d.
- **Reported, not pass or fail:** top-up power. It closes the PNL-C1 load check, between 0.45 and 1.73 kW.
- **Safety.** Hot surfaces and flue gas; run outdoors or in an extracted bay with CO alarms.
- **Pass:** HOLD 149 closes, and the measured top-up power goes on D-200 against PNL-C1.
- **Fail:** the DR-81 fallback is the other passing E-203 option: dry and bale (S5b), about 0.6 m3 for 30 days. That returns to Christopher.

## TP-15 Silver and iodine removal cartridge (closes HOLD 150, OI-99)
- **Claim tested.** F-W-Gn removes habitat drinking-water biocide to about 1 ug/L, so root-zone silver stays under 10 ug/L (E-206, D-300).
- **Article.** Candidate cartridges from at least two makers' media (ion exchange or chelating resin), sized for one room.
- **Challenge water.** Deionized water with ionic silver at 500 ug/L (above the 400 ug/L baseline) and iodine at 4 mg/L [CL], at twice the G4 bound make-up rate (about 7.6 L/h).
- **Measured.** Effluent silver and iodine every 24 hours, by ICP-MS (detection at most 0.1 ug/L). Also effluent organic carbon and pH, to catch media leaching.
- **Run length.** Until 25 g of silver is loaded: 1.5 times the 17 g per crew rotation at the bound. It is accelerated with a 5 mg/L challenge after the first 7 days; the acceleration is disclosed, and the first 7 days at 500 ug/L are scored on their own.
- **Pass rule.** All must hold:
  1. Effluent silver at most 1 ug/L in every sample, to 25 g loaded.
  2. Iodine at most 0.1 mg/L [CL].
  3. Lettuce bioassay: 6 trays on cartridge effluent from the 400 ug/L challenge against 6 trays on deionized water, 28 days. Yield at least 90% of control.
  4. The decoy fails.
- **Decoy.** Lettuce on untreated challenge water must show reduced growth, reproducing the NASA finding at 31 ug/L and above. If it does not, the assay is not sensitive enough.
- **Pass:** HOLD 150 closes with the media volume and change interval.
- **Fail:** IR-13 changes to require biocide-free water on W-SP-01 (option Q1 of E-206), and goes to Christopher.

## TP-01 Materials flammability at 56.5 kPa and 37% oxygen (part of OH-01; D-611)
- **Claim tested.** Materials inside the growth rooms, the commons and the Lookout do not carry a flame upward in the cabin atmosphere. 37% is used so NASA's elevated-oxygen data can be reused (D-611).
- **Method.** NASA-STD-6001B Test 1, upward flame propagation, at 56.5 kPa and 37% O2. A material passes a run if its burn length is under 15.2 cm and no burning debris ignites the paper below.
- **Materials (first list).**
  - Dry ripe wheat and straw; dried crop biomass; root-zone binder.
  - LED lenses; wiring and ETFE cable insulation.
  - Seals and hatch gaskets.
  - Lookout bench cushions, fabric and curtains (G208).
  - Harvest-cell nonmetals (TP-10, TP-11 follow).
- **Repeats.** At least 5 samples per material, each a fresh cut. NASA's maximum oxygen concentration is defined by at least five samples all passing, and burn length varies widely run to run.
- **Pass rule.** A material passes only if all 5 samples pass. One failure fails the material at this atmosphere.
- **Control.** One reference material with published Test 1 results either side of 37% O2: one known to pass and one known to fail. Both must behave as published, or the run day is void.
- **Safety.** Done only by a qualified oxygen-flammability test facility.
- **Pass:** the material is allowed at case A.
- **Fail:** the material is barred, or replaced, or enclosed. NASA's own approach when not every material passes adds design mitigations: heat-sink layups, controlled spacing, barriers. A design change follows by preregistered desk experiment.
- **Wheat and straw (OH-02).** Their result sets the harvest and storage rule. A fail means dry straw is stored only in closed, oxygen-reduced bins.

## Batch 2 (added 2026-11-29): occupancy-hold tests
The pass rules below were fixed before any test, and are hashed with v2. Batch 1 above is unchanged; its v1 hash still checks.

## TP-03 Flour dust explosibility and limiting oxygen (closes OH-05; D-611)
- **Claim tested.** The mill ML-C1, inerted with CO2 to at most 9% O2, cannot carry a dust explosion. That 9% assumed wheat flour's limiting oxygen concentration is about 11%, less a 2-point margin (D-611).
- **Method.**
  - Limiting oxygen concentration: ASTM E2931, in a 20 L or larger near-spherical vessel, using the cabin gas diluted with CO2 as the inert gas.
  - Explosion pressure and rate of rise: ASTM E1226.
  - Minimum ignition energy: ASTM E2019.
  - Flour from the drawn mill at the drawn extraction (75%), from the crop it will grind.
- **Ignition.** The strong pyrotechnic igniter E2931 recommends. A weak igniter overstates the limiting oxygen concentration, which is the unsafe direction.
- **Pressure.** At 1 bar, the standard condition. A second series at 0.56 bar initial pressure if the lab can run it; the lower of the two values governs.
- **Pass rule.**
  1. The measured limiting oxygen concentration with CO2 as the inert gas is at least 11.0%, so the 9% set point keeps its 2-point margin.
  2. The mill casing and its window ratings are at least the measured maximum explosion pressure, scaled to the 0.56 bar initial pressure, times 1.5 [CL].
- **If rule 1 fails:** the mill set point becomes the measured value less 2 points, by desk experiment. That is not a fail of the design, only of the number. If the new set point is below what the CO2 supply can hold, it goes to Christopher.
- **Control.** A reference dust with a published E2931 result is run on the same day and must reproduce within the method's stated repeatability, or the day is void.
- **Safety.** Accredited dust-explosion laboratory only.

## TP-04 Battery cell thermal runaway, no propagation (part of OH-01; SF-41)
- **Claim tested.** One cell going into thermal runaway in the ride-through packs RT-ESB-01 and RT-ESB-02 does not spread to its neighbours or out of the vented enclosure, in the cabin atmosphere.
- **Why this rule.** NASA's crewed battery safety requirement (JSC 20793) asks designers to assume thermal runaway will eventually happen, to make a single-cell event non-catastrophic, and to design so cell-to-cell propagation will not occur. NASA test work found lithium iron phosphate modules of one make did not propagate. That is encouraging, but it is not our pack.
- **Article.** A full module of the chosen cells, in the drawn enclosure EN-RT, at 100% charge.
- **Atmosphere.** 56.5 kPa and 36% O2, the upper end of the cabin case.
- **Trigger.** A film heater on one cell, at three positions in turn: end, centre, and next to the bus bar. Fresh module for each.
- **Measured.** Every cell's temperature; enclosure pressure; vent-line gas temperature; whether there is flame outside the enclosure (video).
- **Pass rule.** In all three triggers:
  1. No other cell goes into thermal runaway (each neighbour stays below its own runaway onset temperature, from the maker's or calorimeter data).
  2. No flame or burning ejecta leaves the enclosure other than through the vent line outside.
  3. SF-41 trips on cell temperature before the trigger cell vents.
- **Decoy.** A module with its inter-cell barriers removed must propagate under the same trigger. If it does not, the trigger is too weak.
- **Pass:** this part of OH-01 is met for batteries.
- **Fail:** cell spacing, barriers or the cell choice change by desk experiment, then retest.

## TP-06 Methane flammable limits at 34% O2 and 56.5 kPa (part of OH-01; SF-43)
- **Claim tested.** The commons methane alarm and trip, at 10% and 20% of the lower flammable limit, sit safely below a flammable mixture in this atmosphere.
- **Method.** Closed-vessel flammability limits in a 20 L or larger vessel with a pressure-rise criterion (7% [CL], as NIOSH used for methane), at 56.5 kPa initial pressure, in 34% and 37% O2. ASTM E681 is not used: it says no oxidant stronger than air should be used. This needs a specialist laboratory.
- **Measured.** Lower and upper flammable limits of methane and of the digester biogas (methane, CO2 and hydrogen sulfide in E-193 proportions).
- **Pass rule.**
  1. The measured lower flammable limit is at least 4.0% methane, so the drawn alarm and trip, set as fractions of the air value, are not too late. If it is lower, the trip is re-set as 20% of the measured value, by desk experiment.
  2. The upper flammable limit is reported, because it sets the purge and blanket rule for BR-C1.
- **Control.** Methane in air at 1 bar must reproduce the published lower limit within 0.3 points, or the series is void.
- **Safety.** Specialist gas-explosion laboratory only.

## TP-08 dc arc detection and aluminium joints in cabin air (closes HOLDs 126 and 134; part of OH-01)
- **Claim tested.** The arc-fault detectors AFD-Gn and the insulation monitors catch series and parallel arcs at 160 V dc before they can light anything, in 34 to 37% O2 at 56.5 kPa. The aluminium terminations do not arc as they creep.
- **Reference rule.** The photovoltaic dc arc standard UL 1699B requires a detector to trip in under 2 seconds, or within 750 J divided by the arc power, whichever is shorter.
- **Method.**
  - The UL 1699B arc generator (a steel-wool start between copper electrodes) and an aluminium-lug joint deliberately loosened.
  - At 160 V dc and the drawn branch currents.
  - At 56.5 kPa in 34% and 37% O2.
  - A strip of each nearby insulation that passed TP-01 sits 10 mm from the arc as an ignition indicator.
- **Repeats.** 10 series arcs and 10 parallel arcs per condition; each a fresh electrode or joint.
- **Pass rule.**
  1. Every arc is cleared within the UL 1699B time.
  2. No indicator ignites.
  3. Unwanted trips: none in 100 hours with the real loads switching (LED drivers, motor drives, heater stages).
  4. Aluminium lugs: after 500 thermal cycles [CL] at the drawn current, joint resistance rises at most 20% [CL], and no arc is detected.
- **Control.** A detector disabled on purpose must let the indicator ignite under the same arc. If it does not, the arc is too weak to prove anything.
- **Pass:** HOLDs 126 and 134 close with the tested settings.
- **Fail:** the settings, connectors or termination type change, then retest.

## TP-02 Water mist and smoke eater above 34% O2 (part of OH-01)
- **Claim tested.** The fixed mist WM-Gn, WM-SP and WM-C1, with the smoke eaters, put out the design fires in the cabin atmosphere and leave air the crew can breathe through filtering respirators.
- **Why there is no off-the-shelf rule.** NASA notes that extinguisher performance at reduced pressure and elevated oxygen needs more research, because the atmosphere changes both the flame and the mist. NASA's portable mist extinguisher was qualified against stored-energy fires, including sealed-chamber tests at elevated oxygen. So these pass marks are mine [CL] and are for the lab to tighten before testing.
- **Article.** A full-height slice of one growth room, with the drawn nozzles, water supply and smoke eater.
- **Atmosphere.** 56.5 kPa, 37% O2.
- **Fires (each 3 times, fresh fuel).**
  - A dry wheat and straw bundle (OH-02).
  - A wiring bundle with a sustained arc ignition (TP-08 arc).
  - A lithium cell in thermal runaway next to a rack (TP-04 trigger, no enclosure).
- **Measured.** Time to knock-down and to extinguishment; water used; re-ignition; O2, CO2, CO, hydrogen cyanide, hydrogen chloride and particulates over 60 minutes.
- **Pass rule [CL].**
  1. Each fire is out within 60 s of mist release, with no re-ignition for 10 minutes.
  2. Water used is within the drawn supply.
  3. CO is below 1,200 ppm at 5 minutes and below 50 ppm at 60 minutes with the smoke eater on. (These levels need a toxicologist's check against the filtering-respirator limits.)
  4. O2 stays at least 17% equivalent sea-level partial pressure at head height.
- **Control.** Each fire run once with no mist must keep burning for at least 120 s, proving the fire was real.
- **Pass:** this part of OH-01 is met for fire suppression.
- **Fail:** the nozzle layout, water quantity or detection time change, then retest.

## Batch 3 (added 2026-11-29): crew-health and room tests
The pass rules below were fixed before any test, and are hashed with v3. Batches 1 and 2 above are unchanged.

## TP-16 Condensate recovery fraction, measured (closes HOLD 36, OI-84)
- **Claim tested.** Each growth room's coil recovers enough of the water its crops transpire for the shared reserve to cover a lost habitat water supply for 7 days (E-185, E-187, D-300, D-301).
- **The pass mark is the requirement, not the plan value.** The plan assumes 98% (C-253). The 7-day reserve rule (E-187 K5, E-201 W1) needs at least **97.1%**: the 558.9 kg usable reserve over 7 days allows 79.8 kg/d of make-up; about 13.0 kg/d leaves in harvested food whatever the coils do; so the coils may lose at most 66.8 kg/d of the 2,337 kg/d transpired. Worked out from the frozen E-201 inputs by tp16_numbers.py, hashed with this document. 98% is reported against as a prediction, as TP-13 does for drain time.
- **Article.** The four Earth-twin growth rooms in normal running, with crops at mixed ages as planted, local condensate loops as drawn (DR-71).
- **Measured, two independent ways.**
  - Condensate returned: a Coriolis meter on each P-CD-Gn discharge.
  - Water taken up by the crops: tank balance, from load cells under each nutrient tank, the make-up meter and the dose records; less the water in harvested and standing biomass (harvests weighed, standing crop sampled weekly).
  - Recovery for a room-week is condensate returned divided by water transpired.
  - Cross-check: the water vapour leaving in exchange air (flow times the humidity difference, logged each minute). It must account for the measured loss within 25% [CL], or that week's result is flagged and explained before it counts.
- **Independent unit.** One room-week. Days within a week are not independent.
- **Run.** 8 weeks in each of the four rooms (32 room-weeks) after 4 weeks of settling [CL].
- **Pass rule.**
  1. The whole-system recovery (transpiration-weighted over all room-weeks) has a 95% lower confidence bound of at least 97.1%. The interval comes from resampling room-weeks.
  2. Each room's own estimate is reported. A room below 97.1% is a finding even if the system passes.
  3. The control and the decoy behave as below.
- **One extension, fixed now.** If the point estimate is at least 97.1% but the lower bound is not, the run continues 8 more weeks once. Both looks then use a 97.5% interval [CL], so looking twice does not loosen the test.
- **Control (calibration).** One room emptied of crops. A humidifier fed from the room tank evaporates a metered 300 kg/d [CL] for 7 days. The tank-balance method must match the directly metered recovery within 0.3 points, or the instrument is not fit and nothing is scored.
- **Decoy (sensitivity).** In that set-up, a metered 1.0% of the condensate goes to a weighed drum for 3 days. The method must show a fall of 1.0 ± 0.3 points. If it cannot see 1 point, it cannot tell 98% from 97.1%.
- **Pass:** HOLD 36 closes with the measured value. D-300 replaces the C-253 planning value.
- **Fail (lower bound under 97.1%):** the reserve falls short of 7 days. A larger reserve tank, or less exchange-air loss, by preregistered desk experiment, back to Christopher. Below 90% also breaks the habitat water interface bound (IR-13 and E-206 use 356 kg/d).

## TP-17 Smoke detection at cabin pressure (closes the detector part of HOLD 145, OI-103)
- **Claim tested.** The smoke detectors in each growth room (AT-Gn-361 to -363) and the commons (AT-C1-415 to -417) reach two-of-three alarm (SF-36) on the fires that matter, at 56.5 kPa, without false alarms in normal running (D-612, D-620).
- **Detector type.** D-620 draws area detectors that work with fans stopped, without naming a type. D-405 calls for aspirating detection, so detection does not rely on smoke rising at Moon and Mars gravity. This test is written for the aspirating type. If a point type is chosen, the same fires and pass rules apply with EN 54-7 in place of EN 54-20, and rule 1 drops.
- **What Earth cannot show.** Earth gravity helps smoke rise to the holes; the Moon's does not as much (D-405). The test gives no credit for that, and does not claim Moon or Mars performance.
- **Why a test.** NASA's smoke experiment on the space station found the station's detector failed to alarm for Kapton smoke in half of tests and Teflon smoke in two-thirds. Those are wire insulations, where a fire is likely to start. Reduced pressure also changes the aspirating fan's flow and the transport time.
- **Reference rules.**
  - Aspirating detector sensitivity classes and test fires: EN 54-20 (Class A, B, C; fires TF2 to TF5).
  - Maximum transport time from the farthest hole: 60 s for Class A, 90 s for Class B, 120 s for Class C (ISO 7240-20 as adopted in Australia). The space station detector alarms at 1% obscuration per foot.
- **Article.** The drawn detectors and the full pipe network of one growth room, in the TP-02 room slice.
- **Atmosphere.** 56.5 kPa at 34% and 37% O2; the same runs at 101 kPa in air as the comparison.
- **Measured.** Response threshold with a reference aerosol (mineral oil or dioctyl sebacate, the transfer standards NASA used); transport time by a puff at the farthest hole; time to each alarm level; obscuration at the detector by a reference meter.
- **Fires (each 3 times, fresh fuel).**
  - EN 54-20 TF2 (smouldering wood), TF3 (glowing cotton), TF4 (flaming polyurethane), TF5 (heptane), scaled to the chamber.
  - Overheated ETFE and Kapton wire on a heated rod, held below flaming.
  - Smouldering dry straw (OH-02).
- **Pass rule.**
  1. Transport time at 56.5 kPa at most 90 s from the farthest hole [CL: Class B].
  2. SF-36 alarms in every run before the EN 54-20 end-of-test condition, and for the wire runs before the wire flames.
  3. The response threshold at 56.5 kPa is reported against 101 kPa. If it differs by more than a factor of 2, the alarm level is re-set to keep the sea-level sensitivity, and the fires are rerun.
  4. False alarms: no SF-36 alarm in 30 days in a working room, including harvest, drum tumbling, mist release, high humidity and the mushroom room's spores. Single-detector pre-alarms are counted and reported.
- **Control.** A maker's test aerosol at 101 kPa must alarm within 25% of the detector's certificate value, or the day is void.
- **Decoy.** A bare hot plate run through the same heating, with no fuel, must not alarm. If it does, the detector is seeing heat or air movement, not smoke.
- **Pass:** the detector part of HOLD 145 closes. The case B (66.2 kPa, 28.5% O2) set points remain desk work, done from these results by preregistered experiment.
- **Fail:** detector type, pipe layout, hole spacing or alarm levels change, then retest.

## TP-05 Escape mask offgassing (sets how many masks each volume can hold; D-611)
- **Claim tested.** The masks stored at each module exit (15 filtering escape respirators FER-Gn and 15 EAN36 60 min sets PBA-Gn, D-610 and D-700) and the spare cylinders CYL-SP in each spine segment do not, by their own offgassing, load the air they sit in toward a toxic level. This matters most when crew shelter in a closed module (refuge, E-061).
- **Method.** NASA-STD-6001B Test 7, Determination of Offgassed Products, on each mask type as an assembled article, including its bag or case. Conditioning 72 hours at 50 °C (120 °F), the conditions in NASA's own Test 7 reports. Test atmosphere 37% O2, the upper end of the cabin case [CL].
- **Measured.** Mass of each offgassed compound per article, by the Test 7 analysis.
- **Toxic hazard index.** For each volume, T is the sum over compounds of (mass offgassed by all stored articles, divided by the volume) divided by that compound's limit. All the mass is assumed to stay in the air (no scrubbing), which is conservative. Limits: NASA's long-duration (180-day or longer) spacecraft maximum allowable concentrations [CL], because the mission is 500 days.
- **Pass rule.** In every volume that holds them (each growth module, the commons C1, each spine segment), T for the whole stored cache is at most 0.5. That follows space station practice: the acceptable cabin T is 1, and no one article may account for more than half of it. The test result gives the largest number of each mask the smallest home volume can hold; it must be at least the drawn count.
- **Control.** A chamber blank run the same way, which must come out with T below 0.01 [CL]; and a certified gas standard recovered within 20% [CL]. Either failing voids the run.
- **Pass:** the drawn mask counts stand.
- **Fail:** masks move to a larger volume or a sealed cabinet, a lower-offgassing product is chosen, or the counts change, then retest. The rule that every crew member has a mask at every exit does not change.

## TP-07 Produce microbiology on recycled water (D-611)
- **Claim tested.** Crops eaten raw, grown on the recycled-condensate nutrient loops (DR-71, UV on the return) in the cabin atmosphere, meet NASA's food limits after the C1 sanitizing step.
- **Why a test.** There are no NASA standards for fresh produce grown in space. The nearest are the limits for non-thermostabilized food, and Veggie lettuce on the space station has exceeded the yeast and mold limit before cleaning. So the space station judges each crop case by case, on ground data.
- **Limits used (NASA non-thermostabilized food).**
  - Aerobic plate count: at most 20,000 per gram in any one sample, and no two samples of a lot over 10,000.
  - Enterobacteriaceae: at most 100 per gram in any one sample, and no two samples over 10.
  - Salmonella: none.
  - Yeast and mold: at most 1,000 per gram in any one sample, and no two samples over 100; no two samples with Aspergillus flavus over 10.
  - 5 samples per lot.
- **Article.** Every crop eaten raw in the recipe book (E-148), grown in a hypobaric plant chamber at 56.5 kPa and 34% O2, on a nutrient loop fed by its own coil condensate through the drawn UV unit.
- **Comparison.** The same crops in the same chamber on nutrient made with fresh deionized water.
- **Run.** 20 lots per crop [CL] across first harvests and cut-and-come-again regrowth, the harvest style D-611 limits.
- **Measured.** The four counts above, before and after sanitizing, by the standard plating methods; the nutrient solution's counts weekly.
- **Pass rule.**
  1. After sanitizing, all 20 lots of each crop meet every limit. Zero failures in 20 lots puts the lot failure rate below 14% at 95% confidence (exact binomial). That supports "met in testing", not "safe"; mission sampling continues as D-611 requires.
  2. Recycled-water lots are not worse than the fresh-water comparison: median aerobic count within 0.5 log [CL].
  3. Counts before sanitizing are reported for every lot, pass or fail.
- **Controls.** For each plating batch: a leaf sample spiked with a known count of a non-pathogenic lab strain must recover at least 50% [CL]; a sterile blank must grow nothing. Either failing voids the batch.
- **Safety.** No pathogen is added. Plating is done by a food-microbiology laboratory.
- **Pass:** the crop may be eaten raw after sanitizing.
- **Fail:** that crop is served cooked only, or the sanitizing step, the UV dose or the regrowth limit changes, then retest.

## TP-10 Harvest motors, drives and cables run to fault at 37% O2 (closes HOLD 99, OI-237; feeds HOLD 98)
- **Claim tested.** The harvest cell's motors and drives (D-411, D-412) are brushless and sealed, their drives are boxed, and their cables are ETFE in steel carriers. So a stall, an overload or a short inside one cannot light anything outside it, in the cabin atmosphere.
- **Method.** NASA-STD-6001B Test 9, Electrical Overload for Sealed Containers, for each sealed motor and drive box; NASA-STD-6001B Test 18, Arc Tracking, for the ETFE cables. Both at 56.5 kPa and 37% O2.
- **Articles.** One of each drawn motor and drive: the gantry (1.5 kW peak), the tray elevator (0.15 kW), the drum (0.2 to 0.4 kW), the pumps (0.1 kW) and the turntable (0.05 kW), with their drawn cables and PFPE grease.
- **Faults (each article, fresh article for each).**
  - Locked rotor until the protection trips; then again with the protection defeated, for 1 hour or until the temperature is steady.
  - Overload at 150% of rated current [CL].
  - A phase-to-phase short at the drive output.
  - A cable short inside the carrier (Test 18).
- **Measured.** Housing surface temperatures; pressure inside the housing; flame or ejecta outside it (video); an indicator strip of each nearby material that passed TP-01, 10 mm from the housing; CO at the housing.
- **Pass rule.**
  1. No flame or burning particle leaves any housing or cable carrier.
  2. No indicator strip ignites.
  3. The housing surface stays at least 50 K [CL] below the lowest autoignition temperature, at 37% O2, of anything it touches.
  4. In the protected runs, the drive protection or K-STO-HV-Gn trips before rule 3's limit is reached.
- **Decoy.** A brushed, unsealed motor of the gantry's size, locked the same way, must spark visibly or ignite its indicator. If it does not, the fault is too mild to prove anything. Brush arcing is why NASA moved tools to brushless motors.
- **Reported, not pass or fail:** hours run and faults seen, for the reliability part of HOLD 98. Real masses and powers stay maker data.
- **Pass:** HOLD 99 closes, and the motor part of OI-237. Exposed nonmetals near Moon gravity stay with TP-11.
- **Fail:** the part is enclosed, purged or replaced, then retest.

## Batch 4 (added 2026-11-29): galley, carrying, cooling and impact tests
The pass rules below were fixed before any test, and are hashed with v4. Batches 1 to 3 above are unchanged.

## TP-18 Timed cooking trial, all dishes (closes HOLD 123, OI-249)
- **Claim tested.** The 36 dishes of the recipe book (E-144, E-148) can be cooked on the drawn galley (D-510) within the crew time and power the design allows, safely, at cabin pressure.
- **The pass mark is the requirement, not the estimate.** E-144 estimates about 4.05 h of crew time per sol (5.1 h on the busiest day). The design allows 7.5 h, NASA's planning figure (E-015). The estimate is reported against; 7.5 h is the pass mark.
- **Split by what pressure changes.**
  - Crew minutes (cutting, mixing, shaping, serving, washing) do not depend on pressure. They are timed at sea level in a full-size mock-up of the galley with the drawn machines.
  - Cooking steps do depend on it: water boils at 84.5 °C at 56.5 kPa. Every heat step (pressure cookers at 170 kPa absolute, oven, griddle, dishwasher) is timed in a hypobaric chamber at 56.5 kPa with the real appliances.
- **Independent unit.** One cook making one dish for 15. At least 3 cooks [CL], each dish made twice by different cooks.
- **Measured.** Crew minutes per dish (video, timed from the recipe step list); heat-step times; the galley's electric power, logged each second; core temperatures; bean lectin activity (haemagglutination units); a blind taste panel.
- **Pass rule.**
  1. Crew time: for the busiest menu day, the upper 90% bound of the day's total crew time is at most 7.5 h.
  2. Power: with the galley power manager running, the galley never draws more than its 13.5 kW cap (E-144), and no dish misses its meal because of the cap.
  3. Beans: pressure-cooked beans at most 400 haemagglutinating units per gram, the level of fully cooked beans in FDA data.
  4. Taste: each dish scores more than 6.0 on the 9-point liking scale with a panel of at least 15 [CL]. NASA puts only foods rated above 6.0 into the space food system.
- **Decoy.** The same beans simmered for the recipe time in an open pot at 56.5 kPa (84.5 °C, no pressure cooker) must show lectin activity above 400 units per gram. Heating to about 80 °C is known to raise the lectin reading about fivefold, so undercooked beans can be worse than raw. If the decoy reads clean, the assay cannot see the hazard D-510's pressure cookers exist for.
- **Control.** A dish with a published cooking time, cooked at sea level on the same appliance, must match within 15% [CL], or that appliance's timings are void.
- **Reported, not pass or fail:** each dish's minutes against E-144's estimate.
- **Pass:** HOLD 123 closes with the measured minutes and times.
- **Fail:** dishes are simplified, swapped or batch-cooked, or galley equipment changes, by desk experiment; a dish under 6.0 is reworked or dropped.

## TP-19 Timed tray carry and hatch trial, Mars shared cell (closes HOLD 125, OI-251)
- **Claim tested.** Crew can carry trays from G2, G3 and G4 to the shared harvest cell in G1 within the crew-time allowance, and still escape in time if an alarm sounds mid-carry (E-149, D-415).
- **The pass marks are the requirements.**
  - Carrying: at most 102.4 min per sol in all (E-132 allowance). E-149 estimates 30.6.
  - Escape with a tray dropped: within REQ-026, at most 16 min nominal and 30 min conservative.
  - E-149's planning values (0.5 m/s loaded, 1.0 m/s empty, 20 s per hatch, 10 s to set a tray down) are reported against, not used as pass marks.
- **Article.** A full-size mock-up of the Mars carry routes: G2, G3 and G4 to G1 through the spine, with self-closing hatches of the drawn type and opening force, at the drawn hatch counts (3, 3 and 4 one way).
- **Load.** A lidded tote weighted to 9.5 kg, so it weighs on Earth what a loaded 25 kg tray weighs on Mars. Its inertia is that of 9.5 kg, not 25 kg; that is disclosed, and the trial does not claim to show Mars handling.
- **Subjects.** At least 8 people [CL] across the crew height range. Each does each route 3 times loaded and 3 times empty.
- **Independent unit.** One person. Repeats within a person are averaged.
- **Measured.** Route times by timing gates; time per hatch; time to set the tray down clear of the hatch swing on an alarm and reach the module exit.
- **Pass rule.**
  1. Using the slowest subject's mean times, carrying per sol is at most 102.4 min.
  2. The slowest subject's escape with a tray dropped, from the worst point on each route, is within REQ-026 at the drawn route lengths.
  3. No subject sets a tray down in the spine or a hatch swing, or holds a hatch with a loaded hand (observed on video).
- **Control.** The timing gates read a calibrated 10 m walk within 0.2 s, or the session is void.
- **Decoy.** The same routes carrying two trays, both hands full. Hatch time must come out measurably longer, or the trial cannot see the effect the one-tray rule is there to prevent.
- **Pass:** HOLD 125 closes with the measured speeds and hatch times.
- **Fail:** routes, hatch hardware or the carrying share change by desk experiment, or Mars returns to one cell per room (DR-53 reopened).

## P1 Spine fan-coil duty at cabin pressure (maker test; closes HOLD 137, OI-100)
- **Claim tested.** The spine fan coils chosen in E-168 (5, 3 and 3 on the habitat loop, one spare each) keep each spine segment cool with one unit failed, in 56.5 kPa air and with the habitat's real coolant temperature (D-206).
- **Why.** E-167 cut each unit's catalog output to 28.2% for thin air (about 56% of sea-level density) and 17 °C water. That factor is a calculation, not a measurement.
- **Method.** The maker's rating test in a psychrometric chamber that can run at 56.5 kPa, on production units. Water at 10, 14 and 17 °C [CL]; air at the spine design temperature; fan at top speed.
- **Measured.** Sensible and latent capacity (air flow and enthalpy, water flow and temperature rise, which must agree within 5% [CL]); fan power.
- **Pass rule.**
  1. At the coolant supply temperature the habitat declares, each segment's units with one unit off deliver at least the D-206 segment rating (about 2.1, 0.7 and 0.5 kW).
  2. The measured derating factor is reported against E-167's 0.282.
- **Control.** The same unit at sea level must reproduce its catalog rating within 10%, or the rig is the problem, not the unit.
- **Pass:** HOLD 137 closes. The habitat's coolant temperature becomes a stated interface value.
- **Fail:** units are added within the half-segment-length limit (E-168), or a colder coolant supply is asked of the habitat as an interface requirement, by desk experiment.

## TP-11 Moving-machine nonmetals near Moon and Mars gravity (closes the nonmetal part of OI-237)
- **Claim tested.** The exposed nonmetals of the harvest cell's moving parts (silicone gripper pads, ETFE cables, shaft seals, PFPE grease; D-411) do not carry a flame at 37% O2 and 56.5 kPa in Moon or Mars gravity.
- **Why Earth is not enough.** Theory and experiments show some materials that do not burn at Earth gravity will burn in partial gravity. Flame spread may peak near lunar gravity, and the oxygen needed to burn may be lowest there. NASA's first long-duration Moon fire experiment, FM2, is planned on a lunar lander mission.
- **Method, in order of preference.**
  1. Published partial-gravity data for the same material in this atmosphere (FM2 or later flight data) at no more than 37% O2.
  2. Otherwise, a partial-gravity facility: a drop-tower centrifuge or parabolic flight at 0.16 g and 0.38 g, at 56.5 kPa and 37% O2, upward and downward spread.
- **Repeats.** 5 runs per material, gravity level and direction [CL], each a fresh sample.
- **Pass rule.** In every run, the flame goes out without spreading beyond the ignition zone [CL: 2 cm] within the low-gravity time. The facility's time limit is disclosed, and a short low-gravity time cannot count as a pass by running out.
- **Control.** NASA's SIBAL fabric (a cotton-fiberglass blend), which burns downward in air at simulated lunar gravity, must burn downward in air at 0.16 g in the same facility. If it does not, the facility is not reproducing lunar gravity well enough to score.
- **Pass:** the material is allowed on Moon and Mars moving parts.
- **Fail:** the part is enclosed in metal, or a different material is chosen, then retest. Earth-twin hardware is not affected.

## TP-09 Spine and shell impact (D-611; cannot run until HOLD 60 closes)
- **Claim tested.** The spine and module covers (regolith at least 0.5 m deep, or a Whipple shield) stop the design meteoroid and landing-ejecta particles. The mission's probability of no penetration is at least 0.99 (D-611).
- **What is not decided yet.** The shell material and thickness (HOLD 60), and the design threat itself: particle size, density, speed and angle. The threat must be fixed first by a preregistered desk experiment, from NASA's meteoroid environment model and from landing ejecta with pads at least 1 km away (D-611). Only the form of the rule is fixed here.
- **Method.** Hypervelocity impact tests with a two-stage light-gas gun. NASA White Sands' guns reach over 7.5 km/s. Meteoroids are faster, so the tests calibrate a ballistic limit equation, and the mission probability is computed from it. That is extrapolation and is reported as such.
- **Articles.** A shell coupon at the HOLD 60 thickness, behind (a) 0.5 m of regolith simulant and (b) the drawn Whipple bumper and gap.
- **Shots.** At the design-threat particle across the ballistic (below about 3 km/s) and shatter (3 to 7 km/s) ranges, 3 shots per condition [CL]; ejecta speeds are inside the gun's range and are tested directly.
- **Pass rule.**
  1. No perforation and no detached spall from the inside face of the shell at any design-threat shot.
  2. With the equation fitted to these shots, the computed mission probability of no penetration is at least 0.99.
- **Decoy.** A bare shell coupon must perforate under the same shot, or the threat chosen is too mild to test the cover.
- **Control.** A reference Whipple configuration with a published ballistic limit must reproduce it within 10% of particle diameter [CL], or the gun day is void.
- **Pass:** the cover is accepted for that shell.
- **Fail:** cover depth, bumper or shell change by desk experiment, then retest.

## Batch 5 (added 2026-11-29): qualification and rig procedures
The pass rules below were fixed before any test, and are hashed with v5. Batches 1 to 4 above are unchanged.

## P2 Power-free heater burner qualification (closes HOLD 57, OI-144)
- **Claim tested.** The sealed methane and oxygen burner CMB-Gn lights, holds its flame and heats the module with no electrical power, at Moon and Mars outside pressure, for the 100 h window (DR-18, E-069, D-340).
- **Why a test.** The burner vents to Mars air at about 0.6 kPa, or to lunar vacuum. At such low back-pressure, flame stability and the pilot are unproven (E-080 review). Pure oxygen also burns too hot without the eductor's flue recirculation, whose ratio is not yet set.
- **Article.** One production burner box with eductor, pilot, spark igniter and piezo backup, thermopile millivolt valves, flame arrestors, flue and the HW-Gn glycol heat exchanger; oxygen-service cleaned.
- **Environment.** A vacuum chamber with a CO2 back-fill: 0.6 kPa CO2 (Mars) and below 1 Pa (Moon). Cold soak of the whole box at -60 °C for 24 h before each start series [CL].
- **Measured.** Ignitions; flame presence (independent optical sensor, not the thermopile); burner tile and box wall temperatures; recirculation ratio (flue and fresh gas flows); heat into glycol (glycol flow and temperature rise); gas used, by weighing the supply cylinders; valve closing time.
- **Pass rule.** At each site pressure:
  1. Starts: 20 of 20 cold starts light by spark, and 10 of 10 by the piezo button alone [CL].
  2. Duty: one continuous 100 h run at the design duty (12.4 kW for Mars, 0.8 kW for the Moon) with no flameout.
  3. Efficiency: heat into glycol divided by the methane's lower heating value is at least 0.85, the value E-069's gas mass assumed (itself a [CL] value there).
  4. Temperature: tile and wall stay below the box material's limit with the eductor working; the recirculation ratio that does this is the HOLD 57 value.
  5. Flame failure: with the pilot put out on purpose, both millivolt valves close with no external power within 60 s [CL] (SF-33), and no gas flows again until the manual reset. The thermoelectric flame supervision standard EN 125 is the reference for the device.
  6. No flue gas reaches the glycol side (leak tell-tale and glycol gas analysis).
- **Decoy.** A short run at 25% duty [CL] with the eductor blocked, stopped at the tile limit. The tile must heat measurably faster than with the eductor working. If not, the temperature measurement cannot see what the eductor is for.
- **Safety.** Specialist oxygen and combustion laboratory, remote operation, relief and flame arrestors as drawn.
- **Pass:** HOLD 57 closes with the ratio and the qualified burner.
- **Fail:** a pressurized combustion chamber with an exhaust orifice or back-pressure regulator (the E-080 suggestion), or a different burner, by desk experiment, then retest.

## P3 Vessel proof test and relief (closes HOLD 65, OI-102)
- **Claim tested.** Each module and spine shell carries its proof pressure without damage and leaks before it bursts. The relief valves lift and reseat where D-611 puts them.
- **The values (D-611).** Maximum design pressure 75.0 kPa; proof 1.5 times, 112.5 kPa; ultimate 2.0 times, 150.0 kPa; relief lifts at 73.0 kPa; the SF-40 trip at 70.0 kPa sits below it. Two relief valves per vessel.
- **Two levels.**
  - Qualification: one test article per shell type, taken to ultimate (150.0 kPa) and held, then to burst if the lab can, to find the real margin. It is not used afterwards.
  - Acceptance: every flight and Earth-twin shell is proof tested at 112.5 kPa, as D-611 requires.
- **Method.** Pneumatic for module-size vessels, with acoustic emission monitoring, strain gauges at the hatch frames and penetrations, and an exclusion zone sized for the stored energy [CL]. Hydrostatic for any vessel small enough.
- **Measured.** Strain; acoustic emission; leak rate at 75.0 kPa before and after proof; relief valve lift and reseat pressures and flow.
- **Pass rule.**
  1. Proof: no leak, no permanent deformation beyond the gauge allowance, and acoustic emission below the lab's rejection criteria, which are fixed before the first article.
  2. Leak rate after proof no higher than before, within the measurement error.
  3. Qualification article: no rupture at 150.0 kPa held for 5 minutes [CL].
  4. Relief valves: each lifts at 73.0 ± 1.0 kPa [CL] (it must open after SF-40 at 70.0 kPa and before the 75.0 kPa design pressure), reseats above 70.0 kPa, and flows the worst credible inflow at no more than 75.0 kPa.
- **Control.** All pressure gauges checked against a reference standard on the day; out by more than 0.2 kPa voids the run.
- **Decoy.** One relief valve deliberately set 3 kPa high is put on the bench among the others, unlabelled. The bench test must catch it.
- **Earth-twin note.** If the Earth twin runs its rooms at the 56.5 kPa cabin pressure, its shells carry about 45 kPa of outside pressure, the reverse of the Moon and Mars. That is a buckling case, checked separately (D-611 negative design pressure), and is not part of this test.
- **Pass:** HOLD 65 closes with the tested margin and the relief settings.
- **Fail:** shell thickness, hatch frames or relief settings change, then retest.

## P4 Transformer and rectifier radiation qualification (maker; closes the radiation part of HOLD 109, OI-240)
- **Claim tested.** The 3,000 V transformers and the rectifiers (D-204) keep working through the mission's radiation without a destructive failure.
- **What can fail.** Transformers are mostly copper, iron and insulation, and are robust at surface doses. The risk is in the rectifier and converter switches. Heavy ions can make power transistors burn out in one event. For silicon carbide transistors, NASA work shows that running them at half their rated voltage does not remove that risk.
- **The environment comes first.** The design dose and heavy-ion spectrum at each site, for the 500-day mission with a solar storm, are fixed by a preregistered desk experiment before any test. Only the form of the rule is fixed here.
- **Method.**
  - Single-event burnout and gate rupture: MIL-STD-750 Test Method 1080, heavy ions at the operating voltage and above, on the actual switch part number and lot.
  - Total dose: a cobalt-60 exposure of the control and gate-drive electronics.
- **Pass rule.**
  1. No burnout or gate rupture at the operating voltage plus the design's voltage margin, for ions up to the linear energy transfer the desk environment sets.
  2. After twice the design dose [CL: margin of 2], every part is still within its data-sheet limits.
  3. The predicted rate of destructive events over the mission, from the measured cross-section and the desk spectrum, is reported; the acceptable value is set with the desk experiment.
- **Control.** A reference part with published burnout data, tested on the same beam day, must reproduce it, or the beam day is void.
- **Pass:** the radiation part of HOLD 109 closes. Mass and cooling stay maker data.
- **Fail:** a harder part, lower operating voltage, shielding, or a different converter design, by desk experiment.

## P5 Mars radiator cleaning robot in Mars dust (closes HOLD 143, OI-121)
- **Claim tested.** The robot brush RB-EM-01 keeps the Mars emergency radiator panels clean enough for their heat duty: solar absorptance at most 0.2 after cleaning (D-331, DR-66), cleaning about every 55 sols and after dust events, triggered when AT-EM-516 reads about 15% cover (E-175). It survives stowed between cleanings.
- **Article.** One panel section with its coating, the robot, its track and its stowage cover; the dust monitor.
- **Environment.** A Mars chamber: CO2 at 0.6 to 0.9 kPa [CL], panel temperatures cycled across the drawn range, Mars soil simulant (MGS-1 or equal) deposited to and beyond the trigger cover.
- **Cycles.** 30 deposit-and-clean cycles [CL], about three times the mission's cleanings (500 days, every 55 sols, plus storms).
- **Measured.** Solar absorptance and infrared emittance by portable reflectometers before deposit, after deposit and after cleaning; coating wear by microscopy; robot motor current and stalls; dust inside the stowage cover.
- **Pass rule.**
  1. Absorptance at most 0.20 after every cleaning.
  2. Emittance changes by at most 0.02 [CL] over the 30 cycles; no wear through the coating.
  3. The robot finishes every cycle and returns to stowage with no stall it cannot clear itself.
  4. The dust monitor reaches its trigger before absorptance passes 0.20, in every deposit.
- **Decoy.** A dusted panel left uncleaned must read above 0.20. If not, the dust load is too light to test anything.
- **Control.** The reflectometers read reference coupons within 0.01 at the start and end of each day, or that day's readings are void.
- **Pass:** HOLD 143 closes.
- **Fail:** brush, coating, cleaning interval or stowage change, by desk experiment, then retest. Larger panel area is the fallback (DR-66 sized about 250 m2 at 0.2).

## P6 Earth-twin throttling for gravity-driven tests (rig design; closes HOLD 111, OI-242)
- **Claim tested.** The Earth twin can run its gravity-driven functions (the power-free heater's natural circulation loop and the drains) at Mars and Moon rates, so tests do not flatter the design. On Earth those functions run 1.6 to 2.6 times stronger than on Mars (D-405).
- **Article.** The Earth-twin HW-Gn heater loop and the drains, fitted with a calibrated adjustable restriction (orifice or needle valve) on each.
- **Measured.** Loop flow by a low-pressure-drop flowmeter; drain flow by load cell; heat input; loop temperatures.
- **Procedure.**
  1. Unthrottled, measure flow across the duty range.
  2. Set the restriction from the E-137 scaling (square root of g for turbulent flow; the laminar case as D-405 lists).
  3. Throttled, measure again across the duty range, for the Mars setting and then the Moon setting.
- **Pass rule.**
  1. Unthrottled flow is stronger than the Mars prediction by the factor E-137 predicts, within 20% [CL]. This is the control: if it is not, the scaling model is wrong and nothing is set from it until a desk experiment explains why.
  2. Throttled flow is within 10% [CL] of the Mars (and Moon) prediction across the duty range.
- **What throttling cannot do.** It matches flow rates, not heat transfer inside buoyancy-driven zones. Results from throttled tests are labelled "Mars-rate flow, Earth-gravity heat transfer", and nothing claims more than that.
- **Pass:** HOLD 111 closes. The settings become part of each test that uses the loop or drains (P2 and TP-13).
- **Fail:** a different throttling method, or those tests take a separate correction, by desk experiment.

## P7 SIS-01 proof test procedure and interval (desk first; closes HOLD 22, OI-103)
- **Claim tested.** Each SIS-01 safety function meets its D-610 band with its proof test interval: Catastrophic functions at integrity level 2 equivalent (average failure on demand 0.001 to 0.01, tested every 6 months); Critical functions at level 1 equivalent (0.01 to 0.1, every 12 months); self-acting functions by type test and a 12-month function test.
- **Desk step first (preregistered).**
  - For each function, from sensor to final element, take the makers' dangerous-undetected failure rates.
  - Use the upper confidence bound by the chi-square method, at 70% [CL], as IEC 61508 does for failure rate data.
  - Average failure on demand = proof-tested part (coverage times rate times interval, over 2) + untested part (the rest of the rate times the 500-day mission, over 2). Coverage is first assumed, then replaced by the measured value below.
- **Then the test.** A written proof test for each function, run on the Earth twin: inject the real process condition or a calibrated signal at the sensor, check the logic, and see the final element reach its safe state (valve closed, contactor open, damper shut), timing each step.
- **Measured.** Trip point against D-612; response time from condition to safe state; final element position.
- **Pass rule.**
  1. Every function trips at its D-612 set point within one sensor error, and reaches its safe state within its response time.
  2. With the measured coverage, every function's average failure on demand sits inside its D-610 band at the drawn interval.
  3. The proof test hours fit the maintenance hours, as D-610 assumes.
- **Decoy (coverage).** Seeded faults, unknown to the tester: a sensor stuck at its normal reading, a valve that will not stroke, a relay with welded contacts. The proof test must find each one. The share it finds is the coverage used in rule 2.
- **Control.** The calibrated signal source is checked against a reference before and after each session.
- **Pass:** HOLD 22 closes with the intervals and the written proof tests. Its power-supply part (D-210) stays desk work.
- **Fail:** shorter intervals, redundant sensors or final elements, or better diagnostics, by desk experiment.

## Batch 6 (added 2026-11-29): tests for the headline claims (OI-260, from E-212)

E-212 found that 9 of the site's 20 headline claims had no physical test written. Batch 6 writes one for each gap. The pass marks for TP-20, TP-21 and TP-26 are worked out by `batch6_numbers.py` from frozen inputs only:
- the E-210 bundle;
- E-047, E-193 and E-199;
- load-shed plan v8.

That script is hashed with this document. As a control, it reproduces E-210's 1,588.3 kcal per person per day exactly.

## TP-20 Crop grow-out yield at base pressure (closes the yield basis of PC-16; REQ-003)
- **Claim tested.** At the lit area drawn, the nine crops grow the calories the menu counts as grown:
  - 1,588.3 kcal per person per day for 15 crew, from the BVAD edible productivities (E-046, E-210);
  - mushrooms grown on straw at the menu's 80 g.
- **The pass mark is the requirement, not the model.** REQ-003 allows Earth food to be at most half the menu's calories. The menu supplies 3,134.3 kcal a day once EVA days are averaged in (E-047), so the crops must grow at least 1,567.1.
  - At the model's crop mix, that is at least **98.6% of the model's calorie-weighted yield**.
  - DR-06's 52.5% design share (1,585.5) needs 99.8%.
  - **So the headline claim has a yield margin of about 1.4%.** The 2.5-point margin DR-06 set is measured against the 3,020 kcal base. The EVA days use most of it (E-047 reported 50.6% steady). This is stated here plainly for the first time.
- **Article.**
  - The true-pressure room in VC-E-01 at 56.5 kPa and 34% O2, as drawn, with its six rack rows and the upper tier.
  - One ordinary-air room run in parallel with the same planting and light plan.
- **Measured.**
  - Edible fresh and dry mass at every harvest, by crop. Dry mass by oven drying of a weighed subsample (70 °C to constant mass [CL]).
  - Lit area by crop, measured on the racks.
  - Days from planting to harvest.
  - Photon dose delivered (PPFD logged each minute).
  - Energy per dry gram, from an accredited lab's proximate analysis on one composite per crop per cycle. It is reported against SR28.
- **Independent unit.** One crop cycle in one room, per crop: a planting cohort from seeding to harvest. Trays within a cohort are not independent.
- **Run.** At least 3 full cycles of every crop in each room [CL]. White potato has the longest cycle, at 132 days, so this is about 13 months.
- **Pass rule.**
  1. The yield ratio is the calorie-weighted measured edible productivity divided by the model's. Its 95% lower confidence bound, from resampling cohorts within crops, is at least ~~0.986~~ **0.950** in the true-pressure room (v7: P10, DR-87; at P10's areas the model gives 1,648.4 kcal per person per day).
  2. Each crop's own ratio is reported. A crop below 0.90 is a finding even if the total passes [CL].
  3. The control and the decoy behave as below.
- **Control.** Wheat in the ordinary-air room, grown under BVAD's reference conditions (PPFD, photoperiod and CO2 as the source tables give). It must reach at least 90% of the BVAD wheat rate [CL], or the growing system is not fit and nothing is scored.
- **Decoy.** In one cohort per room, one tray per crop gets 20% less light by a neutral filter, unlabelled to the scorers. The method must show its yield lower, by more than its own run-to-run spread. If it cannot see 20% less light, it cannot see a 1.4% shortfall.
- **Pass:** PC-16 reaches maturity 5 for yield, and HOLD 146's nutrient quality is read from the same harvests (TP-12).
- **Fail (lower bound under ~~0.986~~ 0.950):** Earth food exceeds half the menu. That goes back to Christopher. The choices, in a preregistered desk experiment, are:
  - more lit area (one more rack tier, or a fifth room);
  - fewer Earth-supplied EVA calories;
  - accepting the breach openly against REQ-003.

## TP-21 Crop oxygen output at base pressure (PC-19; IR-10)
- **Claim tested.** The crops make about 14.76 kg of O2 a day (E-193), split across the four rooms by lit area and productivity (E-204).
- **The pass mark is the requirement.** The habitat supply is sized for 10.0 kg/d (DR-78, IR-10). The worst single failure, losing G3, needs 9.74 kg/d (E-199). That room had supplied a net 4.55 kg/d. The three rooms left may therefore make at most 0.26 kg/d less O2 than modelled: at least ~~97.45%~~ of the modelled O2 [CL: shortfall scaled linearly]. **v7 (P10, E-217):** the worst loss is now G4, at 9.42 kg/d, with crop O2 at 15.57 kg/d. The mark becomes at least **94.65%** of the modelled O2.
- **Article.** The true-pressure room in TP-20, closed as a gas-exchange chamber for 48-hour windows: exchange air stopped, CO2 dosed, room leak rate known.
- **Measured.**
  - The O2 rise and CO2 fall in the room air (paramagnetic O2 and NDIR CO2 analysers, both logged each minute).
  - The room's free volume, from a tracer-gas dilution.
  - The leak rate, from pressure decay with the plants in the dark.
  - The net daily O2 made, light minus dark, per m² of lit area per crop stage.
- **Independent unit.** One 48-hour window in a different week of the cycle. At least 12 windows over a potato cycle [CL].
- **Pass rule.** The 95% lower confidence bound of measured O2 over modelled O2 (area-weighted, at the stages present) is at least ~~0.9745~~ 0.9465 (v7). The photosynthetic quotient (O2 made per CO2 taken up) is reported against the 0.727 the model uses (C-162).
- **Control.** The empty room with a metered O2 bleed of 0.20 kg/d for 48 hours. The method must recover it within ±10% [CL].
- **Decoy.** One window is run with the lights 20% dimmed, unlabelled to the analyst. The measured O2 must fall.
- **Fail:** the habitat supply must grow, which goes back to the habitat team through IR-10. Every room-loss case in E-199 is rerun with the measured rate.

## TP-22 Moon dust lock purge and interlock (PC-05; HOLDs 113, 114; G187)
- **Claim tested.** The dust lock DL-M-01 clears to NASA's lunar dust limit of 0.3 mg/m3 in about 5 minutes after a normal entry and about 10 after an upset (E-137 model, D-406). The inner hatch cannot open above the limit.
- **Article.** A full-size dust lock mock-up as drawn on D-406: 6.08 m3, HEPA recirculation, outward flow. Lunar regolith simulant (a certified highland simulant [CL]) is dispersed from a suit-sized dummy brushed down in the lock.
- **Measured.** Respirable dust by two optical counters, each checked against a gravimetric filter; time to 0.3 mg/m3; the interlock's state.
- **Pass rule.**
  1. In every run the inner hatch stays locked while either counter reads at or above 0.3 mg/m3.
  2. The median routine purge is at most 10 minutes, and the median upset purge at most 20 [CL: twice the model, so a crew can plan around it].
  3. The times are reported against E-137's 5 and 10.2 minutes as predictions.
- **Control.** A purge started with no dust injected must open within 30 seconds.
- **Decoy.** One counter is given a hidden +0.2 mg/m3 offset. The interlock logic (two counters, highest wins) must still hold the hatch until the true level is under the limit.
- **Safety.** The simulant is a respirable silica hazard. Operators wear powered respirators, and the test runs in an enclosure with its own HEPA exhaust.
- **Fail:** a larger fan or a smaller lock volume, by desk experiment, then retest.

## TP-23 Timed escape walk from every room (PC-10; D-700; HOLDs 64, 73; G123, G124, G116)
- **Claim tested.** Crew reach the habitat within D-700's limits: 16 minutes nominal and 30 conservative, from every room, including the fire cases with one clear route. The longest is G1 with segment 1 on fire: 121 m, 11.8 and 24.0 minutes.
- **Article.** The Earth twin's spine and rooms at full length, hatches as drawn, lighting cut to the emergency strip. Walkers wear escape sets (FER or PBA, as D-700 puts them at each exit).
- **Measured.** Time from the alarm to the last walker through the habitat hatch, with hatch operations timed separately.
- **Independent unit.** One drill by one group of 4 walkers [CL] who have not done that route before. At least 5 groups per route, drawn from a pool that includes people at the 5th-percentile and 95th-percentile body sizes [CL].
- **Pass rule.**
  1. Every group on every route is within 16 minutes for the nominal routes.
  2. Every group on the single-route fire cases is within 30 minutes.
  3. The slowest group's time is reported against D-700's conservative figures.
- **Control.** One walk of a measured straight 50 m at normal pace. The timing system must agree with a hand stopwatch within 2 seconds.
- **Decoy.** One drill has a hatch deliberately made stiff (opening force raised to the D-700 limit [CL]). The hatch-time record must show it.
- **Earth note.** Walking on Earth is faster than walking in Moon or Mars gravity. The result is a floor, not a flight value; the Moon and Mars factor is a separate desk item.
- **Fail:** the second connector (IR-02) or a refuge credit becomes a firm requirement for that room, back to Christopher.

## TP-24 Tasting and acceptability panel (PC-17, PC-14)
- **Claim tested.** The 14-sol menu's 36 dishes, cooked at 56.5 kPa as the recipe book says (E-144, E-148), are acceptable to eat.
- **The mark.** NASA's Space Food Systems Laboratory scores foods on a 9-point hedonic scale. It uses an overall acceptability above 6.0 as the bar, in its shelf-life work (NTRS 20190025978) [CL: adopted here as the pass mark].
- **Panel.** 30 untrained adult volunteers [CL], screened for allergies to the menu's ingredients (peanut and wheat among them). Each dish is scored for appearance, aroma, flavour, texture and overall.
- **Independent unit.** One panellist's score of one dish at one session. Dishes are served in a balanced, randomised order, three-digit coded, and nobody is told which are "space" recipes.
- **Pass rule.**
  1. Each dish's mean overall score is at least 6.0.
  2. Any dish below 6.0 is reformulated and retested; it is not dropped from the count.
  3. A repeat-exposure arm: 10 panellists eat the full 14-sol rotation twice. The overall score of any dish falling by more than 1.0 point between the rotations is reported as menu fatigue.
- **Control.** A commercial reference food served at every session. Its mean must stay within 0.5 points session to session, or that session is not scored.
- **Decoy.** One dish made deliberately under-salted (half the recipe salt), unlabelled. It must score lower than the true recipe.
- **Safety.** Ethics review as human-subjects research; allergen controls; potato lots must pass TP-25 before serving.

## TP-25 Potato glycoalkaloid and lettuce nitrate lab method (REQ-038, G108)
- **Claim tested.** Every white potato lot is at or below 15 mg/kg total glycoalkaloids as eaten (12 mg/kg if any crewmember is near 55 kg). Every lettuce lot is at or below 2,400 mg/kg nitrate (REQ-038, DR-26).
- **Method.** An accredited lab's validated LC-MS/MS method for α-solanine plus α-chaconine on peeled, cooked tuber, as served. Nitrate by ion chromatography. A rapid on-base method is checked against both [CL].
- **Independent unit.** One harvest lot, sampled across trays.
- **Pass rule (for the method).**
  1. Limit of quantification at most 3 mg/kg glycoalkaloids.
  2. Recovery of 80 to 120% on spiked samples.
  3. The rapid method agrees with the lab within ±20% across at least 20 lots from TP-20, and never reads a lot over the limit as under it.
- **Pass rule (for the crop).** The median peeled potato lot from TP-20 is at or below 15 mg/kg. If not, REQ-038's fallback applies: the E-004 cap is restored and P9 is re-optimized.
- **Control.** Certified reference material run with every batch.
- **Decoy.** A blind lot spiked to 20 mg/kg must fail.

## TP-26 Moon low-light crop survival and yield (PC-02; E-200 plan v8)
- **Claim tested.** The load-shed plan assumes yield falls in proportion to light (E-091 [CL], plan v8), with the crops alive throughout:
  - 91.1% with one reactor out;
  - 53.7% with two out;
  - 16.3% with three out.
- **Article.** Ordinary-air growth benches, each crop at three stages: seedling, mid-cycle and near harvest.
- **Measured.** Edible yield, survival and recovery after full light returns.
- **Treatments.** 100% (control), 91.1%, 53.7% and 16.3% of design PPFD, same photoperiod, each held for 30 days [CL], then returned to 100% to harvest.
- **Independent unit.** One bench of one crop at one stage under one treatment. 3 benches per cell [CL].
- **Pass rule.**
  1. At 91.1% and 53.7%, the yield relative to the control is at least the light fraction, which is what the plan assumes.
  2. At 16.3%, at least 80% of plants survive to harvest [CL].
  3. Any crop that falls below the proportional line is a finding for plan v8's shortfall table.
- **Control.** The 100% benches must reach TP-20's control yield.
- **Decoy.** A bench whose lights are switched on a 4-hour shortened photoperiod, unlabelled. Its yield must fall.
- **Fail:** plan v8's shortfall rows are recomputed with the measured curve. If the 2.0 t reserve then falls short, that goes back to Christopher.

## TP-27 Earth standby generator on the survival loads (PC-13; HOLD 84; G202)
- **Claim tested.** On a utility outage, the standby generator starts and carries the survival loads on the essential buses (32 to 43 kW, D-202; 47.5 kW with the commons, E-091), so no crop or crew safety load is lost.
- **Article.** The installed generator, the transfer switches and ESB-01 and ESB-02, at the Earth twin.
- **Measured.** Time from the utility trip to restored voltage on each essential bus; voltage and frequency dips at each load step; fuel use; run time.
- **Pass rule.**
  1. Voltage is back on both essential buses within 10 seconds [CL: within the ride-through of the battery-backed controllers].
  2. Voltage and frequency stay within the drives' limits during the largest load step.
  3. The generator runs 24 hours at the 47.5 kW survival load [CL] with no trip.
- **Repeats.** 5 cold starts on different days, one of them on a 40 °C day.
- **Control.** A planned transfer with the utility still present must be seamless.
- **Decoy.** One start with the fuel supply valve half closed, unlabelled to the operator. The low-fuel-pressure alarm must trip.
- **Fail:** the generator rating (HOLD 84) is revised.

## TP-28 Earth true-room chamber: outside-pressure proof (PC-11; HOLDs 115, 116; G197)
- **Claim tested.** VC-E-01, 7.64 m inside and 10.3 mm thick and ring-stiffened, carries full vacuum inside with code margin (E-109, E-118). It is the reverse of the flight vessels, which P3 tests.
- **The test the code requires comes first.** The licensed engineer who designs the chamber to the pressure-vessel code (HOLD 115) sets the proof method and pressure. This procedure fixes the measurements, the decoy and the stop rules around whatever the code requires. It does not replace it.
- **Measured.**
  - Shell out-of-roundness before the test (laser scan), a check the code makes for external pressure.
  - Strain at ring frames, openings and saddles.
  - Acoustic emission.
  - Pressure.
  - Leak rate at the working vacuum.
- **Pass rule.**
  1. The code proof passes.
  2. The measured out-of-roundness is within the code tolerance the design assumed.
  3. Strains are within ±15% of the engineer's prediction at each gauge [CL].
  4. The leak rate is low enough that the vacuum pumps hold 56.5 kPa with one pump out (G203).
- **Control.** All gauges zeroed and checked against a reference before the test.
- **Decoy.** A dummy gauge on an unloaded plate must read near zero throughout.
- **Stop rule.** Any acoustic emission burst over the engineer's limit, or strain past 80% of the predicted yield strain, stops the test.
- **Safety.** An exclusion zone sized for the stored energy; no one inside the building during the proof.
- **Fail:** the frames or thickness are revised by the licensed engineer.

## Index additions (batch 6)

| Test | What | Closes | Status |
|---|---|---|---|
| TP-20 | Crop grow-out yield at 56.5 kPa | PC-16 yield basis; REQ-003 | **written (v6)** |
| TP-21 | Crop O2 output at 56.5 kPa | PC-19; IR-10 basis | **written (v6)** |
| TP-22 | Moon dust lock purge and interlock | PC-05; HOLDs 113, 114 | **written (v6)** |
| TP-23 | Timed escape walk, every room | PC-10; D-700 | **written (v6)** |
| TP-24 | Tasting and acceptability panel | PC-17, PC-14 | **written (v6)** |
| TP-25 | Glycoalkaloid and nitrate lab method | REQ-038 | **written (v6)** |
| TP-26 | Moon low-light crop survival and yield | PC-02; plan v8 basis | **written (v6)** |
| TP-27 | Earth standby generator on survival loads | PC-13; HOLD 84 | **written (v6)** |
| TP-28 | Earth chamber outside-pressure proof | PC-11; HOLDs 115, 116 | **written (v6)**; runs after the code design |

Written (v6): 35 procedures (TP-01 to TP-28, P1 to P7), plus the six Earth-twin failure tests T1 to T6. Desk work is still needed before four can run: the TP-09 impact threat, the P4 radiation environment, the P3 worst credible inflow, and the TP-28 code design.

## Index of every test the design needs (32, corrected in v2; 41 with batch 6)
v1 listed 26. Building it from the register's "who can close it" column missed six holds whose text says the item must be tested or qualified. That column's v2 key words had dropped "qualif", a weakness the spot-check already flagged. Rows P2 to P7 are added.

| Test | What | Closes | Status |
|---|---|---|---|
| TP-01 | Materials, 56.5 kPa, 37% O2 | OH-01, OH-02 | written (v1) |
| TP-02 | Water mist and smoke eater above 34% O2 | OH-01 | **written (v2)** |
| TP-03 | Flour dust explosibility and limiting O2 | OH-05 | **written (v2)** |
| TP-04 | Battery cell thermal runaway, no propagation | OH-01 | **written (v2)** |
| TP-05 | Escape mask offgassing | D-611 | **written (v3)** |
| TP-06 | Methane flammable limits at 34% O2 | OH-01 | **written (v2)** |
| TP-07 | Produce microbiology on recycled water | D-611 | **written (v3)** |
| TP-08 | dc arc detection and aluminium joints | OH-01, HOLDs 126, 134 | **written (v2)** |
| TP-09 | Spine cover impact | D-611 | **written (v4)**; runs after HOLD 60 and a desk threat definition |
| TP-10 | Harvest motors run to fault at 37% O2 | ~~HOLDs 98, 99, OI-237~~ HOLD 99, OI-237 (feeds HOLD 98, which stays maker data) | **written (v3)** |
| TP-11 | Moving-machine nonmetals near Moon gravity | OI-237 (nonmetal part) | **written (v4)** |
| TP-12 | Recovered nutrient quality | HOLD 146 | written (v1) |
| TP-13 | Coolant drain-down completeness | HOLD 147 | written (v1) |
| TP-14 | Raw residue burning, no biogas | HOLD 149 | written (v1) |
| TP-15 | Silver and iodine cartridge | HOLD 150 | written (v1) |
| TP-16 | Condensate recovery fraction, measured | HOLD 36 | **written (v3)** |
| TP-17 | Smoke detector sensitivity at cabin pressure | HOLD 145 (detector part; case B set points stay desk work) | **written (v3)** |
| TP-18 | Timed cooking trial, all dishes at 56.5 kPa | HOLD 123 | **written (v4)** |
| TP-19 | Timed tray carry and hatch trial (Mars cell) | HOLD 125 | **written (v4)** |
| T1 | Room loss | E-199 | pass marks set (E-199) |
| T2 | Power unit out | E-199 | pass marks set (E-199) |
| T3 | Digester down | E-199, DR-81 | ~~storage holds 30 d~~ pass marks corrected: residue dried and burned the same day, none held wet more than a day; no flammable gas to the habitat |
| T4 | No CO2 return | E-199 | pass marks set (E-199) |
| T5 | Half loop lost | E-199 | pass marks set (E-199) |
| T6 | Drain-down with no power | E-199, HOLD 147 | ~~drained in at most 12 min~~ merged into TP-13: the pass mark is the 24.8 min requirement; E-196's 12.2 min is a prediction, reported against, not a pass mark |
| P1 | Fan-coil duty at cabin pressure (maker test) | HOLD 137 | **written (v4)** |
| P2 | Power-free heater burner qualification and flue recirculation | HOLD 57 | **written (v5)** |
| P3 | Vessel proof test pressure and relief | HOLD 65 | **written (v5)** |
| P4 | Transformer and rectifier radiation qualification (maker) | HOLD 109 (radiation part) | **written (v5)**; runs after a desk radiation environment |
| P5 | Mars radiator cleaning robot in Mars dust | HOLD 143 | **written (v5)** |
| P6 | Earth-twin throttling for gravity-driven tests (test-rig design) | HOLD 111 | **written (v5)** |
| P7 | SIS-01 proof test interval (sets the test, desk first) | HOLD 22 (power-supply part stays desk) | **written (v5)** |

~~Written: 10 of 26 procedures (TP-01 to TP-04, TP-06, TP-08, TP-12 to TP-15), plus the six T-tests with E-199 pass marks. To write: 16 (TP-05, TP-07, TP-09 to TP-11, TP-16 to TP-19, P1 to P7).~~

~~Written (v3): 15 of 26 procedures (TP-01 to TP-08, TP-10, TP-12 to TP-17), plus the six T-tests with E-199 pass marks. To write: 11 (TP-09, TP-11, TP-18, TP-19, P1 to P7).~~

~~Written (v4): 20 of 26 procedures (TP-01 to TP-19, P1), plus the six T-tests with E-199 pass marks. To write: 6 (P2 to P7).~~

~~Written (v5): all 26 procedures (TP-01 to TP-19, P1 to P7), plus the six T-tests with E-199 pass marks.~~ Written (v6): 35 (TP-01 to TP-28, P1 to P7); see the batch 6 index above. Desk work still needed before three can run: the TP-09 impact threat, the P4 radiation environment, and the P3 worst credible inflow for relief sizing.

Maker selections without a test (HOLDs 124, 127, 129, 130, 135, 140, 141, 46) are product choices, not tests, and are not in this index.

## Sources
- NASA-STD-6001B Test 1 pass criteria (burn length under 15.2 cm, no transfer of burning debris), and the five-sample definition of the maximum oxygen concentration: NASA Glenn and White Sands publications on Test 1; NIST summary.
- NASA Technical Brief 26-03: material control and mitigations when not all materials pass Test 1.
- Silver effect on hydroponic lettuce: Spencer et al. 2024 (NASA KSC).
- ASTM E2931 (limiting oxygen concentration of dust clouds): a 20 L or larger vessel; a weak igniter overstates the value.
- ASTM E681: not for oxidants stronger than air. Closed-vessel limits for methane with a 7% pressure-rise criterion: Zlochower and Green (NIOSH).
- NASA JSC 20793 battery safety requirements, and NASA work on cell-to-cell thermal runaway propagation.
- UL 1699B dc arc-fault trip time: under 2 s, or 750 J divided by the arc power (Sandia and UL papers).
- NASA fine water mist extinguisher development, and the Orion extinguisher tests at elevated oxygen; NASA decadal white paper on extinguisher performance at reduced pressure and elevated oxygen.
- NASA Test 7 T value: space station acceptability T of 1 for cabin monitoring, no one article more than half; conditioning 72 h at 120 °F in NASA Test 7 reports (NASA White Sands, assembled article exemption briefing).
- NASA non-thermostabilized food limits as applied to space-grown crops (NASA KSC crop food safety, 2022); no standards for space-grown produce, case-by-case assessment (Khodadad et al. 2020, Veggie lettuce); Veggie counts above the yeast and mold limit (NASA KSC).
- Space station smoke experiment: detector failed to alarm for Kapton and Teflon smoke in many tests (NASA fire detection white paper); space station detector alarm at 1% obscuration per foot; reference aerosols as transfer standards (Wang et al. 2020).
- EN 54-20 aspirating detector classes and test fires TF2 to TF5; maximum transport times by class (Standards New Zealand interpretation of AS/ISO 7240-20).
- NASA-STD-6001B Test 9 (electrical overload for sealed containers) and Test 18 (arc tracking); brushless motors to remove brush arcing (NASA Marshall power tool study, 1970).
- NASA planning figure of 7.5 h crew time a day for food (E-015, NASA BVAD basis); NASA includes only foods rated above 6.0 on the 9-point liking scale (Douglas et al. 2025).
- Bean lectin: raw beans 20,000 to 70,000 and fully cooked 200 to 400 haemagglutinating units (FDA Bad Bug Book); heating at 80 °C raises lectin about fivefold (Bender and Reaidi, 1982).
- Lunar and Martian gravity flammability: some materials burn in partial gravity that do not at 1 g; flame spread may peak near lunar gravity (Ferkul et al., NASA Glenn, 2026); FM2 Moon experiment and SIBAL fabric (NASA Glenn).
- Hypervelocity impact: NASA White Sands two-stage light-gas guns above 7.5 km/s (fact sheet); ballistic (below about 3 km/s) and shatter (3 to 7 km/s) regimes of Whipple ballistic limit equations (NASA).
- Burner at near-zero back-pressure and the pressurized-chamber suggestion: E-080 hazard review of D-340; heater efficiency 0.85 [CL] in E-069 sources; EN 125 thermoelectric flame supervision devices.
- Shell factors and relief point: D-611 (NASA-STD-5001B, NASA-STD-5019A).
- Single-event burnout test method MIL-STD-750 TM1080; derating SiC MOSFETs by 50% does not remove burnout risk (Austin et al., NASA, 2020); SiC heavy-ion effects (Lauenstein, NASA, 2021).
- IEC 61508 chi-square upper bounds for dangerous-undetected failure rates (typically 70 to 90% confidence); average failure on demand with proof-test coverage (PR electronics and automation.com summaries of IEC 61508-6).

AI safety gate not passed; human review required (DR-25).
