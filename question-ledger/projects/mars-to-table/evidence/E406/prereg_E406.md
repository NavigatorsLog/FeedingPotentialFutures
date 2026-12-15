# E-406 preregistration: the night operating rule for growth rooms (OI-541)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-15. Decision DR-138 (Christopher, 15:25): portable oxygen monitors always, the night air boost, and an entry check always.

## Question
Turn the decision into a rule the design can carry: how much boost air, what the entry check reads, what the monitors must be, and what the boost does to the ducts, fans and the habitat's CO2.

## Checks and rules (fixed before running; inputs_E406.json, every number sourced)
- **R1 boost air:** at 450 m3/h, with E-405's model unchanged, every room holds 4 working crew at or above 127 mmHg from the 33.8% start. PASS if all four rooms do.
- **R2 entry check thresholds:** night without the boost, up to 2 crew if the room analyzer reads at least 34.0% plus the 0.1% sensor error; with the boost running, up to 4 if it reads at least 33.8% plus 0.1%. Confirm both hold 127 mmHg in every room by rerunning E-405's model from those true values.
- **R3 ducts:** the boost plus the spine trunk fits the spine duct with 20% margin; the boost plus the commons meal boost plus the trunk is checked too (an interlock is needed if it doesn't fit); the branch duct for 450 m3/h at 5 m/s fits under the 0.29 m overhead limit.
- **R4 fan:** boost fan power at the worst of the E-404 bands is reported.
- **R5 CO2 to the habitat:** with the boost, the room's night crop CO2 goes to the habitat; PASS if it is at most 20% of crew CO2 (E-189 K10).
- **R6 portable monitors:** compute what a sea-level-calibrated percent monitor would show at cabin pressure, and the partial-pressure alarm point equal to 127 mmHg inspired.

## Control
E-405's design case reproduced exactly (limit 0, empty G2 127.04 mmHg) before any other result is used.

The outcome is reported whichever way it lands.
