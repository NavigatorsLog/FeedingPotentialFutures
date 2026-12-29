# E-480 part 2 preregistration: the walkthrough's doors
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed 2026-12-28 before any door code was written.

**The fault (Christopher, 2026-12-28 17:15):** "The hatch slides away and but then you have to phase through a wall." Cause, found by reading the code: the corridor wall and each room's end cap have no opening behind the door. My earlier walk test (E-478) only checked which floor you may stand on, so it could not see this.

| Rule | Pass |
|---|---|
| P1 Nothing solid is crossed | a scripted walk enters and leaves every room from the corridor, passes both corridor hatches and enters the Lookout. At every step, rays at knee, waist and head height, at the body's centre and both shoulders (0.2 m), must cross no drawn surface. Leaves of plants and people are left out |
| P2 The door is open first | each time the walker crosses a door plane, the leaf stands at 80 degrees or more |
| P3 The leaf swings free | through its whole swing the leaf touches no other drawn part |
| P4 A shut door stops you | walking at a closed hatch without opening it moves no one past it |
| P5 It closes | 6 s after the walker leaves, every hatch is shut again |
| P6 Sizes | opening, leaf, neck, ramp and lever measured in the model are within 1% of the E-480 design |
| Control | the version released as E-478 must fail P1. If it passes, the test is no good |
| Looked at | every view of a door is looked at on a desktop and a phone screen |

E-478's rules W1 to W9 must still pass.
