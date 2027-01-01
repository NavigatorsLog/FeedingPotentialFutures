# E-553, amendment 2 (2026-12-31 14:58 PT) [CL], before any layout
AI safety gate not yet passed; human review required (DR-25).

**The set of amendment 1 failed G3** (final.json): with its true length of 0.753 m, cooler 12 at x = 8.00 comes within 0.28 m of switchboard ESB-01. It moves to x = 8.05. final_E553.py is run again with that place only.

**True sizes.** The 3D model drew every cooler as 0.70 x 0.30 x 0.24 m. The maker's units are 0.22 x 0.43 m in section and 0.57 (D15) or 0.753 m long (D24, SRC-507), to be hung lying or standing. From here on they have those sizes. Nine lie flat under the ceiling, lower edge 2.03 m above the deck. On the side of the rooms G1 and G3 a D24 finds no flat place, so 02, 03 and 12 stand, lower edge 1.75 m, and get a yellow edge.

**Drains without slope.** Option B said: pans, drains, a small tank and pump in each piece, one line back. Under the deck there is about 0.25 m of height. On the Moon a 0.1 m plug of water in a 16 mm tube needs a fall of about 5 cm a metre before it moves, so a drain of 4 m or more has no room between the pipes. Instead each cooler gets a small lifting pump in its pan (SRC-508: 0.25 kg, 16 W while it runs, 12 L an hour, lifts 10 m on Earth) and pushes the water down one 12.7 mm line, CD-SP-01, into the waste water line WW-SP-01. A check valve stands at each branch and at the joint. Pump and level switch replace the three tanks.

**Rules for the layout** (judge553.py): every rule of E-544 as in E-550 (10 mm between things, 20 mm to a door, a clear way of 0.711 m with 2.03 m headroom, hands on valves, speeds); all twelve coolers in their piece, each with a pipe there and back and a drain that reaches CD-SP-01; CD-SP-01 reaches WW-SP-01; G3 with true sizes; each corridor piece has one air outlet on A-SP-01 and one inlet on A-SP-02. **Control:** the layout of E-550 must fail. **Planted faults:** a drain left out, a cooler over ESB-02, a drain that stops short of the line.

**Weight and power** are worked out again with what is really drawn.
