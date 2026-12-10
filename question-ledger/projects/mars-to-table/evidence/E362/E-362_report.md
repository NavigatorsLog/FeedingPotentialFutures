# E-362: design-basis consistency report, first run (OI-494)

AI safety gate not yet passed; human review required (DR-25). Claude's choices are marked [CL].

## Plain-language summary
We scanned all 53 current drawings (Rev EQ) and every site page for numbers left over from an older design, mostly the earlier crop plan. The list of old numbers came from the drawing checker's own record of where each number came from, not from memory. Two judges worked apart and blind. They agreed on all 65 hits they were shown. Ten are real: numbers from the earlier crop plan shown as if they were current.
- **D-300's module water schedule** (7 numbers): every lit-area and water-use figure is from the earlier plan.
- **D-310's oxygen note** (14.76 kg/d): the current figure is 15.56 kg/d.
- **Claim PC-19** on the claims page shows the same old 14.76.
- **An answer page** gives the pressure-vessel mass as +31.5 t. The current drawing says 42.0 t.

The scanner also raised many false alarms. Most were experiment and item numbers such as "E-245". Out of 172 hits, 10 are real (6%). That is far below the 50% bar set beforehand. Under its own rule, the scanner is **not** added to the release checks and needs rework. Its findings still stand and are listed below.

## Correction (E-363, E-364)
Rows 1 to 7 below were not undeclared: the package note on D-005 (first written here as ~~D-001~~, corrected in E-364) already said D-300's water figures stay on the earlier basis until re-sized (HOLD 154). D-300 itself did not say so. The judges were asked to look at the whole sheet, and neither they nor I checked the package note.

## What was frozen
- Plan: prereg_E362.md, frozen as cb285ae9 before the scanner ran. Amendment A1 was written after run 1 was seen and is disclosed as post hoc. It covers judge sampling only; the decision rule did not change.
- Scanner: ds_report.py, hash recorded in FROZEN_E362.txt before the first run.
- Old-value source: E331/checker/registry_e331.json (4,539 registered values). That gave 142 superseded values and 258 printed forms.

## Controls
- **Positive control passed.** D-310's 14.76 was found. It matched o2_kg_d: 14.755 in E-049 against 15.564 in E-340.
- **Negative control passed.** Seven old values sit inside struck text on the site. None was scanned, as intended: struck old values are correct history.
- **Identifier rule check passed.** A seeded random 20 of the 127 identifier hits were mixed blind into the packet. Neither judge called any of them a real stale value.

## Results

| | Run 1 (frozen) | Run 2 (post hoc: identifier numbers skipped) |
|---|---|---|
| Hits | 172 | 45 |
| Real stale values (both judges) | 10 | 10 |
| Precision | 5.8% | 22% |
| Decision (bar 50%) | Below: not added to release | Still below |

- Judge agreement: 65 of 65. No split hits.
- Labelled-as-earlier: 0 found. The one line the scanner tagged "earlier" was a coincidence.
- Misses are not measured. The scanner only knows values that are in the registry. B3 from E-361 (a 297.5 peak) was not on any Rev EQ sheet in this run.

## Discrepancy register (the R-14 request, first entries)

| # | Where | Value shown | What it is | Current value and source | Status |
|---|---|---|---|---|---|
| 1 | D-300 water schedule, G1 | 85.6 m2 | lit area, earlier plan (E-049) | 88.4 m2 (E-340, bigger crop plan) | ~~undeclared~~ declared on ~~D-001~~ D-005 only (HOLD 154), not on D-300 itself (E-363) |
| 2 | D-300, G2 and G3 | 88.5 m2 | lit area, earlier plan | 91.3 m2 each (E-340) | ~~undeclared~~ declared on ~~D-001~~ D-005 only (HOLD 154), not on D-300 itself (E-363) |
| 3 | D-300, G4 | 77.5 m2 | lit area, earlier plan | 84.3 m2 (E-340) | ~~undeclared~~ declared on ~~D-001~~ D-005 only (HOLD 154), not on D-300 itself (E-363) |
| 4 | D-300, G1 | 315 kg/d | water transpired, earlier plan | 327 kg/d (E-340) | ~~undeclared~~ declared on ~~D-001~~ D-005 only (HOLD 154), not on D-300 itself (E-363) |
| 5 | D-300, G2 | 245 kg/d | water transpired, earlier plan | 253 kg/d (E-340) | ~~undeclared~~ declared on ~~D-001~~ D-005 only (HOLD 154), not on D-300 itself (E-363) |
| 6 | D-300, G3 | 864 kg/d | water transpired, earlier plan | 937 kg/d (E-340) | ~~undeclared~~ declared on ~~D-001~~ D-005 only (HOLD 154), not on D-300 itself (E-363) |
| 7 | D-300, G4 | 913 kg/d | water transpired, earlier plan | 994 kg/d (E-340) | ~~undeclared~~ declared on ~~D-001~~ D-005 only (HOLD 154), not on D-300 itself (E-363) |
| 8 | D-310 note | 14.76 kg/d | crop O2, earlier plan | 15.56 kg/d (E-340) | undeclared (already OI-495) |
| 9 | claims page, PC-19 | 14.76 kg/d | crop O2, earlier plan (E-193) | 15.56 kg/d (E-340) | undeclared |
| 10 | answers page (mass answer) | +31.5 t | pressure-vessel mass added, E-059 sizing | 42.0 t on D-400 Rev EQ (DR-44, DR-46, E-128) | undeclared |

Follow-up:
- Rows 1 to 7: OI-497, D-300's whole water schedule to be redrawn on the bigger crop plan.
- Rows 9 and 10: OI-498, site values.
- Row 8: stays under OI-495.

Neither drawing is changed in this release. The fix belongs to the next drawing revision, which also triggers the DSC runbook v2 check.

## Limits and what we learned
- **Identifier numbers.** The frozen tokeniser counted digits inside identifiers (E-245, OI-233, HOLD 155). Run 2's skip rule fixes most of these but was written after seeing the data.
- **Registry labels are loose.** Short generic labels ("m", "exp", "moon", "conv") and labels that mean different things in different experiments (E-C1-01.kW is 17.6 kW of feeder load in one run and a 15.3 kW converter rating in another) produce false "superseded" pairs. Several current values (the 175 A breaker, the 17.6 kW feeder) were flagged only because of this.
- **Coverage.** Only values in the registry can be found. Old values that never entered the registry are invisible to this scanner.
- **Rework before a re-run** [CL]: skip identifiers; drop generic labels; pair old and new values by quantity, not by label text; add a planted-miss check (seed known old values into a scratch copy, as in E-361).
