# E-432: sunlight dependencies in the Moon design (OI-551d)

AI safety gate not yet passed; human review required (DR-25).

**Decision:** DR-159. Christopher, 2026-12-18 16:46: "We do need to confirm sunlight dependencies."

**Rule:** prereg_E432.md, frozen before this write-up.

## Verdict: CHECK, with no NEEDS SUN items
- **Nothing in our Moon power chain or survival chain needs sunlight.**
  - Power comes from four 100 kW fission units (DR-31) over a 3 kV ac cable (DR-51).
  - The ride-through batteries are charged by those reactors.
  - The heater that runs with no power burns stored methane in stored oxygen.
  - The crop lights are LEDs. No crop light comes from the Sun.
  - So NASA's 120 to 354 h shadow periods do not cut our power.
- **One item where sunlight hurts has no sizing record I could find:** the main heat rejection.
  - It runs through the habitat's thermal loop (TCS-HAB, an interface), with radiator areas from E-057 and E-060.
  - Those records size the area on load but do not show a sunlit case.
  - The emergency radiator (TCS-EM) was sized for its worst daytime environment (E-174, DR-66), so the method exists. It just hasn't been applied to the main radiators in our records.
- **The scale-down case is where sunlight would matter.**
  - If a smaller version of our system ran on NASA's own Moon Base power (3 to 5 kW nodes, a central site over 10 kW, built from nuclear "or by aggregating other power technologies"), it could inherit a dependency on sunlight.
  - Then a 120 to 354 h shadow would be 1.2 to 3.5 times our 100 h passive hold, and the hold or the stored energy would have to grow.
  - Any scale-down design should start from that number.

## Element list
| Element | Tag | Record |
|---|---|---|
| Main power: four 100 kW fission units, 3.06 km out | NONE | DR-31, E-091 |
| Reactor-to-base cable, 3 kV ac, surface-laid | NONE | DR-51, E-136 |
| Converter station, main board, essential buses | NONE | D-204 to D-207 |
| Ride-through batteries (battery mode) | NONE: charged from the reactors | D-210, E-385 |
| Power-free heater (stored methane and oxygen) | NONE | DR-18, D-340 |
| Thermal-mass water and UV loop | NONE: the loop is shed first | E-401, E-426 |
| Crop LED lights, pumps, air, harvest cells | NONE: base power | D-200, D-310, D-410 |
| Emergency radiator TCS-EM, flat, facing up | SUN HURTS, sized for the worst daytime case | E-174, DR-66 |
| Main heat rejection through the habitat loop TCS-HAB | SUN HURTS, no sunlit sizing case found | E-057, E-060; interface |
| Shell heat gain under the blanket in sunlight | SUN HURTS, small, not computed | E-401, E-405 (daytime not modelled) |
| Moon solar towers (OI-193 option b) | not chosen (fission chosen, DR-29) | E-088 |

**Control:** E-094's photovoltaic figures belong to the Earth twin and are not in the Moon list. PASS.

## Follow-up
Run the sunlit case for the main heat rejection, using the E-174 method, or confirm that the habitat side covers it.

## Limits
- This is a desk audit of our own records.
- The habitat's thermal loop is outside our design boundary.
- NASA's shadow figures are for south-pole sites in general, not a chosen site.
- Maturity 1.
