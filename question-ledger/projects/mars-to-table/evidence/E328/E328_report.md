# E-328 report: Moon structures walkthrough

Date 2026-12-08. Third site of the structures walkthrough (DR-102, OI-423), built by Claude [CL] from E-327's reviewed records only, under checks frozen before any code (prereg_E328.md eedee60e). AI safety gate not yet passed; human review required (DR-25).

Verdict: PASS (attempt 1).

## Plain-language summary
All three bases can now be explored in 3D. The Moon base (walkthrough/structures.html?site=moon) shows the same vessels and spine as Mars under regolith, the Lookout looking level toward Earth, the 1.6 m dust lock between the habitat and the spine, the habitat as an empty labelled box, and outside the four reactors 3.06 km away, the pad 2,000 m away and the emergency radiator. Inside, the Moon base is the same as Mars, so the page sends you to the Mars base and the growth-room walkthroughs rather than drawing anything the Moon records do not hold. The drawings page now leads with an "Explore in 3D" section, sheets with a 3D view carry a button to it, the site menu has a "3D walkthrough" entry, and each base page has a "Walk round this base in 3D" button.

## Checks
| Check | Result |
|---|---|
| A1 every object has a record and every record an object | PASS (23 objects, 11 records) |
| A2 printed sizes within 0.02 m | PASS: vessels 7.70, 17.52, 16.52; spine 3.44 and 26.1; pitch 8.70; dust lock 1.6 and 2.2 |
| A3 reactors 3.06 km and pad 2.0 km, within 1% | PASS |
| A4 status on every panel (23); illustrative labels; partner volume empty | PASS |
| A5 decoy scene (dust lock 3.6 m, object with no record) | rejected both ways |
| A6 regression: Earth twin (E-326), Mars (E-324), modules 1 and 2 (E-322) | PASS |
| A7 no console errors, three sites, 1280 and 390 px | PASS |

Disclosed change after the pass: the "dust lock" camera had been placed inside the habitat's empty box, which could read as a view from inside someone else's habitat; it was moved outside and all checks rerun and passed.

## Limits (OI-423)
Bearings, the radiator's position and the lock-to-habitat arrangement are illustrative or not drawn. Tested in headless Chrome only, not on real phones or with a screen reader.
