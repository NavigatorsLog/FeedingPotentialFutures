# E-416: where the thermal-mass water sits (DR-145), and Christopher's three concerns about keeping it in a wall

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-17. Decision DR-145. Open items OI-534 (HOLD 167), OI-547 (new). Drawing Rev FN.

## Decision (DR-145)
Christopher, 2026-12-17 17:34: "P1 now, switching to P2 if the blanket test fails. But I have a feeling a jacket on the inner wall could be more appropriate. I started think about the foam lined tanks in f18-c. But I remember a huge issue with those fuel bladders was that the foam meant to keep the fuel tanks from exploding if shot degraded and began accumulating in the fuel samples from those ports. With that said, a water jacket in the walls would need serious thought. And how to replace those if necessary and whether that's something that can even be designed in. I also wonder if water jackets in the walls would absorb and collect radiation and if that would foul the water."

The Mars aerogel thickness was not answered, so it stays open under OI-534 at 50 mm.

## Plain-language summary
- **The foam lesson applies to both placements, not only the wall.** Anything put inside the water to baffle it, insulate it or stop it sloshing can break down and end up in the water, as Christopher saw with fuel-cell foam. Air Force records show that kind of fuel-cell foam was removed for periodic replacement. So the rule now is: no foam, sponge or fibre fill inside any thermal-mass water container. Every container gets a sample port and a drain, like the fuel sample ports he remembers, so shedding or growth is caught early.
- **Replacing a wall jacket can be designed in, but only as bolt-on panels.** A jacket built into the vessel as a double wall could never be replaced. A jacket made of separate panels fixed to the inner wall can be, provided each panel fits through the 0.56 m hatch. The same rule goes on the under-floor panels (P1) now.
- **Radiation will not foul the water in any way that matters.**
  - At the lunar surface dose rate measured by Chang'E-4, the whole 514-day stay splits only about 0.4 micrograms of hydrogen peroxide per litre out of the water (0.6 with a heavier-particle allowance, about 6 if a large solar storm added ten times the dose).
  - It also makes about 0.6 mL of hydrogen gas per room over the stay.
  - Both are far too small to matter. The water does not "collect" radiation; it stops it, and a little of the water is split as it does.
- **The real fouling risk is microbes.** Even the ISS's treated drinking water routinely grows bacteria past its own limit. That makes sampling, treatment and replaceable panels more important than anything radiation does.
- **A small bonus a wall jacket would bring:** about 1 cm of water over the wall, roughly 1 g/cm2 of extra shielding. That is a little help, not a shield.

## What changes in the design
| Requirement (both P1 and P2) | Why |
|---|---|
| No foam, sponge, fibre or other degradable fill inside TK-TM-Gn | Christopher's fuel-cell foam experience; foam needed periodic replacement (SRC-216) |
| Each panel has a sample port and a drain at its low point | Catch shedding and microbial growth early; lets a panel be emptied before removal |
| Each panel passes the 0.56 m hatch and is bolted, not welded or bonded, to the floor or wall | Replaceable in service; a built-in double wall could not be |
| Water treated for storage and sampled on a schedule (to be set with OI-535's treatment item) | Microbes, not radiation, are the fouling risk (SRC-217) |
| Liner and seal materials chosen for long water contact and radiation, with the material named before purchase | The foam lesson again: the container itself must not shed |

P2 stays the fallback if TP-33 misses the 2x target. If P2 is used, it is built from the same bolt-on panels.

## Numbers (calc_E416.py, inputs_E416.json)
| Quantity | Value |
|---|---|
| Dose over the stay at the lunar-surface rate (13.2 uGy/h measured in silicon, unshielded) | 0.163 Gy |
| Hydrogen peroxide made in the water (G = 0.71 per 100 eV) | 0.41 ug/L |
| With a heavier-particle bound (G = 1.0) | 0.57 ug/L |
| With 10x for solar storms | 5.7 ug/L |
| Hydrogen gas per room (G = 0.45) | 0.61 mL |
| Wall jacket thickness if P2 (3.1 to 3.6 m3 over 330.7 m2 of cylinder wall) | 9.4 to 10.9 mm, about 0.9 to 1.1 g/cm2 |

## Limits
- The dose is the surface rate, unshielded, so the real dose inside the vessel is lower and these figures are upper bounds.
- Peroxide breakdown over time is ignored, which also makes the figures high.
- Activation of the water (traces of radioactive atoms made by cosmic rays) was not worked out; it is listed under OI-547 as a check.
- Maturity 1.

## Follow-up
- **OI-547 (new):** thermal-mass tank construction:
  - no fill;
  - sample and drain ports;
  - hatch-sized bolted panels;
  - liner and seal material named;
  - storage treatment and sampling schedule;
  - an activation check.
- **OI-534:** placement decided (P1, P2 fallback); the Mars aerogel choice and TP-33 remain.

## Sources
- SRC-214 Zhang et al. 2020, Science Advances 6: eaaz1334, first measurements of the radiation dose on the lunar surface (Chang'E-4 LND): 13.2 +/- 1 uGy/h absorbed in silicon.
- SRC-215 Spinks and Woods, radiation chemical yields in neutral water (via PMC3031873, Table 1): H2O2 0.71, H2 0.45 per 100 eV.
- SRC-216 Lee, Tapscott, Zallen and Heyse, Effective Disposal of Fuel Cell Polyurethane Foam, DTIC ADA177565: foam is removed from fuel cells for periodic replacement.
- SRC-217 Yang et al. 2021, npj Biofilms and Microbiomes 7: ISS potable water bacteria have exceeded the 50 CFU/mL specification; many isolates are strong biofilm formers.
- E-401, E-139, DR-88, DR-90.
