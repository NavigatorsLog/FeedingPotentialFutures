# R-12 external review register: structures walkthrough

Date 2026-12-08. Source: an outside AI evaluation of walkthrough/structures.html pasted by Christopher (inputs/d980bceb-attachment.txt, hashed in FROZEN_INPUTS_R12.txt). Each finding checked against the record by Claude [CL] before a verdict. AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
The reviewer liked the approach (drawings, then reviewed records, then the 3D model, then checks) and found one real flaw: the model draws sizes the drawings do not give (rack height, hatch diameters and others) without saying so, and some of those objects carry a "dimensioned" label they have not earned. A full audit confirmed it across all three sites. That is fixed next (E-329): every size in the model will say whether it is printed, worked out from printed values, a modelling choice, or a placeholder, and the build will refuse a size that does not say. The reviewer's larger ideas (structural load paths, section cuts, exploded views, pressure-boundary layers) mostly need design decisions the drawings have not made yet (HOLD 60, 61, 64, 65), so they are recorded as a new open item rather than drawn.

## Findings
| ID | Finding | Checked against | Verdict |
|---|---|---|---|
| R12-01 | Rack objects are 2.25 m high and labelled dimensioned, while record S11 says rack height is not printed | structures_mars.json and structures_earth.json; audit of every object (48 rack and 32 upper-tier objects on Mars, 20 in the Earth chamber) | Upheld. Fix in E-329 |
| R12-02 | Hatch objects have diameters although their records give no size | S02, S03, S07, T07 (the 1.0 m chamber hatch is printed; the others are not) | Upheld for S02, S03, S07; not for T07. Fix in E-329 |
| R12-03 | The same must hold for every modelled component; a model must never turn an unknown dimension into an apparent specification | Claude's audit: crossover diameter and length (S08, labelled dimensioned), pad diameters (S19, M05), habitat box (S15, M10), Lookout room height (S09, M03), Earth saddles, chillers, dry coolers, pump and lock (T06, T08, T09, T11, T12), reactor size, outline sizes | Upheld. Fix in E-329 |
| R12-04 | Formal distinction: source, derived, modelling assumption, placeholder, verified; enforced programmatically | E-324, E-326, E-328 checks test sizes against printed values but do not test that every drawn size is declared | Upheld: source, derived (with its formula), assumption and placeholder in E-329. "Verified" is not used: no dimension has been independently checked against hardware or a human review (DR-25) |
| R12-05 | Every unresolved HOLD should remain visible to the reviewer | HOLD markers exist on all three sites but there is no list | Upheld. A HOLD list per site in E-329 |
| R12-06 | Versioned data contract so a change to the JSON cannot silently break the renderer | No schema version in the scene files | Upheld. Schema version checked in E-329 |
| R12-07 | The walkthrough verifies the translation of drawings, not the engineering validity of the drawings | E-324, E-326, E-328 reports say so | Agreed; already stated. Keep visible |
| R12-08 | Structural layer (ring frames, floor supports, rack anchoring, load paths), pressure-boundary layer, assembly layer, failure layer, section cuts, exploded views, drawing-to-model comparison | HOLD 60 (rack anchoring, ring frames, floor structure), 61 (vessel gap, access, penetrations), 64 (second connector), 65 (pressure margin, test pressure, relief) are undecided | Deferred to OI-424: most layers need data the drawings do not hold yet; drawing them now would invent the design. Section cuts and pressure-boundary highlighting of what is drawn could come first |
| R12-09 | Pressure-vessel documentation list (design pressure, MAWP, external and vacuum cases, welds, fatigue, penetrations, relief, proof test) | D-400 note 10 gives the 66.2 kPa design case and relief valves; HOLD 65 holds margin and test pressure | Noted; it belongs to the design, not the walkthrough. Linked to HOLD 65 and OI-102 in OI-424 |
| R12-10 | Regolith cover: thickness, loading, settlement, shielding | Mars cover thickness not established (S17); Moon 75 g/cm2 printed (M02) | Agreed; the walkthrough already shows the Mars cover as not established and the Moon thickness as not printed |
| R12-11 | Accessibility 6/10; keyboard navigation and textual object inspection | The Find menu and panel give a text route; no keyboard camera controls; no screen-reader test | Partly upheld; remains under OI-423 (real-device and screen-reader tests) |
| R12-12 | Score table and final verdict | Opinion | Recorded, not acted on |

## Actions
- E-329: geometry provenance for every drawn size on all three sites, enforced by the build check; HOLD list; schema version.
- OI-424 (new): structural and pressure-boundary layers, section cuts and exploded views, as the drawings decide HOLD 60, 61, 64 and 65.
