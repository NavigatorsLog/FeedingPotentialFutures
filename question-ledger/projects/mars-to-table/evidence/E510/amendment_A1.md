# E-510 amendment A1
2026-12-29, after the run. AI safety gate not yet passed; human review required (DR-25).

**What the frozen script picked.** Layout (b), 46 panels. In the coldest room it holds 13.4 h with soil and 8.2 h before it. Layout (a), 91 thin panels, holds 14.7 and 9.1 h.

**What is wrong with that.** My rule for picking was badly written. It says to take (a) if it "holds at least 1 h longer in the coldest room", without saying in which state. The script asked for 1 h in both states: 1.3 h with soil and 0.9 h before it, so it kept (b). Read for the soil state alone, the same sentence picks (a).

**What I do, knowing the results [CL].** I take (a). Two reasons, both on the safe side and neither about looking better:
- 14.7 and 9.1 h is what Christopher was shown when he said yes. (b) holds an hour less, and he would have to be asked again.
- (b) fails R2: with a closed floor it holds 11.4 h against 11.51 h. (a) passes R2 with 12.0 and 7.8 h.
The price is plastic: (a) keeps all 91 panels, so the change saves less weight than (b).

**Still reported as failures.** The frozen pick was not used. R3 fails for both layouts: in the middle case, with soil that insulates well, (a) keeps a room warm 27 to 31 h where today's design does 31 to 33 h, because there is less water. That is more than twice what is needed.

**Added.** post_E510.py works out the least water, the reserve and the weight for (a) with the same functions. The panels are counted at the full plastic weight of today's, although thinner ones would need a little less.
