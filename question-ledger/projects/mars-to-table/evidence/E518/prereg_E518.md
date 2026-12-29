# E-518: the air valve beside each hatch, body, guard and size (OI-609). Preregistration

2026-12-29. Hand calculations, no hardware. AI safety gate not yet passed; human review required (DR-25). Choices are Claude's [CL].

**Why.** D-404 gives only "valve, bore 0.25". Christopher saw the walkthrough's bare disc flip like a puck. A disc that size needs a pipe to turn in, a guard so no hand gets in, and something that shows open or shut. Each of those also slows the air.

**What I measure with.** E-480's own flow and leak model, unchanged: its orifice formula, its 100 mm hole, its cabin pressure. Its discharge factor of 0.6 is replaced by one worked out from the parts: entry 0.5 to 0.8, exit 1.0, open disc and shaft 0.2 to 0.5, wall friction 0.03, and each wire guard by Idelchik's screen formula k = 1.3(1 - f) + (1/f - 1)^2, f the open share. The guard's hole size against its distance from the moving disc comes from ISO 13857 (square holes, people of 14 and over).

**Fair comparison.** E-480's bare 0.25 m opening at 0.6. The control must give E-480's 0.93 kPa again. The decoy is the same valve with a guard of 6 mm holes in 3 mm wire: it must fail V1.

**Rules, written before any number**
- **V1, air:** with pipe, disc and both guards, at the worst end of every range, the pressure left on the door in the 100 mm leak is no more than E-480's 0.93 kPa. The bore is the smallest 5 mm step that does it.
- **V2, hands:** at every angle the disc's edge stays at least the ISO 13857 distance behind both guards.
- **V3, room:** the valve and its guards clear the gauge, the door, the lever's swing, the bolts and the neck wall by at least 25 mm.
- **V4, effort:** turning the valve takes no more than half of what the lever has left in its first 60 degrees after the bolts. If E-480 does not give the bolts' share, I report the most the valve may take, as a number for whoever builds it.
- **V5, suction:** I report the pull on a flat hand (0.008 m2) held on the guard at the moment the valve opens, for a room at 1, 5, 20 and 56.5 kPa below the corridor. Limit: 110 N, about what one hand can pull away. Where it is passed, the sheet must say so and the guard must stand off so a hand cannot seal it.
