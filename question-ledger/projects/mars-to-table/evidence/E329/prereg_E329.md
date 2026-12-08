# E-329 preregistration: geometry provenance for the structures walkthrough (R-12)

Date 2026-12-08. Answers outside review R-12 (findings R12-01 to R12-06). Written before any code. Plan by Claude [CL]. AI safety gate not yet passed; human review required (DR-25).

## Problem (found by R-12, confirmed by Claude's audit)
The structures walkthrough draws sizes its records do not give, without saying so, and some of those objects carry their record's "dimensioned" label: rack height 2.25 m (S11, T05), hatch diameters (S02, S03, S07, T08, M08), crossover diameter and length (S08), pad diameters (S19, M05), the habitat box (S15, M10), the Lookout room height (S09, M03), the Earth twin's saddles, lock, pump, chillers and dry coolers, the reactor bodies (sized inside the page code), and the outline sizes.

## Fix
Every number that sets a drawn object's size carries a provenance tag, one of:
- source: printed in the object's record, or in a named record it cites (for example the D-400 vessel schedule via S05, or DR-46 for the upper tier);
- derived: worked out from source values, with the formula stored and re-evaluated by the check (for example a cylinder length = overall minus two heads; a square side = the square root of a printed area);
- assumption: a size Claude chose so the object can be seen, with the reason, marked [CL];
- placeholder: an object that stands for something undecided or someone else's; its size means nothing.
No size is ever tagged "verified": nothing has been checked against hardware or by a human (DR-25).
The panel lists every size with its tag. An object whose record is "dimensioned" but which carries any assumption or placeholder size says so. Sizes hidden in the page code (reactor bodies) move into the data. Symbols (markers, relief-valve diamonds) carry no size and are declared as symbols. Each site also lists its undecided HOLDs, and the data files carry a schema version that the page checks.

## Checks (run before any release)
- G1 every numeric size of every drawn object, on all three sites, has a provenance tag. Pass: 100%.
- G2 every "source" value appears in its record's text or in the text of the record it names (sheet text for D-400 values; the decision text for DR-46). Pass: 100%.
- G3 every "derived" formula re-evaluates to the drawn value within 0.005. Pass: 100%.
- G4 every "assumption" and "placeholder" has a reason; every assumption is marked [CL].
- G5 the panel of every object shows each of its sizes with its tag (headless Chrome); a "dimensioned" object with an assumption or placeholder size says so.
- G6 each site lists its HOLDs; every HOLD number in the site's records appears in the list.
- G7 a decoy scene is rejected: one size with no tag, one "source" value not in its record, one wrong formula.
- G8 the page refuses a data file with a wrong schema version (shows an error, draws nothing).
- G9 regression: E-324, E-326, E-328 and E-322 checks still pass.
- PASS only if G1 to G9 all pass. Reported either way; at most two attempts.
