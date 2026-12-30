# E-532: how is a tray harvested in a Mars room with no robot?
Navigator's Log R&D, 2026-12-30. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** Christopher, standing in G2 on Mars in the walkthrough: "Is there supposed to be a robot harvester in here? The description says one thing but I don't see how that actually happens in this room."

## In short
- **There is no robot in that room.** The Moon base has one in every growth room. Mars has one for all four, in G1, to save weight (DR-53, DR-56, both Christopher's). The walkthrough told the Moon's story in every room.
- **The plan for those rooms was thin.** Crew were to carry one tray at a time through three or four hatches. The sheet said 34 minutes a day. It had left out bringing the replanted tray back. By hand it is about 60.
- **Now there is a cart.** Four trays at a time, about 30 minutes a day. Its top deck is level with a tray on the lift, so a tray slides across and nobody lifts one.
- **You can watch it.** In G2, G3 and G4 on Mars the walkthrough shows the whole round, and each part's text says what happens in that room.

## Who does each step
| Step | In G1 | In G2, G3 and G4 |
|---|---|---|
| Draw the top row forward, lower the front tray | lift | lift |
| Take the tray off | robot | crew, on to the cart |
| Take it to the robot | it is there | crew push the cart, four trays |
| Weigh, harvest, wash, replant | robot | robot in G1 |
| Bring it back | nothing to do | crew, on the same cart |
| Wait until the row of eight is empty | the other lifts | the other lifts in that room |

## Four ways compared
| Way | Moving trays (min a day) | Crew (h a day) | Hardware (kg) |
|---|---|---|---|
| **Cart, four trays (chosen)** | 30 | 1.24 | 1,696 to 2,255 |
| One tray in the hands | 60 | 1.75 | 1,666 to 2,225 |
| By hand in each room, no robot at all | 0 | 1.84 to 3.68 | 60 to 120 |
| A robot in every room | 0 | 3.00 | 3,428 to 4,897 |

**A choice for Christopher.** With crew time turned into weight at the record's own rate, no robot at all comes out lightest, as long as a tray takes a person under about half an hour. My 10 to 20 minutes is a guess. A timed harvest of each crop would settle it (OI-625).

## Four more faults found in the walkthrough
- In G2, G3 and G4 on Mars the plant food pipes and other small parts were never switched on. They are now.
- Small parts stayed switched on after a visitor left a room, which made the outside view slower on phones. They now go off.
- The galley's lower cupboard doors stood 24 mm in front of their cupboard. They now touch it.
- The WAY OUT sign on the moved escape doors lay so close to the door face that it could flicker. It now stands clear of it.

**Page checks on the last build** (folder walkthrough_checks): no pipe with an open end, nothing floating, no two faces in one plane, nothing in a walkway, every door button answers, and at most 473 drawing calls and 581,208 triangles on a phone (limits 500 and 600,000).

## Checks
| Rule | Result |
|---|---|
| T1 every step has someone who does it | PASS |
| T2 fits doors, ramp and corridor | PASS: 1.71 m tall under a 2.03 m door, 63 N up the ramp on Mars, 1.38 m of corridor left |
| T3 works with the hooked row of eight | PASS |
| T4 at most 102 crew minutes a day | PASS |
| T5 clears a door in 10 s on an alarm | PASS, 4.6 s |
| T6 touches nothing on its way round, in three rooms | PASS |
| Control: the old figures give the sheet's 33.9 min | yes |
| Control: a cart 0.40 m wider | hits the racks, as it must |
| Decoy: a lower deck at 0.40 m | fails, as it must |

## Limits
- Walking, hatch and loading times are estimates. Nobody has pushed this cart (HOLD 125, OI-251).
- Between the tallest plants and the deck above them there are 55 mm. The plant heights are from memory.
- In the model the person brushes the cart's handle for a fifth of a second while turning.
- Trays that move between rooms can carry plant disease. Washing in G1 is the only barrier so far.

**Decision:** DR-218. **Maturity:** one look.
