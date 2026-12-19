# E-465 preregistration (DR-182, OI-306, OI-559): orbital contingency depot
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run.

- **Question:** does an orbital depot beat a surface cache or a per-flight food margin as a way to get help to a Mars base?
- **Four options (DR-182):** S surface cache a few km from the base; G E-464's per-flight margin, held in the base stores; D1 depot in orbit with small rocket landers; D2 depot in orbit with Pathfinder-style capsules (heat shield, parachute, airbags).
- **Instrument:** mass needed in Mars orbit to put a payload on the ground = payload / useful landed fraction (big lander 28/75; small lander 2.0/9 to 2.0/10; airbag 185/835 to 445/835), times 1.1 to 1.3 for a depot [CL]; both routes reach Mars orbit first, so that cost drops out [CL]. Help time and coverage of four failure classes are coded in inputs before the run [CL].
- **Independent unit:** one payload delivered by one option.
- **Payloads:** seed and culture kit 0.05 t [CL]; spare power chain 0.3 to 1.41 t (E-456); one-unit-out food gap with wheat lost to 275 d, M2 with collapse 1.62 to 1.76 t and M4 3.63 to 3.99 t (E-464).
- **R1:** mass in Mars orbit per payload and option; airbag capsules needed at 445 kg each.
- **R2:** coverage of F1 to F4 and help time per option.
- **R3:** for N = 1 to 5 bases, the depot's mass against N caches or N margins; break-even N.
- **Win rule (stated to Christopher before the run):** a depot option wins only if it covers a failure class the surface cache cannot AND needs less mass in Mars orbit than the margin option for the same coverage.
- **Controls:** C1: the fractions reproduce their sources (0.373; 0.200 to 0.222; 0.222 to 0.533). C2: a zero payload needs zero mass for every option.
- **Decoy D1:** the win rule applied to the surface cache itself (no class it covers that S does not) must return "not a win".
- **Prediction P1:** for one base, both depot options need more mass than the cache or the margin for every payload, so neither wins at N = 1.
- **Prediction P2:** the rocket-lander depot breaks even with caches at 2 or 3 bases.
- **Prediction P3:** both food payloads need 4 or more airbag capsules; the seed kit and the low end of the power chain fit in one.
- **Long-range ideas recorded without a run:** a tether hanging from Phobos and a lunar space elevator.
- **Reported either way.**
