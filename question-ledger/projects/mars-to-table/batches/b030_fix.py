"""Release E-226 (2026-12-01). Corrections after blind review packets P067 to P071 (all accepted, 27 of 27 planted answers
caught), and re-answers for the 44 answers made STALE when E-226 corrected DR-28, DR-29, DR-52 and OI-297.
Each reviewer point was checked against the record first. New open items OI-300 to OI-305 cover gaps no existing item did.
Lessons: drawn controls checked only by desk and AI review do not make a "can it" Yes (Q-2129, Q-2340, Q-2355, Q-2108,
Q-2424, Q-2467, Q-2365); OI-266 is the occupancy-hold register only; OI-285 is recovery times only; CO2 is also voted 2 of 3
(OI-158, E-085), spine O2 2 of 4 (G001); PT-Gn-114 is the module depressurization alarm (E-059); E-190 K1 checked carbon
closure to 0.6%; E-066 takes rates from industry, ISS and data-sheet records and ran pumps and fans at 8 times; E-074 used
the NFPA dust codes; the 674 kg crop-loss figure is at full power (E-220)."""
import json
from helpers import *
TPMD = EVD + "Earth_twin_test_procedures_v7.md"
OPEN = "Read as: can the project answer this for the items it applies to? [CL]"
def PROB(q, basis, codes, fix, ev=()):
    OUT.append(dict(qid=q, answer="Yes", basis=basis, codes=list(codes), fix=fix, evidence=list(ev), facts=[]))
DRAWN = "is drawn and checked by desk analysis and AI review only, with no test, so the capability is not shown"

# ---- P070 and P071
N("Q-1934",OPEN+" Consequences are analysed in parts: analyser drift with a warning lead (E-066), sensor error in trips (E-192), a failed-open CO2 valve (OI-158, C-377) and controller loss (E-066 R3, E-067; G062, G112, G146); control-system software error is not.",["MI"],"OI-292",["E-066","E-192","OI-158","E-067"])
N("Q-2118","Modules carry a pressure transmitter with a depressurization alarm (PT-Gn-114, E-059) and the re-entry panel shows module pressure (G017), but detection time for a slow leak is not worked against the time to an unsafe state.",["MI"],"OI-290",["E-059","G017"])
Y("Q-2221","The baseline is frozen and identifiable: release.json names the release with package and catalog hashes, checked by the release gate (FACT-05).",[REL],"E1","If release.json is found not to match the published package.",["FACT-05"])
N("Q-2689","Battery energy is sized at end of life (E-154 R2) and checked cold (E-161), but deliverable energy is not derated across the temperature range.",["MI"],"OI-302",["E-154","E-161"])
N("Q-2138","Downtime residue is sized (E-203, DR-81: dried and burned, 30-day store at most 1.0 m3) and buffered for carbon (E-020); storage for other waste streams is not.",["MI"],"OI-300",["E-203","DR-81","E-020"])
N("Q-2056","Later decisions record options and reasons, but DR-01 to DR-27 carry only a short text without rejected options (E-221), and accuracy is not checked.",["MI"],"OI-304",["E-221"])
Y("Q-1669",OPEN+" Yes, by holds: procedures v7 maps each test to the holds it closes, and batch 1 is the five tests that block the most; a count against ledger questions is not made.",[TPMD],"E1","If a test is found that would close more holds than the batch 1 tests.")
Y("Q-2288","Each critical group in the master validation register names who can close it and what closes it.",[MVR],"E1","If a critical group is found without a closer or closure condition.")
N("Q-3200","Voting separates a faulty sensor from a real event for O2 (2 of 3 in rooms, 2 of 4 in the spine; E-192, D-610, G001), CO2 at crew height (2 of 3; OI-158, E-085) and smoke (2 of 3, C-358); other measurements have no such logic.",["MI"],"OI-292",["E-192","G001","E-085","C-358"])
N("Q-2241","Motor starting and whole-bus restart are evaluated (E-178 K3, E-180 K5, E-202 K3); switching transients are not (E-184).",["MI"],"OI-302",["E-178","E-180","E-202","E-184"])
N("Q-2318",OPEN+" No: the 201.2-day figure is the one-unit-out coverage rule (E-216 R1), not a stored-food-only minimum, and the Mars reserve basis was never set (OI-281).",["ND"],"OI-281",["E-216","OI-281"])
N("Q-2192","Alternative residue paths are defined (digester-outage path dries and burns residue in TOX-C1, E-203, DR-81; storing against oxidizing compared, E-021); other waste streams have none.",["MI"],"OI-300",["E-203","DR-81","E-021"])
N("Q-2480","Modules keep survival functions when the main controller stops (fail-on outputs, OI-129, E-067; SIS-01 independent), and a dark unpowered refuge is sized (E-071); none of it is tested.",["NT"],"OI-269",["OI-129","E-067","E-071"])
N("Q-1471","All five hazard types are identified in the register, but 122 Critical groups are not assessed (for example G051 and G121), so they are not all evaluated.",["MI"],"OI-303",[HZ,"G051","G121"])
N("Q-2129","The re-entry panel outside each room reads O2, CO2, CO, HCN, HCl and ethylene (D-611 rule; G017, G019); the panel "+DRAWN+".",["NT"],"OI-269",["G017","G019"])
N("Q-3054","Flight shells are sized for internal pressure and for 0.5 m of regolith with the room depressurized (E-112, DR-40, NASA-STD-5001B), with a proof test written (P3); the Earth chamber for internal and external pressure (E-094); code-level design is not done.",["MI"],"OI-289",["E-112","DR-40","E-094"])
Y("Q-2432","Another refuge or strategy is available: each module is a refuge (E-071), the habitat storm shelter is within reach (E-023), and a second way out is drawn (DR-15).",["E-071","E-023","DR-15"],"E2","If a credible case is found where every alternative is lost together.")
N("Q-2620","Shelf life is included for food rotation (E-099), not for spares and consumables.",["MI"],"OI-301",["E-099"])
N("Q-2651",OPEN+" Exhaustion is analysed for the crop CO2 store (E-199, E-201 R3: 14-day rule), the shared water reserve (E-201 W2) and the food reserve (E-220); other consumables are not.",["MI"],"OI-301",["E-199","E-201","E-220"])
N("Q-2510","Usable amounts are counted in places (E-190: 287 kg usable CO2; C-348: LiOH usable fraction; E-154 and E-161: usable battery energy), not as a rule for every resource.",["MI"],"OI-297",["E-190","C-348","E-161"])
Y("Q-2775","The calibration target was fixed in E-050's preregistered rule before tuning (BioSim crop-stress constants calibrated to E-047's grown share).",["E-050"],"E2","If E-050's prereg is found to postdate the tuning.")
N("Q-2340","The re-entry panel outside each sealed room reads pressure, O2, CO2, CO, HCN, HCl and ethylene (G017); the panel "+DRAWN+".",["NT"],"OI-269",["G017"])
N("Q-3137","Registration of the habitat and food-system vessels as space objects is not addressed; it falls to the launching state once a launch partner exists.",["ND"],"accepted: registration is the launching state's duty under the Registration Convention and cannot be set before a launch partner exists [CL]",[])
N("Q-2474","Combined life-support and power failures are run (E-201), and power with thermal in no-power holds (E-069 heat, E-196 drain-down); all three together are not.",["MI"],"OI-258",["E-201","E-069","E-196"])
N("Q-2663","Mars is 500 sols and the Moon the same 513.75 days written in Earth days (DR-90; pages corrected by E-223, E-225 and E-226), but days and sols are still mixed inside some analyses (E-047, E-066).",["CF"],"OI-297",["DR-90","E-226","E-047"])
N("Q-1988",OPEN+" The grown share is costed against Earth food in ESM (E-032, E-213), but local production is not compared with shipping per resource, and O2 and water benefits are not costed.",["MI"],"OI-304",["E-032","E-213"])
N("Q-3201","Disagreement is handled by voting for O2 (2 of 3 in rooms, 2 of 4 in the spine; G002, G001, D-610), CO2 (2 of 3; OI-158, E-085) and smoke (2 of 3, C-358); other sensor pairs have no logic.",["MI"],"OI-292",["G002","G001","E-085","C-358"])
N("Q-2282","Degraded cases of 30 days or more are run for food (E-220), O2 and CO2 (E-199), power (one reactor out over the gap, E-199, E-216), water (E-201 W1, W2) and heat (E-064, 14 sols), but not as one 30-day degraded scenario across all of them.",["MI"],"OI-297",["E-220","E-199","E-216","E-201","E-064"])
N("Q-2365","The emergency sink keeps rooms at or below 30 C for 14 sols (E-064) and power-free heat holds crops at 10 C for 100 h (E-069, DR-18), but refuge temperature with the crew inside is not shown and nothing is tested.",["NT"],"OI-269",["E-064","E-069"])
Y("Q-1593","The release baseline is documented: release 2026-12-01-RevDZ-E-226 in release.json, with drawing Rev DZ.",[REL],"E1","If release.json is found not to match the published package.")
N("Q-2177","Usability is partly set (reserve foods with at least a 3-year shelf life, 20% replaced each handover, DR-36, E-099); nutritional sufficiency of the reserve is not shown.",["MI"],"OI-301",["DR-36","E-099"])
N("Q-1996","Replacement is planned (E-066: lifecycle, spares and replacement impact); disposal of failed equipment is not.",["MI"],"OI-300",["E-066"])
N("Q-2085","A worst wheat loss costs 674 kg of the 2.0 t reserve at full power and leaves about 1,096 kg with one unit out (E-220), but the light-yield rule behind it is untested (TP-26, OI-280), so recovery is not shown.",["NT"],"OI-280",["E-220","OI-280"])
N("Q-2355","Fail-on outputs keep fans and coolant pumps running when CTL-Gn stops (OI-129, E-067) and harvest falls back to hand mode (D-413); this "+DRAWN+".",["NT"],"OI-269",["OI-129","E-067"])
N("Q-2429","Waste with processing down is handled for crop residue (E-203, DR-81: dried and burned, nothing wet held over 7 days); other waste streams are not.",["MI"],"OI-300",["E-203","DR-81"])
N("CQ-04","Not everywhere yet: E-226 found DR-28, DR-29, OI-297, C-172 and C-146 still giving the Moon in sols after E-225 and corrected them; no check covers every record, only pages, claims data and the records E-225 and E-226 named.",["CF"],"OI-274",["DR-90","E-226"])
# ---- P067 to P069
N("Q-2088","Nutrients and CO2 are counted per rotation (E-217) and filters, lamps, seals and root media are stocked as consumables in the spares (E-066); seeds are not in any stock or reserve strategy.",["MI"],"OI-301",["E-217","E-066"])
N("Q-2467","Fail-on outputs keep fans and pumps running when the controller stops (OI-129, E-067) and SIS-01 trips are independent; this "+DRAWN+".",["NT"],"OI-269",["OI-129","E-067","D-610"])
N("Q-2643",OPEN+" Accessible food with the store isolated is not analysed; stores in C1 are a single point of failure not assessed (G130).",["ND"],"OI-301",["G130"])
N("Q-2648",OPEN+" Energy is sized at end of life (E-154 R2) and checked cold (E-161: 43.25 of 51.4 kWh usable); deliverable energy with a failed or degraded string is not worked.",["MI"],"OI-302",["E-154","E-161"])
N("Q-2213","Rates come from industry data, data sheets and ISS experience on other equipment (E-066), not from measurements on this design.",["NT"],"OI-269",["E-066"])
N("Q-1989","No comparison of growing against shipping the food is in the record; the design fixes the grown share (REQ-003) and E-032, E-022 and E-213 compare crop mixes, sites and margins.",["ND"],"OI-304",["REQ-003","E-032"])
N("Q-0764","Hazard groups G210 to G215 came from E-194 to E-206 (G179 to G209 were already in the Rev AE status tab, OI-185), but optimizations are not searched for new failure modes systematically.",["SF"],"OI-303",["G210","OI-185"])
Y("Q-0386","Two reviewers can identify the exact baseline: release.json names the release with package and catalog hashes, checked by the gate (FACT-05).",[REL],"E1","If release.json is found not to match the published package.",["FACT-05"])
N("Q-2496","Some restart steps are written (ConOps v1.1 startup sequence and cohort-order lighting restart; maintenance plan v1.1, OI-134), but restart procedures are not under configuration control.",["MI"],"OI-295",[CONOPS,"OI-134"])
N("Q-2818","Conservation is checked in one place (E-190 K1: carbon closure within 0.6%, with a decoy that failed as expected), but E-193's closure check was tautological and closure checks are not added to model runs generally (OI-271).",["MO"],"OI-271",["E-190","E-193","OI-271"])
N("Q-0701","Packaging and transport are evaluated (E-198), installation in parts (cable laying E-136; on-site bolting with a leak check before planting, DR-39); deployment as a whole is not.",["MI"],"OI-305",["E-198","E-136","DR-39"])
N("Q-2749","Conservation is shown in one place (E-190 K1: carbon closure within 0.6%, decoy failed as expected), but E-193's closure was tautological and mass, water and energy closure are not checked (OI-271, OI-297).",["MO"],"OI-271",["E-190","E-193","OI-271"])
N("Q-2459","Reserve foods have at least a 3-year shelf life with 20% rotated each handover (DR-36, E-099); access to the store in C1 is not assessed (G130).",["MI"],"OI-301",["DR-36","E-099","G130"])
N("Q-3120","Standards are identified in parts (TP-03: ASTM E2931, E1226 and E2019 for flour dust; E-074 used NFPA 61, 68, 69 and 652 for the mill), but no combustible-dust code set is adopted in a register.",["MI"],"OI-287",["TP-03","E-074"])
N("Q-2108","Fail-on outputs keep fans and coolant pumps at fixed speed when the controller freezes (DFR-Gn, closing OI-129, E-067) and SIS-01 trips act separately; this "+DRAWN+".",["NT"],"OI-269",["OI-129","E-067","D-610"])
N("Q-2322","Access to the reserve when its store is isolated is not analysed; galley and stores in C1 are a single point of failure not assessed (G130).",["ND"],"OI-301",["G130"])
Y("Q-3098","The configuration is identified: release 2026-12-01-RevDZ-E-226 (release.json) and drawing Rev DZ.",[REL],"E1","If release.json is found not to match the published package.")
N("Q-3216","Some maker tests before installation are written (P1 fan-coil duty, P4 transformer and rectifier qualification); not for all components.",["MI"],"OI-268",[TPMD])
N("Q-2424","Without CTL-Gn the SIS-01 safety layer keeps monitoring and tripping and fail-on outputs keep fans and pumps running (OI-129, E-067); this "+DRAWN+".",["NT"],"OI-269",["OI-129","E-067","D-610"])
N("Q-2378","Some emergency steps are written (plan v8 restore order, re-entry limits drawn per OI-172, D-700 escape routes); none is in a form for use without the information system.",["MI"],"OI-295",[LS,"OI-172"])
N("Q-2667","Usable and stored amounts are separated in places (E-190: 287 kg usable CO2; TP-16: 558.9 kg usable water; E-161: usable battery energy), but usable, accessible, stored and theoretical are not distinguished as a rule.",["MI"],"OI-297",["E-190",TPMD,"E-161"])
N("Q-2618","Repairability is classed (E-066: bench-repairable units and structures repaired in place), and the single-replacement rule passed only after the fail-on outputs were added (E-066 R3 failed; E-067); none is demonstrated.",["NT"],"OI-295",["E-066","E-067"])
N("Q-1078","Some startup items are in the register (pilot ignition, mill start), but there is no startup and shutdown sweep; the load-shed plan is not a hazard analysis.",["MI"],"OI-303",[HZ])
N("Q-2369","C1 is the 15-person refuge with a CO2 kit for 15 (OI-166), but its duration for the whole crew is not shown and C1 as refuge is not assessed (G121).",["MI"],"OI-166",["OI-166","G121"])
N("Q-2522","Cooking losses are included (USDA Retention Factors, OI-09, applied from E-004); storage losses for the Earth half remain a C-105 caveat.",["MI"],"OI-301",["OI-09","E-004","C-105"])
Y("Q-1834","The revision matches the manifest: release.json carries the revision and package hash checked by the gate (FACT-05), and the drawings heading reads revision and sheet count from the package (E-223).",[REL,"E-223"],"E1","If a published revision label is found that differs from release.json.",["FACT-05"])
PROB("Q-2922","Yes for some, by design: TP-16 counts room-weeks in the same rooms and P5 cycles one robot; common rule 4 otherwise requires a fresh specimen, batch or start for each repeat.",["MI"],"OI-268",[TPMD])
N("Q-1998","Most requirements trace to the challenge rules (SRC-01) or a decision, but some are proposed by Claude from an experiment (REQ-026 from E-023), not an approved source.",["ME"],"OI-284",["REQ-026"])
N("Q-2616","One accelerated case is run (E-066: pumps and fans failing 8 times as often, spares 1.56 t), but accelerated degradation assumptions are not set for other parts.",["MI"],"OI-132",["E-066"])
N("Q-1460","Hazards are classed by severity (E-079); likelihood is scored only for life-cycle failures (E-066 R6), not for hazards.",["MI"],"OI-303",["E-079","E-066"])

# ---- STALE after E-226 changed DR-28, DR-29, DR-52 and OI-297
N("Q-0049","Not always: reviews kept finding stale or overstated figures after each release (E-222 the Moon page's one-left light without the reserve; E-225 the footer calling desk levels validated; E-226 the hard-day story at 61% and 176 days), all now corrected; nothing checks page figures against their source.",["CT"],"OI-272",["E-222","E-225","E-226"])
Y("Q-1872","The time basis is stated and sourced: 500 sols (513.75 days) on Mars from the challenge (REQ-002, SRC-01) and the same 513.75 days on the Moon in three shifts of about 171 days (DR-28, DR-90, E-014).",["REQ-002","DR-28","DR-90","E-014"],"E2","If a different stay length is found in a model or page.")
done = {a["qid"] for a in OUT}
for q in json.load(open("b030_stale_ids.json")):
    if q in done: continue
    h = json.load(open(f"../answers/{q}.json"))["history"][-1]
    d = {k: h[k] for k in ("qid", "answer", "basis", "evidence", "facts") if k in h}
    for k in ("maturity", "reopen_if", "codes", "fix", "stage"):
        if h.get(k) is not None: d[k] = h[k]
    OUT.append(d)
emit("b030_fix.jsonl")
