# E-529: what is every pipe, duct, wire, tank, seal and frame made of?
Navigator's Log R&D. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen 2026-12-30 08:05 PT. Open items OI-618, OI-611, OI-289. HOLD 191.

**Why.** Christopher, 2026-12-30 07:53: "we want very little if any guessing when they read Feeding Potential Futures. That means material specs. We can't fully comprehend the weight of the base or its parts or its structural integrity without knowing those things."

**Not blind.** Before freezing I had read these and expect them to come out: sheet D-301 says its lines are 316L while E-527 weighed the plant food pipes as aluminium; polyethylene (the freeze-water panels, DR-154) passes NASA's flame test only up to 18% oxygen and D-611 asks for 36%; NASA's plant chamber got nickel into its plant food from bare metal; E-480 and E-501 use 276 MPa for the aluminium that E-503 takes at 241. I had also counted the list: 80 kinds of part, 47 with no material on record and 7 with a grade. I had not weighed or stressed anything.

## What I measure with
items.py: 80 kinds of part, with a quote from the record for every one that has a material today (the script checks each quote exists). inputs_E529.json: metals, plastics with NASA's own oxygen limits, 20 pipe services with pressure, speed, size and length. Pipe routes of E-527. All fixed before the run.

## Gates every material must pass
- **F1 fire.** A plastic in the cabin: NASA's maximum oxygen concentration at 56.5 kPa, read between NASA's own pressures (or at the next higher pressure if 56.5 lies below them), must be at least 37% (D-611). Rubber fails and may be used only buried in a metal groove. Metals pass.
- **F2 roots.** Wetted by plant food, condensate or recovered water: at most 1% [CL] of zinc, cadmium, nickel, chromium, copper, cobalt, silver, lead and aluminium together in the alloy; no rubber or soft PVC.
- **F3 oxygen.** Titanium never on pure oxygen, nor in air above 35 kPa of oxygen (NASA-STD-6016C MPR 67).
- **F4 silver.** Water that carries the habitat's silver: no titanium.
- **F5 heat.** Below each metal's limit; plain 316L never above 371 degC.
- **F6 water.** No aluminium in a water or glycol loop, no copper in any (it would meet steel and titanium and corrode, and copper harms the crops).
- **F7 sulfide.** Wet hydrogen sulfide: no copper, no nickel-copper alloy.

## Picking the pipe metal
For each service, of 316L, titanium grade 2, aluminium 6061-T6, copper, alloy 400 and alloy 230, those that pass the gates; then the wall; then the lightest. If the lightest saves under 20 kg over the base against 316L, 316L is taken, so that there are fewer kinds [CL].

**Wall:** the thinnest tube gauge that (a) holds four times the pressure plus surge without breaking, welded strength; (b) keeps outside over wall at most 120 [CL]; (c) full of water at Earth's gravity between clamps 1.0 m apart, stays under yield by 1.5, and sags so little that a drain keeps its fall (end slope at most a quarter of 1%). The outside sizes of E-527 stay, so nothing moves.

## Rules
- **R1.** Every one of the 80 has a material, a grade or standard, a form and a joint after the run, or, where a maker must choose, limits the maker has to meet. Pass: 80 of 80.
- **R2.** Every chosen material passes the gates that apply to it. Anything that fails is changed or marked as open, not explained away.
- **R3.** Strength: every pipe service has a wall that meets (a) to (c). Frame parts whose alloy is named here keep their earlier margins at the lower strength on record (241 MPa).
- **R4.** Mass: pipes and panels weighed again with the chosen metals; the register and base totals follow, up or down.
- **R5.** Every place where two parts of the record disagree on a material is listed and settled.
- Reported, no pass mark: how far clamps may stand apart where a person can push a pipe (685 N); how much a long main creeps against the aluminium floor; the foam a cold pipe needs so it does not drip.

**Controls.** C1: with E-527's walls and aluminium the script gives back E-527's 286 kg a room within 2%. C2: the gates allow what NASA chose for the station: titanium for waste water and cooling water, 316 steel for clean water. **Decoys that must be rejected:** copper for plant food, titanium for oxygen, PVDF pipe and polyethylene in the cabin.

## Guesses before the run
P1: titanium wins for plant food, condensate, waste and cooling water. P2: thin titanium is lighter than the thick aluminium of E-527. P3: all pipes together stay inside the old 2.67 to 3.55 t line. P4: titanium panels are lighter than polyethylene ones.

## Limits known now
Handbook strengths; no maker asked; many lengths and pressures are planning values [CL]. No leach test of titanium in our plant food, no flame test in our air. NASA's factors for pipes were read only in part, so the highest one is used everywhere. A materials engineer has not looked at this.
