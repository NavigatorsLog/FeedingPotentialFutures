# E-269 preregistration: growth-room CO2 held at the design 1,200 umol/mol (m2t_biosim v0.5.0 + hourly controller)

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-04, before any verdict run. Christopher: "Proceed".

## Basis
- **E-266 to E-268:** growth-room CO2 seen by the crops ran from about 7,000 to 30,000 umol/mol. The fixed 19.2 mol/h injector supplies more than the crops take up.
- **Effect:** potatoes grew to about 205 kg/m2 wet and locked up about 10,000 to 12,700 L of water. 17,724 kg of potato became at most 78.5 kg of food.
- **Design setpoint:** drawing D-311 (E-188) sets 1,200 ppm CO2 in light.

## The change (one)
- **Hourly controller [CL].** Before each hour, the runner sets the injector CO2_To_Growth_Rooms to the shortfall below 1,200 umol/mol of growth-room air, between 0 and the existing 19.2 mol/h maximum. This uses BioSim's REST interface (consumer rate, CO2_Store connection), the same kind of runner-side control as E-052.
- **Target held at all hours [CL].** The design sets 1,200 ppm "in light", but BioSim lights all crops by photoperiod. There is no growth-room CO2 removal, so night respiration can raise CO2 above the target. That is reported, not controlled.
- **Everything else as E-268:** v0.5.0 config (655d5abe), with the exp fix, dehumidifier at 70% RH and the DR-71 condensate loop.

## Development (dev_log_E269.md; not evidence)
- 30-day check: growth-room CO2 held at 1,095 to 1,197.
- Potato wet biomass was 14 kg on 18 m2 at day 30.

## Pass rule: B0, full 513.75 days (as E-266 to E-268)
- **R1:** all 15 alive.
- **R2:** grown food rises, then falls.
- **R3':** O2 16 to 23 kPa while crew alive.
- **R4:** potable never zero.
- **R5:** habitat CO2 at most 1.0 kPa while crew alive.

## Mechanism test T3 (reported separately)
CONFIRMED if both hold:
- Over days 0 to 120, growth-room CO2 seen by the crops is between 1,000 and 1,400 umol/mol in at least 90% of hours.
- Peak potato wet biomass is at most 2,780 kg. That is 40 kg/m2 of the 69.5 m2 potato area, a generous upper bound [CL]. E-266 reached 14,245 kg by day 120.

## Control
**C1:** the same model without the controller (E-268's condition). The rule has two parts:
- the first death comes before day 300;
- potato wet biomass exceeds 10,000 kg by day 120.

## Reported either way
- First death day and cause.
- Water and food stores over the stay.
- Harvests by crop.
- Grown food.
- Growth-room CO2 range.
- CO2 store level.
- Transpiration and condensate.
