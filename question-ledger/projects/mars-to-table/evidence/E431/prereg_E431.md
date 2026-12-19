# E-431 preregistration: map our test procedures to NASA's 2026 gap IDs (OI-551a, DR-159)
AI safety gate not yet passed; human review required (DR-25). Frozen before any mapping is made. [CL] marks Claude's choices.

**What is measured:** which of NASA's 128 gap items each of our 43 test procedures speaks to, and how strongly. The gap items are 59 data gaps, 57 technology gaps and 12 utilization long poles (nasa_gaps_pack.json). The procedures are TP-01 to TP-35, P1 to P7 and BT-1 (tests_pack.json).

**Instrument:** two independent blind mappers (model subagents, sonnet and opus). They get the same two packs and the same instructions (mapper_instructions.md), and neither sees the other's work or Claude's expectations.

**Grades:**
- **DIRECT:** the test, as written, measures a quantity that the gap item names in its description or target, in the conditions it names or in a ground or bench analog that the gap item treats as a step.
- **PARTIAL:** the test measures something that feeds the gap: a precursor, a component, or the same quantity under conditions the gap item says are not enough on their own.
- **Anything else is not listed.** At most 6 gap items per test.

**Decoy:** TP-D, a timed reading aloud of a library book, must map to nothing. A mapper that maps it is rerun once with no change of instructions; if it maps it again, that mapper is reported and excluded.

**Agreement measures:**
- the Jaccard overlap of the (test, gap) pairs, ignoring grade;
- grade agreement on the shared pairs.

**Rule (fixed now):**
- **The consensus map** is the pairs both mappers list, at the lower of the two grades. Pairs only one mapper lists are reported as disputed.
- **Maturity:**
  - if Jaccard is 0.5 or more [CL], the consensus map is reported at maturity 2 (two independent looks agree);
  - below 0.5, it is reported at maturity 1, with the full dispute list.

**Reported either way:**
- the consensus map;
- the disputed pairs;
- the tests that map to nothing;
- the NASA gap items touched by no test.
