# Workforce Walkthrough protocol, version 3: depth (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Christopher's direction 2026-12-09 (DR-111). Versions 1 and 2 are kept unchanged; this file lists what changes. Frozen and hashed before the fresh control list is drawn and before any development or walkthrough text is written. Claude's choices marked [CL].

## Plain-language summary
The first two runs had each person do their task but never check the numbers behind it, which is where engineering gaps hide. Now each action is followed down, layer by layer, until it reaches the number or calculation the person would have to rely on. Four questions push each person deeper: what the job needs, what they must sign for, what a skilled person would wonder about, and what they would be blamed for. We record how deep each gap was found, so "an unknown number of layers" becomes something we measure. The 18 known gaps already seen are used to learn where engineering gaps surface; the test uses 10 fresh ones I have not seen. Half-matches now count as half. The pass bars stay.

## D1. Depth layers (adds to the frame in version 1, section 5)
Each action in a walk is followed down until a need is logged or layer 4 is reached:
- **L1 Task:** the step the person does.
- **L2 Thing:** the drawing, part, tool, material, setting or rating the step uses.
- **L3 Check:** the check a competent person in that trade makes on that thing before relying on it: fit, rating, tolerance, compatibility, code clause, sign-off.
- **L4 Basis:** where the number that check needs comes from (a calculation, analysis, test or source), and whether the record has it.
Every need records the layer it was found at (WW-N field "depth").

## D2. Four lenses (each walk applies all four)
- **Process:** doing the steps in order, with the things in hand.
- **Obligation:** what the person must inspect, certify or sign, and the evidence a signature needs.
- **Curiosity:** the question a skilled person asks when a value looks odd or unexplained ("why this thickness?", "what happens at the start-up surge?").
- **Responsibility:** what the person answers for if it fails, and so what they insist on seeing first.
Every need records its lens.

## D3. Capability cards (WW-C), written before the walks
For each role walked, one card lists: the things the role touches (L2), the checks the trade obliges it to make (L3), and the numbers those checks need (L4). Built from the record and general trade practice [CL]; trade practice is marked [CL] and is not a claim about the design. Cards are how each role is made "capable of discovery".

## D4. Development set and test set
- **Development set:** the 18 open items already seen (E-353's 8 and E-354's 10). Claude may study them to write a discovery map: for each, which role, at which stage, through which lens and at which layer it would surface. The map informs the capability cards in general terms only (trade checks, not item answers).
- **Test set:** 10 open items drawn with seed 3560 from the blind screener's E-354 pool (65 items) minus the 10 already drawn there, sealed before the map, the cards or any walk is written. Claude does not read the pool or the list until scoring.

## D5. Which walks [CL, fixed now]
Six deep walks in phase 3, of the roles that touch hardware: high-voltage electrician, fluids and plumbing technician, chamber operator, test conductor, growth technician, EHS officer.

## D6. Scoring (bars unchanged; one rule fixed)
1. Confirmed new gaps: at least 1 per deep walk (blind gate, "not covered" only).
2. Known-gap recall on the test set: at least 50%, over all phase 3 needs. **Partial matches count half** (fixed now; version 2 left this open).
3. No invention leak survives review.
All three pass: continue to phase 4. Any fails: pause for Christopher.

## D7. The engineering question, with a fair comparison
Christopher's hypothesis: depth lets roles find engineering gaps. Measured, not assumed:
- The blind gate labels every need, old and new, as "engineering analysis" (a calculation, sizing, rating, structural or physical basis) or "operational" (who, when, what is logged or told), without being told which run a need came from.
- **H-ENG passes** if the share of confirmed gaps labelled engineering is at least 30% in the deep walks [CL] **and** at least twice the share in the shallow walks of E-353 and E-354 (the baseline).
- The layer distribution of confirmed gaps and of recall matches is reported.
H-ENG is reported either way. It does not by itself continue or stop the method; it tells Christopher whether depth did what he expected.

## D8. Disclosed limits
The writer has read the whole record over many sessions; no walk is blind. The development set comes from items the method missed, so the cards are shaped by past failures; the fresh test set is the check on that. Trade practice in the cards is general knowledge, not verified against a working professional.
