# Workforce Walkthrough roster v1 (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Not part of the design record. The one-line functions are scaffolding written by Claude [CL] so each role can be walked; they are not design decisions. A role marked 'no' is a role the concept needs but the record does not define: each becomes a need (WW-N, type role) when walked.

| Tag | Phase | Role | Sites | Function [CL] | Record basis | Defined |
|---|---|---|---|---|---|---|
| WW-R-001 | 1 Design and assurance | Project lead and decision authority | all | sets goals, decides among options, accountable for the record | DR-25, DR-83, DR-108 | yes |
| WW-R-002 | 1 Design and assurance | Systems integration engineer | all | keeps interfaces, budgets and configuration consistent across disciplines | OI-379, OI-278 | no |
| WW-R-003 | 1 Design and assurance | Configuration manager | all | controls revisions, change propagation and who revalidates after a change | OI-379, OI-274 | no |
| WW-R-004 | 1 Design and assurance | Electrical power engineer | all | power chain, feeders, panels, ride-through, load shed | E-344, E-348, E-349 | partly |
| WW-R-005 | 1 Design and assurance | Thermal and fluids engineer | all | coolant loops, drain-down, condensate recovery, heat rejection | TP-13, TP-16 | no |
| WW-R-006 | 1 Design and assurance | Structures and pressure vessel engineer | Moon, Mars, twin chamber | growth room vessels, spine, hatches, shell factors | D-611, OI-289 | no |
| WW-R-007 | 1 Design and assurance | Crop lead (plant scientist) | all | crop plan, cohorts, yields, growth rooms | DR-87 | partly |
| WW-R-008 | 1 Design and assurance | Food scientist and menu designer | all | menu, nutrition checks, recipes, food safety of grown food | E-046, E-215 | partly |
| WW-R-009 | 1 Design and assurance | Human factors engineer | all | crew time, workload, layout, living experience | OI-295, E-132, E-149 | no |
| WW-R-010 | 1 Design and assurance | Fire and materials specialist | all | materials at 34 to 37% oxygen, suppression, fire tests | D-611, OI-393 | partly |
| WW-R-011 | 1 Design and assurance | Human safety engineer | all | hazard analysis, safeguards, occupancy holds | DR-25, OI-266 | partly |
| WW-R-012 | 1 Design and assurance | Controls and software engineer | all | controllers, alarms, data, fault handling, precursor autonomy | OI-328 | no |
| WW-R-013 | 1 Design and assurance | Independent reviewer and acceptance authority | all | reviews results and closes holds; no hold closes without them | OI-266, OI-298, DR-25 | no |
| WW-R-014 | 1 Design and assurance | Food safety and microbiology specialist | all | produce microbiology on recycled water, residue loop hazards | TP-07 | no |
| WW-R-015 | 2 Procurement and manufacturing | Procurement and supply planner | all | buys, tracks and delivers hardware, spares and consumables | none | no |
| WW-R-016 | 2 Procurement and manufacturing | Pressure vessel fabricator | Moon, Mars, twin | builds and proof-tests vessels | none | no |
| WW-R-017 | 2 Procurement and manufacturing | Electrical assembly technician | all | builds panels, converters, harnesses | none | no |
| WW-R-018 | 2 Procurement and manufacturing | Quality inspector | all | inspects parts against drawings, records nonconformances | none | no |
| WW-R-019 | 2 Procurement and manufacturing | Calibration laboratory | all | calibrates instruments and keeps the records | OI-286 | no |
| WW-R-020 | 3 Earth twin build and test | Twin facility manager | twin | runs the Fresno twin, staff, access and site safety | DR-28 | partly |
| WW-R-021 | 3 Earth twin build and test | High-voltage electrician | twin | installs and isolates feeders and panels | none | no |
| WW-R-022 | 3 Earth twin build and test | Fluids and plumbing technician | twin | coolant, nutrient and water plumbing | none | no |
| WW-R-023 | 3 Earth twin build and test | Chamber operator | twin | runs the steel chamber at base pressure and oxygen | DR-28 | no |
| WW-R-024 | 3 Earth twin build and test | Test conductor | twin, labs | runs each test procedure as frozen, stops it when required | TP-12, OI-286, OI-370 | no |
| WW-R-025 | 3 Earth twin build and test | Test technician | twin, labs | sets up articles and instruments, takes samples | OI-286 | no |
| WW-R-026 | 3 Earth twin build and test | Test witness | twin, labs | observes and signs that the test ran as written | OI-286 | no |
| WW-R-027 | 3 Earth twin build and test | Analytical chemist | labs | water, nutrient and gas analyses | TP-12 | no |
| WW-R-028 | 3 Earth twin build and test | Growth technician | twin | plants, tends and harvests test crops | none | no |
| WW-R-029 | 3 Earth twin build and test | Sensory panel coordinator | twin, labs | runs blind taste panels | TP-18 | no |
| WW-R-030 | 3 Earth twin build and test | Environment, health and safety officer | twin, labs | gas monitoring, permits, emergency response | OI-370 | no |
| WW-R-031 | 3 Earth twin build and test | Test data manager | twin, labs | keeps raw data, hashes and the test-run record | OI-298 | no |
| WW-R-032 | 4 Qualification and integration | Qualification test engineer | flight hardware | vibration, vacuum, thermal and life tests for flight | none | no |
| WW-R-033 | 4 Qualification and integration | Integration and packing engineer | flight hardware | packs hardware, seeds and food for launch, mass and stowage | none | no |
| WW-R-034 | 4 Qualification and integration | Logistics and manifest planner | all | what flies when, Earth food and spares manifest | DR-91 | no |
| WW-R-035 | 4 Qualification and integration | Seed bank and planting stock custodian | all | keeps viable seed and spawn through storage and flight | none | no |
| WW-R-036 | 5 Launch and transit | Launch site technician | flight hardware | late loading, checks before launch | none | no |
| WW-R-037 | 5 Launch and transit | Precursor mission operator | Moon, Mars | operates the unattended greenhouse from Earth before crew arrival | OI-328, DR-107 | no |
| WW-R-038 | 6 Surface deployment | Power field installer | Moon, Mars | reactor field connection, buried cables | D-400 | no |
| WW-R-039 | 6 Surface deployment | Assembly crew | Moon, Mars | assembles and connects modules on arrival | none | no |
| WW-R-040 | 6 Surface deployment | EVA crew | Moon, Mars | outside work: cabling, filters, CO2 intake, burners | none | no |
| WW-R-041 | 6 Surface deployment | Commissioning engineer | all | brings each system on line and proves it before occupancy | OI-266 | no |
| WW-R-042 | 7 Surface operations | Commander and shift lead | Moon, Mars | runs the shift, owns go and no-go for hazardous work | DR-28, DR-90 | no |
| WW-R-043 | 7 Surface operations | Food systems engineer (crew) | Moon, Mars, twin | runs the growth rooms and the food system | OI-24, REQ-007 | yes |
| WW-R-044 | 7 Surface operations | Meal preparation specialist (crew) | Moon, Mars, twin | cooks, stores and serves food | OI-24, REQ-007 | yes |
| WW-R-045 | 7 Surface operations | Crew maintenance technician | Moon, Mars | repairs, spares, robot and pump maintenance | none | no |
| WW-R-046 | 7 Surface operations | Crew electrical duty | Moon, Mars | isolation and lockout on base power | none | no |
| WW-R-047 | 7 Surface operations | Crew medical officer | Moon, Mars | crew health, nutrition status, illness from food | none | no |
| WW-R-048 | 7 Surface operations | General crew member | Moon, Mars | shared chores, tray carrying, cleaning, meals | E-149 | partly |
| WW-R-049 | 8 Ground support | Food systems console (mission control) | Moon, Mars | watches the food system, plans with the crew | audit: mission operator | no |
| WW-R-050 | 8 Ground support | Flight surgeon | Moon, Mars | medical authority from the ground | site: flight surgeon | partly |
| WW-R-051 | 8 Ground support | Sustaining engineer | all | answers faults, approves workarounds, keeps the record current | OI-379 | no |
| WW-R-052 | 8 Ground support | Twin analog operator | twin | reproduces a base fault on Earth to test a fix | DR-28 | no |
| WW-R-053 | 9 End of mission | Decommissioning lead | Moon, Mars, twin | safes, drains and hands over or shuts down | TP-13 | no |
| WW-R-054 | 9 End of mission | Records archivist | all | keeps the full record and data for the next base | none | no |
