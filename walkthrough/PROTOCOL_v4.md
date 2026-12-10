# Workforce Walkthrough protocol, version 4: breadth and a stronger test (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Christopher chose option 1 on 2026-12-09 (DR-112). Versions 1 to 3 are kept unchanged; everything in version 3 holds (depth layers, four lenses, capability cards) except what is changed here. Frozen and hashed before the test list for this stage is screened or drawn and before any walk is written. Claude's choices marked [CL].

## Plain-language summary
Three changes. Every system on the drawings now has a person who builds it, tests it and runs it (roster v2), because the last misses sat in work nobody owned. The test of finding known gaps uses 30 items instead of 10 and two separate matchers whose scores are averaged, so luck and one reviewer's mood matter less. And every reviewer now gets the drawings, which the earlier ones lacked. The next stage walked is building and qualifying the hardware. The pass bars stay.

## B1. Roster v2 (adds to version 1, section 9)
walkthrough/roster_v2.json adds 11 roles found by a systems-by-stage audit of the drawing register (breadth_matrix.md): 18 empty owner cells in roster v1, none in v2.

## B2. This stage
Roster phases 2 (procurement and manufacturing) and 4 (qualification and integration), the next in the version 1 order: 15 roles. Every role gets one deep walk (version 3, D1 to D3) of 3 chains [CL].

## B3. Test list
1. A blind screener, given only the open-item list, a description of this stage and its 15 roles, marks which items a person in this stage would meet. Excluded before screening: the 28 items already drawn for phase 3, and open items created by the walkthrough (OI-448 onward).
2. 30 items are drawn with seed 3600 [CL] and sealed before any walk. If the pool has fewer than 30, all are used.
3. Claude does not read the pool or the list until scoring.

## B4. Two matchers
Two blind matchers score the sealed list separately against all needs from this stage. Recall = the mean of their two scores, partial matches at half. Their agreement (share of items given the same verdict) is reported.
Why 30: with 10 items, a method truly at 50% scores 40% or less 38% of the time; with 30, it scores 40% or less (12 or fewer) about 18% of the time [CL, binomial].

## B5. Gate packets
Every gate, labeller and matcher packet includes the drawing sheets (evidence/drawings/D-*.json). Found in E-355: one false invention flag, and possibly false "not covered" verdicts, because drawings were missing. All 40 earlier confirmed gaps are being re-checked with the drawings (DR-112); any now found covered are struck, not deleted.

## B6. Scoring (bars unchanged)
At least 1 confirmed new gap per walk; recall (B4) at least 50%; no surviving invention. All pass: continue to the next stage (launch and transit). Any fails: pause for Christopher. H-ENG (version 3, D7) is reported again, against phase 3's deep walks and shallow walks.

## B7. Reported, not deciding
For every missed item, the system (S01 to S17) it belongs to and whether a role in this stage owns that system, to test the breadth explanation from E-355.

## B8. Disclosed limits
As in version 3, D8. Roster v2's new roles come from the drawing register, not from people who do these jobs.
