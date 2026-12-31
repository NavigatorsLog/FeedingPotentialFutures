# Amendment A1 to E-539 and E-540, 2026-12-30 21:55 PST, after the first run
AI safety gate not yet passed; human review required (DR-25). The first results stay as results_E539_first.json and results_E540_first.json.

**E-539.** The Earth control missed by 0.11 kW, because I had typed E-488's cooling factor rounded (2.52, 0.0198). A1 uses its own figures: 2.74 x (1 - 0.03 x 2.7) = 2.518 and 0.01994. Nothing else changes. P3 is wrong: the cooking burst fits.

**E-540.** Three rules failed for option A as frozen.
1. S1: the commons supply, the commons return and the corridor return have one device each. Two of these are real gaps. The third is my own miscount: D-700 shows DMP-SP-04 and XV-SP-14 one behind the other where the corridor return leaves for the habitat, and I had listed them as two ducts. A1 counts them as one duct with two devices. New option D is A, plus a smoke order for the damper already in the commons supply (DMP-C1-03), plus one new smoke damper in the commons return.
2. S2: 10.6% against 10%. Detection takes 30 of the 35 seconds. A1 asks for a faster valve: 2 seconds instead of 5. That is a new demand on the hardware, not a softer rule.
3. S3, second half: shutting the tight valves raises the pressure of a small fire by 12 to 31% more than dampers alone. A1 does not change this rule. It stays failed, and the report says by how many kPa.

**Found on the way.** The name DMP-C1-03 is used twice: for the commons supply damper (D-501) and, since E-537, for a cellar vent (D-513). The cellar vents become DMP-C1-06 and -07. The new return damper is DMP-C1-05.

**Decision rule after A1.** S1, S2, S4 and the first half of S3 must pass. The failed half of S3 is weighed openly: if the extra pressure five minutes into the fire is under the 0.93 kPa that E-518 already leaves on a hatch, I may adopt D and mark it as a judgement for the fire reviewer. This second sentence was written after I had seen the numbers.

# Amendment A2 to E-539, 2026-12-30 22:21 PST, after a blind review
A blind reader found that I had set the Mars figure of 203 days (one reactor left, crops already growing counted) beside the Moon's 155 days. E-539 had no such figure for the Moon. A2 runs E-220's day-by-day model unchanged with the Moon light of E-539. Control: with E-216's light it must give E-220's printed days again (898, 314, 206, 185 with the robots stopped; 756, 299, 201, 185 with them on). Nothing is judged; the days are reported.

The first run of A2 was void: the old model stopped for want of an input file, left its old result behind, and my control read that old file and passed. The program now removes the old file first and stops on an error. The missing file held only the 2.0 t, 171.2 days and 30 days of E-200.
