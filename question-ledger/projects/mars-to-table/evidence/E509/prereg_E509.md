# E-509: do the answers move when the grids get finer?
Written 2026-12-29 08:12 PT, before any result. AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices.

**Why.** A blind reader found that our scope statement still says that no model divides anything into a grid. Since 28 December four decision models do: soil slices (E-491), waves round a shell (E-499), beam pieces (E-503), and slices with time steps (E-506, E-507). Each compared two grids. Nobody has shown that the answers settle, or how big the error is, and one rule passes by only 0.1 h.

**What is done.** Each model is run on at least four grids, each twice as fine as the last, with one inside and two beyond the grid used, on the figure its own rule judges:
1. E-491, Mars, 50 mm, hard corner: hours. Soil slices 10, 20, 40 (used), 80, 160.
2. E-499, Mars, 6 m bed, one real load: movement and stress. Waves 20/5, 40/9, 80/18 (used), 160/36, 320/72.
3. E-503, picked beam, arrival: beam stress, ring stress. Ring pieces 120, 240 (used), 480, 960.
4. E-507, picked floor half blocked, G2: Mars before its soil and Moon with soil, hours to 5 degC unrounded. Time step 240, 120, 60 (used), 30, 15 s; soil slices 10, 20, 40 (used), 80 at 60 s.

**Rules.** Settles: each halving moves the answer less than the one before it, or by less than 0.1%. Good enough: from the grid used to the finest at most 1% for hours and 3% for stress and movement. **And no pass may turn into a fail**: the finest grid's figure must be on the same side of its rule. The error is quoted as the difference from the finest grid.
**Control:** the used grid must give back the published figure. **Decoy:** the coarsest E-491 grid cut to 2 slices must miss by more than 1%.
