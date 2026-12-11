# E-388 preregistration: Rev FE, itemized survival load on D-201, D-202 and D-210 (OI-522)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-11. Work direction: "Proceed" (14:11) in reply to "Do you want me to redraw those three drawings now?" Recorded as a work direction, not a DR (OI-509).

## What changes
- D-201 (Moon power) table row "Survival load, lights off (kW)": "32 to 43" (C-253) becomes "35 to 43" (E-386: Moon low 34.9, worst 43.3).
- D-202 (Earth twin power) same row: becomes "not itemized", source OI-523 [CL]. E-386 itemized Mars and Moon only; carrying a Mars or Moon number onto the Earth sheet would state a value nobody computed. OI-523 opens to itemize the Earth twin.
- D-210 rating-basis note: "32 to 43 kW (C-253), at most about 270 A" becomes "35 to 48 kW on Mars and the Moon (E-386; Earth twin not itemized, OI-523), at most about 300 A" (47.7 kW / 160 V = 298 A).
- Revision history entry FE. Checker value registry gains the E-386 values 34.9, 35.2, 43.3, 47.7 and 298.1 (src E-386).

## Pass rules (fixed before the build)
1. Control rebuild of draw_fd.py equals published Rev FD (cmp_manifests: no differences).
2. Rev FE manifest differs from FD only on D-201, D-202, D-210 and the revision-history and title-block revision fields; any other change fails.
3. Checker check_e331d: D1 to D20 all 0.
4. No text "32 to 43" remains on any sheet.
5. Every answer that carry_forward reports not carried is re-recorded and passes a two-reviewer blind review (P297) with the decoy caught; any reviewer disagreement goes to the reopen queue and is reported.
Outcome is reported whichever way it lands.
