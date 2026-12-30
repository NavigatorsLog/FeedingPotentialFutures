# Scope statement v1.2: what the Mars to Table food system covers, and what it does not

AI safety gate not yet passed; human review required (DR-25).

Written by Claude [CL] on 2026-12-05 from the existing records (E-304, OI-341). **v1.1, 2026-12-29: two lines about computer models corrected, after a blind reader found them out of date (packet P393). Nothing else changed.** **v1.2, 2026-12-30: two lines about making parts on site corrected, after E-533 and DR-220. Nothing else changed.** v1 and v1.1 are kept beside this file. It sets no new boundary: every line points to the drawing, decision or answer that already set it. Where this list and a drawing disagree, the drawing governs until this list is corrected.

## Plain-language summary

- **The food system:** the four growth modules, the commons (galley, dining, stores, mushroom room, residue loop), the spine that joins them, their power distribution, cooling and safety, the harvest robots, the menu, and the Earth twin.
- **The habitat provides:** its power plant and backup, air processing, cooling, water processing, CO2 storage, medical care, the safe haven, cargo and crew flights. The food system states what it needs from each, at the interface.
- ~~**This design does not use** parts made on site, or computer models that divide space into a mesh.~~ No critical part depends on being made on site; small broken parts may be made there (DR-220). The design uses no fluid dynamics or solid finite element programs. A few small models cut a wall, a floor or a layer of soil into pieces.
- **Nothing has been built or tested yet,** so questions about test runs, buying, building and drills will apply later.

## 1. What the food system covers

- Growing: four growth modules G1 to G4 with lights, air, water, nutrients, CO2 supply, controls and the safety layer (D-300, D-310, D-320, D-400, D-600).
- Commons C1: galley, dining, stores, mushroom room and residue loop (D-500, D-501, D-510, D-511, D-512).
- Spine joining the modules, the commons and the habitat, with its air, safety devices and escape routes (D-400, D-700).
- Power distribution from the base bus to food-system loads, the essential buses and load shedding (D-200, D-205, D-210).
- Cooling loops inside the food system, including the emergency loop and radiator that work without the habitat (D-330, D-331).
- Harvest robots and their safety (D-410, D-411, D-412, D-413, D-415).
- Menu, nutrition and recipes (E-046, DR-06).
- Sites: Moon south pole, Mars mid-latitudes and the Earth twin near Fresno, with the Earth twin's test timelines (D-201, D-203, D-202, DR-90).
- Safety requirements, alarm and trip set points, fire, pressure and explosion protection for the food system's own volumes (D-610, D-611, D-612, D-620).

## 2. Outside the food system: provided by others

- Habitat systems: power plant, backup source, CO2 storage, air processing (ECLSS, including O2 removal), cooling loop and water processor, tagged -HAB (D-001, D-100). The food system's needs from them are interface requirements IR-01 to IR-14 on D-610, with phase 1 values in IR-P1 and IR-P2.
- The habitat's safe haven and storm shelter, and the second connector into a separate habitat volume (IR-02, IR-05).
- Medical care, medical equipment, medical supplies, patient isolation and medical waste (D-100; Q-2372, Q-2373, Q-2374, Q-2376, Q-2377, Q-2490, Q-2491).
- Nutrient salt and acid cargo per crew rotation (IR-14).
- Crew and food flights, including the extra food flight when needed, and the launch vehicles (DR-52, E-198, Q-0360).
- Crew radiation dose during the Mars transit (OI-42).

## 3. Outside the food system: not used by this design

- ~~Making parts on site: spares are carried instead (E-066; Q-2626, Q-2627).~~ Making parts on site is now inside the scope for small parts only: spares come first, then a small closed mill and later a metal printer (DR-220, E-533). No critical part may depend on being made on site. Casting inside the rooms and plastic printing are not used.
- High-fidelity simulation (fluid dynamics, solid finite element): none is used. ~~No model in the project uses a spatial mesh.~~ Since 28 December 2026 a few small models that run in seconds do use a grid: soil in slices (E-491 to E-497, E-500, E-506 to E-508), waves round a shell (E-499), and beams in pieces (E-498, E-503). Four of them (E-491, E-499, E-503, E-507) were run on finer grids in E-509 (Q-0446, Q-1338).

## 4. Not yet: applies once hardware exists

- Nothing has been built, bought or tested, and no drill has been run. Questions about test runs, measurements, procurement, manufacturing, calibration to data and crew drills apply once hardware exists. Until then, human review of the design comes first (DR-25; drill DV-162 designed, not run).
