# E-448 amendment A1 (after the run)
AI safety gate not yet passed; human review required (DR-25).

**What happened:** the scenario test FAILED on one case, "full design with half the reserve eaten". It was expected AMBER and came out RED. The cause was in my test, not the rule. I had coded that case as 0.5 minus 0.000000001, which falls just below the RED line. So the test was checking a different case from the one the prereg describes.

**Change:** the case is coded as exactly half (r = 0.5), as the prereg states. The bands, thresholds and every other case are unchanged. The original FAIL is kept in results_E448_original_FAIL.json.

**Lesson:** a boundary case (exactly at a band edge) belongs in the test plan on purpose, written as the exact edge value.
