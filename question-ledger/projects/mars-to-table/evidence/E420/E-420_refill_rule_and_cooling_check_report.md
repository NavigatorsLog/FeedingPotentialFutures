# E-420: heater gas-bank refill rule (on D-612) and the cooling check for 75 mm

AI safety gate not yet passed; human review required (DR-25).

Date 2026-12-18. Decision DR-150. Drawing Rev FP (D-612). Open item OI-548.

## Decision (DR-150)
Christopher, 2026-12-18 10:51: "Add the refill rule but also check whether the cooling loops could take the extra heat that 75 mm would hold in"

## Plain-language summary
- **The refill rule is now on the operating-rules sheet (D-612), next to the night entry rule:**
  - when a heater's changeover shows "reserve in use", the empty bank is refilled within the same sol;
  - every bank gauge is read and logged once a sol;
  - any bank below its refill mark is refilled that sol.

  This is what keeps "both banks empty" from happening, which E-418 found would bring the 75 mm question back.
- **The cooling loops can take it, and the reason is simple.** When the loops and radiators were sized, every watt going into a growth room was assumed to come out through the coolant. Nothing was credited to heat leaking out through the shell. So thicker insulation adds nothing to the load they were designed for. It only brings the real load a little closer to the designed load, never past it.
- **A correction to my own E-418 report.** E-418 said the cooling margin "has not been checked". It had been settled by how the loops were sized. That line is struck through in E-418 and corrected here.
- **Honesty note:** I found the sizing basis before writing any pass rule. So this is a check of the record, not a preregistered test.

## Check
| Item | Value | Source |
|---|---|---|
| Loop sizing basis | heat to coolant = module electrical input, with no credit for heat lost through the shell (stated as an upper bound) | D-320, E-062, E-049 |
| Control: G4 exchanger duty, 1.2 x half of 120.4 kW | 72.2 kW, matches E-366 | E-366 |
| Habitat loop at peak (every light on) | 329.3 kW, also with no shell credit | E-366 |
| Design duty added by 75 mm | 0 kW | this check |
| Real load rise while lit, at most | 3.67 kW per room, still inside the design duty | E-418 |
| Verdict | **CAN TAKE** | |

## Limits
- The real load moves closer to the design load, so the design load's own margin (1.2x on the exchanger) is no longer partly backed by unused shell loss. The loops are no smaller than designed; there is just less hidden slack.
- The night or dark heat balance, where 75 mm would cut heating need, was not worked out here.
- Maturity 1.

## Follow-up
OI-548: the cooling check is closed. TP-34 (timed suited repairs) is what remains to settle 50 mm against 75 mm.
