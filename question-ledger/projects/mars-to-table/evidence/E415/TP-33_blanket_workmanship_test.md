# TP-33: how much worse than the lab is a blanket fitted the way the Moon base would fit it?

AI safety gate not yet passed; human review required (DR-25). Written under DR-144 for OI-534 (HOLD 167). Frozen before any test hardware exists; hash in FROZEN_E415.txt. [CL] marks Claude's choices.

## Plain-language summary
- The Moon growth rooms are wrapped in a multilayer insulation blanket. In the lab such a blanket leaks about 0.5 W/m2 (E-068). Blankets fitted on real hardware leak more, through seams, fixings and penetrations. The design assumes 3 times the lab leak (E-068).
- E-401 found that a better-fitted blanket, at 2 times the lab leak, changes a lot:
  - an unpowered Moon room holds 158 to 180 h instead of 105 to 120 h;
  - 6.4 t of the thermal-mass water becomes usable reserve instead of 0.87 t;
  - the under-floor water placement (P1) works on the Moon.
- "2 times" is a target with no test behind it. This procedure is that test: the same blanket is measured laid as in the lab and fitted as the base would fit it, on the same instrument, and the ratio is reported.

## What is measured (the instrument)
- **Heat leak through a blanket test section,** measured by liquid-nitrogen boil-off calorimetry. The heat leak is the measured boil-off rate times the heat of vaporization, over the test-section area, in the way ASTM C1774 describes.
- **Boundary temperatures:** the same for every run, recorded with the result: cold boundary at liquid-nitrogen temperature, warm boundary held at 293 K [CL].
- **Why a ratio:** the result is installed leak divided by lab leak, measured on the same calorimeter with the same boundaries. Absolute values depend on the temperatures and the instrument; the ratio is what the design uses (E-401's factor).

## Test articles
- **Lab reference (L):** the design blanket (30 shields, SRC-193 basis [CL]) laid as one continuous wrap with no seams or penetrations, by the method the calorimeter's maker specifies.
- **Installed sections (I):** the same blanket fitted to a representative piece of the room's outer wall [CL]:
  - the D-400 curvature;
  - the seams, fixings and penetrations a section of that size carries, taken from a seam and penetration count made on the D-400 drawings before the test (a gate: if no drawing gives the count, the count is fixed by Christopher before any fitting);
  - fitted by people using the written fitting procedure only, not by the blanket's maker.
- **Independent unit:** one complete fitting. At least 3 fittings by at least 2 different fitters [CL], each measured once after a stable boil-off is reached.

## Fair comparison and checks
- **C1 repeatability:** the lab reference is measured at the start and at the end of the campaign. The two results must agree within 10% [CL]; if not, the campaign is void and the calorimeter is checked.
- **D1 decoy (a known extra leak):** one installed section is measured a second time with one added strut penetration of the type in SRC-193. The test director fits it out of the fitter's sight. Its leak must rise by 0.3 W or more (SRC-193 found about 0.54 W for its strut [CL lower bound]). If the rise is not seen, the instrument cannot see penetrations, and the result is NOT SHOWN.
- **Blind reading:** whoever works out the leak from the boil-off log does not know which run is the reference, an installed section or the decoy. The director keeps the key.

## Decision rule (fixed now)
For each installed fitting, ratio = installed leak / mean of the two lab-reference leaks. The result is the mean ratio with a one-sided 90% upper bound (t on the fittings) [CL].

| Verdict | Rule | What it means |
|---|---|---|
| **2x TARGET MET** | upper bound at or below 2.0 | E-401's better-blanket case stands: 158 to 180 h on the Moon, 6.4 t usable reserve, under-floor placement P1 couples |
| **3x BASIS CONFIRMED** | mean between 2.0 and 3.0 and upper bound at or below 3.0 | The design stays at 3x: 105 to 120 h, 0.87 t reserve; P1 does not couple on the Moon |
| **WORSE THAN BASIS** | mean above 3.0 | The 100-hour Moon hold is not met at the present water; reopens OI-530 |
| **NOT SHOWN** | anything else, or D1 fails | 2 more fittings once, then the rule is applied to all |

- Reported whichever way it lands, with every run's boil-off log.
- **Maturity:** one campaign gives maturity 2. The ratio may be used as a design value only after a second campaign with a different blanket lot and different fitters gives the same verdict.

## Equipment (quantities only)
| Item | Quantity | Options |
|---|---|---|
| Boil-off calorimeter for blanket test sections | 1 | **Option A:** a cylindrical boil-off calorimeter of the kind used for ASTM C1774 tests, built or bought. **Option B:** a partner cryogenic test laboratory that already runs such tests. B needs outreach, which is on hold (DR-108), so it needs Christopher's permission first. |
| Representative wall sections | 3 (plus 2 if NOT SHOWN) | Size set by the calorimeter's test section [CL] |
| Blanket material | enough for 1 reference and 5 fittings, plus 20% | One lot for campaign 1, another for campaign 2 |
| Decoy strut penetration | 1 | SRC-193 type |
| Liquid nitrogen | per the calorimeter maker's figure for 7 to 9 runs to stable boil-off | |
| Boil-off flow meter and data logger | 1 each | Flow meter calibrated before and after the campaign |

## What it does not cover
- Lunar dust, meteoroid strikes, launch vibration and years of ageing on the blanket.
- The real night-sky sink temperature. The ratio is assumed to carry over to it, which is stated as an assumption whatever the verdict.
