# E-560: the same base with fewer drawing calls, and a checker that is up to date

Written 2026-12-31, before the change was made. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

## Why
The cut view from outside needs 606 drawing calls on a phone and 709 on a desktop. The limit I set in E-478 is 500. It went over when the corridor's services came in (E-544), and I saw it only at E-559. The same old checker compares 12 sizes that later experiments changed, so it prints "false" in every release and nobody reads it.
More parts are coming (cables and supports in the rooms), so this has to be settled first.

## What I change
Parts that stand still, lie in one group and have the same material are drawn as one. Each part stays in the page for tapping, naming and measuring, it is only not drawn by itself. If a part is hidden, moved or gets another material, its group is drawn part by part again until all is as before.

## What I measure with
load.py of E-528 (calls and triangles in every state), and a new program that opens each view twice, once the old way (`lite=0`) and once the new way, and compares.

## Rules
1. Fewer than 500 calls in every state of load.py, on phone and desktop, Moon and Mars. No view needs more calls than before.
2. The pictures are the same: in no view do more than 0.5% of the pixels differ by more than 12 of 255 steps.
3. A tap gives the same part: 400 points in each view, all equal.
4. Hidden parts stay hidden and moving parts move: the walk, tap, sign and way checks of E-559 pass again with nothing worse.
5. The checker's list of sizes is taken from the present sheets, each with the sheet or experiment that set it. Then W1, W3 and W6 must read true, or the difference is a real fault and is named.

**Control:** `lite=0` against `lite=0` must give no difference. **Planted faults:** one part hidden only in the old way must be caught by rule 2 or 3; one size on the list changed by 5% must be caught by rule 5.

**What I expect.** P1: 606 falls to between 280 and 380. P2: no picture differs by more than 0.1% of its pixels. P3: of the 12 old sizes at least 10 are only an old list, and at most two are real faults.
