**SUPERSEDED by E-231 (2026-12-02):** this run started from an old chain (E-157 instead of E-181) and charged the extra P10 power twice; corrected totals Moon 204.8 t, Mars 213.4 t.

# ~~E-230: P10 restatement~~ E-230: P10 restatement of the Moon and Mars mass totals (OI-270, step 1)

AI safety gate not passed; human review required (DR-25). 2026-12-02. Desk restatement, maturity 1.

**Plain-language summary.** The published system mass totals were still on the old crop plan. On the current plan (P10) the Moon base comes to about 205.8 t of launch-equivalent mass (ESM), up 4.8 t (2.4%) from 201.0 t. Mars comes to about 214.3 t, up 5.7 t (2.7%) from 208.6 t. The rise is the bigger growing area (+4.5%) and its extra lighting power. Both checks passed (PASS), and the change is under the 5% flag. This updates the totals only. A full line-by-line mass register is still the main job of OI-270.

**Preregistration.** prereg_E230.md and e230_run.py, hashed in FROZEN_HASHES_E230.txt before running. I estimated the Moon figure roughly by hand before freezing (about 205.7 t); this is disclosed in the prereg. Same chain as E-157. Three inputs change: the P10 base (E-213 option O1); the room lengthening (E-214, +0.33 t); and two scalings [CL], namely the old volume credit by growing area (×1.045) and power losses by design power (283.4 against 267.8 kW, ×1.059).

**Checks.** C1: with P9 inputs the chain gives 201.0 and 208.6 t, matching E-157 (pass). Decoy: E-213's 50%-grown option comes out below P9 (Moon 196.9, Mars 204.0 t) (pass).

| Line (t) | Moon P9 (E-157) | Moon P10 | Mars P10 |
|---|---|---|---|
| Base system, crops, crew time (E-213) | 117.12 | 121.94 | 132.21 |
| Pressure vessels over the old volume charge (DR-44, E-214) | 40.35 | 40.15 | 40.15 |
| Rack tier | 1.33 | 1.33 | 1.33 |
| Power hardware and losses (E-156) | 21.55 | 21.88 | 23.61 |
| Power-system charge removed (DR-61) | -20.73 | -20.73 | -23.73 |
| Reactor fleet as installed (DR-61) | 44.00 | 44.00 | 44.00 |
| Power-loss charge removed | -2.67 | -2.82 | -3.23 |
| **Total** | **201.0** | **205.8** | **214.3** |

**Verdict: PASS.**

**Outside the ESM boundary [CL].** DR-91's 30-day Earth food margin is food carried on each Moon crew flight, about 369 kg per flight (about 1.1 t over the three shifts). It is not system mass, so it is not in these totals. The manifests and the line-by-line roll-up carry it.

**Limits.**
- The power hardware is not re-sized for P10; only its losses are scaled. Without scaling the losses the Moon would be 205.6 t.
- The switchboard weights are stand-ins (E-156).
- The DR-44 volume credit scaling is an assumption [CL].
- Desk restatement only.

**Still open under OI-270.** A register listing every mass line with its boundary, source, maturity, uncertainty, owner and change links.
