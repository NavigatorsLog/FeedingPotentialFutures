# E-333 report: three new holds, and D-400's cost table on the current volume

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary

- E-332 found three undecided items that no hold marked: the hatch sizes between modules and spine, the first habitat connector, and the Earth twin's cooling after the bigger crop plan (DR-87). It also found D-400's cost table still on the old volume.
- I wrote a hold for each and gave them to two blind reviewers with a planted fake. Both caught the fake. Both also found real faults in all three of my texts, so by the preregistered rule none could be drawn yet (R3 failed).
- Three more blind rounds followed (E-334 to E-336), each under the same rule with a new planted error. Every round's reviewers caught the plant.
- Result: HOLD 162 (hatch openings) passed in E-334 and HOLD 163 (first habitat connector) in E-336; both are drawn in Rev EI. HOLD 164 (Earth twin cooling) failed four times on how it cited records, never on its numbers, so it is not drawn. It is tracked as OI-433, and the choice is Christopher's.
- The cost table is now on the current volume: 3,903 m3, 52.3 t structure, 42.0 t added, 35.9% of the baseline.

## What the reviews found (verified by me against the record before acting)

| Hold | Finding | Source checked |
|---|---|---|
| 162 hatch | Three records already assume three different hatch sizes: DR-72 800 mm (carts cannot pass), E-181 a 1.2 m clear passage [CL], E-116 a 0.6 x 0.9 m cart with 2.1 m headroom [CL] | DR-72 text; E-181 disclosures; E-116 catalog row |
| 162 hatch | 0.80 m is a planning value, not a floor: E-139 checked only HT-SP-01 | E-139; OI-226 |
| 163 connector | D-700's egress formula adds a flat 20 m to every path; the note does not say it is this connector, so that reading is mine [CL] | D-700 note 1 |
| 163 connector | REQ-026 bounds the connector by walk (330 m, at most 4 hatches) and by time (16 min target, 30 min limit) | catalog REQ-026 |
| 164 Earth | Two of three 137.8 kW chillers carry 275.6 kW against a 275.5 kW duty: any rise removes the spare | D-409 |
| 164 Earth | DR-87 raises the duty to about 291.1 to 296.2 kW [CL first scaling]; site load about 409.9 to 416.9 kW against 388.6 | E-213, D-202, D-409; calc_164.json |

My own errors, caught by reviewers: chiller power scaled from "about 101" instead of the printed 100.6 kW (E-333 confirming look); a site-load high end that mixed two bases, 412 instead of 416.9 kW (E-334); attributing D-202's load rows to E-138 when they cite C-288 and E-048 (E-336).

## Preregistered checks (E-333)

| Check | Result |
|---|---|
| R1 evidence | Pass |
| R2 no duplicate, planted hold rejected by both | Pass |
| R3 each hold meets P1 to P8 as frozen | FAIL (all three needed changes) |
| R4 cost table: control reproduces 3,879 / 52.0 / 41.7 / 35.6 | Pass; current 3,903 / 52.3 / 42.0 / 35.9 |
| R5 drawing checks D1 to D20 and frame | Pass on Rev EI as published (163 numbered, 67 resolved, 96 open; content changes on D-001, D-005, D-006, D-400 only) |
| R6 consistency after publishing | See the release check |

Verdict: E-333 FAIL on R3, reported as such. The holds that are drawn were drawn on E-334 and E-336's authority, not E-333's.

## Lesson

Each revision added clauses, and each clause was a new claim that could be wrong. E-336 cut the texts to what P1 to P8 need and checked every record fact in code before review (self_check_E336.json). That is when HOLD 163 passed.

## Side findings

- OI-243 numbered its holds one lower than the register (HOLD 115 to 119 for 116 to 120); corrected with strike-through.
- D-201 and D-204 print the 272.7 kW food-system load from before DR-87 (OI-434).
- D-700 cites DR-15 for the second connector's 48 m, but DR-15 gives no length (OI-435).
- The decoy sheet D-450 (not in the set) numbers its own hold next after the register; it moves with every new hold and is harmless.
- Found after release, while updating the catalog Sheet: the same off-by-one runs through every open item written from E-135 to E-138. OI-239 says HOLD 102 to 106 for register 103 to 107, OI-240 HOLD 107 to 109 for 108 to 110, OI-242 HOLD 110 to 113 for 111 to 114, as OI-243 did. Register entry 102 (a resolved gantry-rail hold) was added after those items were written. The drawings are right because they number from the register; only catalog text drifted. To be fixed with strike-through at the next release as OI-436, so the site and the Sheet stay in step until then.

## Decision for Christopher (HOLD 164)

- **Draw it now as HOLD 164** with the two attribution faults fixed (D-202 rows cite C-288 and E-048; OI-433 is new, not yet in OI-262's list), disclosed as not re-reviewed. Fast, and the drawings stop showing the cooling as settled; breaks the run-it-again rule once.
- **Fifth blind round (E-337).** Keeps the rule; costs about one more review cycle, and reviewers may find more wording to fix.
- **Leave it as OI-433 only.** No more review cost; D-202 and D-409 keep showing the old cooling with no flag, though the drawings explainer now notes it.

Files: E333, E334, E335, E336 folders (preregistrations, frozen hashes, verdicts, reconciliation and scoring scripts).
