# E-533 preregistration: which joints should come apart by hand, and which parts can be made on the base

AI safety gate not yet passed; human review required (DR-25). Written 2026-12-30 before any run. Inputs: inputs_E533.json (every number with its source). [CL] marks Claude's own choices.

## Why
Christopher, 2026-12-30, 08:45: almost all power cables, pipes, lines and fittings will need to be quick disconnects; some sort of 3D printing will be at all of these bases for quick repair and replacement; and the types depend on use, material tolerances, sizes and locations at the very least. 08:50: parts might also be cast, but he does not know how dangerous or reliable that would be.

Both ideas are tested here, not assumed.

## Part A. Joints
**Instrument.** The list of 26 places where a pipe or duct can come apart and 11 where a cable can, with size, flow, pressure, fluid, how many, and how often each is opened in one Mars stay (E-066's failure and service counts). Fourteen kinds of joint. All frozen in the inputs file.

A kind may be used at a place only if it passes every gate:

- **G1 By hand.** If one of the joints is opened at least once a stay, or must be back within 6 h, it opens without a tool.
- **G2 Spill.** What reaches the room at one opening stays under the limit for that fluid. A joint with valves both sides and a drain point counts as drained into a bag.
- **G3 Flow.** The extra pressure loss of the joints in one line stays under the limit for that line.
- **G4 Material.** What the joint puts in the fluid obeys E-529: plant food, condensate and acid touch only titanium, PTFE or PVDF; silver water stays in steel or PTFE; no rubber near pure oxygen or outside; rubber inside only when buried in metal.
- **G5 Size.** The kind is made in that size.
- **G6 Power.** Contacts carry 1.25 times the load after the thin-air factor. No cable is joined or parted live: the breaker or a last-to-join, first-to-part contact cuts it first. Above the biggest contact, bolted lugs.
- **G7 Room for a hand.** Measured in the pipe route list of the growth rooms (Rev GF): a clamp needs 20 mm of air all round the pipe, and 80 mm more on one side a quarter turn wide for the wing nut and fingers.

**Choice.** Of the kinds that pass: least crew time a stay; kinds within 0.25 crew h count as equal; then fewer seals between the fluid and the room; then less mass. For places that are never opened in service, welds are allowed and win on seals, except where the pieces have to be joined on the base, because pipes are cut and welded on Earth only (E-529).

**No wrong joining.** In each place, any two different fluids must differ in size or in key. The keys are given out by the script; the rule passes if no two different fluids in one place can be joined.

**Three whole-base plans are compared** on seals, mass, crew hours and litres spilled: (Q) a quick disconnect wherever one is made in the size; (R) the choice above; (T) tools: wrench joints and bolted lugs everywhere, no extra valves.

**His claim, as a number.** "Almost all" is taken as at least 90% of the joints that are opened in service, weighted by how often [CL]. Counted three ways: opens by hand; is a true quick disconnect (shuts itself or plugs in); is a true quick disconnect counted by number of joints instead of by openings.

**Controls that must fail:** a 1 in dry-break on the 102 mm plant food pump line (G3 or G5); a catalogue steel dry-break on plant food (G4); plugs on the 403 A feeder (G6); every joint in one size and key (wrong joining). **Control that must pass:** a hand clamp in open space (G7).

## Part B. Replacement parts
**Instrument.** 24 kinds of small part that are in no spares list, with number, mass, longest side, chance of breaking, material, duty and how long each can wait; and E-066's spares by group with the share that could be made from metal stock. Six ways: fly a spare; print steel (a machine like ESA's); print steel in a bigger box; print plastic; machine from bar and plate; cast aluminium.

A way may be used for a part only if it passes every gate:

- **H1 Danger.** No more than 5 g of molten metal in the open cabin; more only in a sealed box of inert gas. No titanium chips or metal powder inside.
- **H2 Fire.** The part stops burning at 37% oxygen (D-611).
- **H3 Duty.** No printed fasteners, and nothing printed that holds a person or a door; no casting whose failure could hurt someone; a casting counts for half its strength.
- **H4 Fits** the machine's box.
- **H5 Material** suits the duty (plant food touches titanium, PTFE or PVDF only).
- **H6 In time.** If making it takes longer than the part can wait, a finished spare lies on the shelf and the machine refills the shelf.

**Mass.** Flown spares per kind for a 99.9% chance of enough (Poisson), against stock for all kinds that a way can make, pooled, for the same chance, plus the machine. Run for one stay and for seven, with the chances of breaking also ten times lower and ten times higher. The bigger spares of E-066 are treated apart: kilograms a stay that could be made here.

**His claim, as a number.** Making parts on the base pays in mass if machine plus stock weighs less than the flown spares it replaces, for one stay and for seven.

**Controls:** the 28% saving in Owens and de Weck's table is recomputed from their totals; a printed plastic clip, a cast handrail bracket and a titanium part machined in the cabin must all be refused.

## Predictions, before running
- P1. By openings, at least 90% of the joints open by hand under plan R.
- P2. True quick disconnects are under half of all joints by number under plan R.
- P3. Plan Q fails at least three gates somewhere.
- P4. Some plant food pipes run where no hand clamp fits.
- P5. Printing steel does not pay in mass in one stay, and does over seven only if parts break more often than guessed.
- P6. Casting is refused inside the rooms for every part.
- P7. Under 10% of E-066's spares mass could be made on the base.

All are reported whichever way they come out. Desk study, one look: maturity 1 at most.
