# E-368 preregistration: emergency heat sink TCS-EM on the bigger crop plan (OI-508, D-330), under DR-116

AI safety gate not yet passed; human review required (DR-25). Frozen and hashed before the run. Claude's choices marked [CL].

## Plain-language summary
D-330 sizes the emergency cooling loop from the heat each room still makes after it sheds load, plus the commons load. Both come from the earlier crop plan, and the sheet doesn't say so (OI-508). Christopher's DR-116 says drawings are redone when results require it. So I re-run the sizing (E-173, unchanged) with those two inputs on the bigger plan, and redraw D-330 and any other sheet whose values the run changes.

## Instrument (fixed now)
- **Script:** E173/e173_run.py and its E-172 re-run folder, unchanged (hash checked), run in a sandbox copy with the same relative paths.
- **Inputs replaced:** in E-136's inputs (read by E-173), only the two terms that make up the TCS-EM survival heat:
  - nonlight_residual_shed_kW = the sum of E-340's e062_out_P10 partB resid_shed_kW;
  - commons_kW = E-340 R3 commons_kW.

  Nothing else changes. E-064's basis (47.48 kW) stays as the reference for E-173's frozen growth gate (resize when the heat is 2% or more above the E-064 basis).
- **Not used:** E-173's load-shed tiers also read E-136, whose other inputs stay on the earlier plan. Those outputs are not used here and are not drawn from this run [CL].
- **Control:** the sandbox run with the original E-136 inputs must reproduce E173/results_E173.json exactly.

## Decision rule
- **D-330:** redrawn from the new results, with the residual heat per room and the commons load also on the bigger plan (E-340), and the source notes updated.
- **Any other sheet** that draws a value from E-173's results is redrawn if that value changes (DR-116).
- **Pump, exchanger and pipe selections:** if any changes, it is reported and the sheets showing it are redrawn.
- **The usual checks:**
  - a Rev ET rebuild reproduces the published sheets;
  - only sheets that draw from these values change;
  - D1 to D20 pass;
  - changed answers go to blind review;
  - deep sheet check on each redrawn sheet (runbook v4).

## Predictions (frozen)
1. TCS-EM heat rises from 50.35 to about 50.44 kW (+0.2%).
2. Radiator area and mass change by less than 1%.
3. No pump, exchanger or pipe selection changes.
4. The 14-sol duty and the 30 degC room limit are unchanged.

## Amendment A1 (after a void first run, before any corrected run; disclosed)
The frozen instrument replaced the wrong inputs. E-173 builds the TCS-EM heat from its own input survival_base_kW (47.48 kW, "E-064 sizing load", the earlier plan's residual after shedding plus the commons), plus spine heat, pumps and fans. The two E-136 terms I replaced feed only E-173's load-shed tiers. So the first run could not change the heat, and it did not (50.35 kW). It is void as a test. Its output carries no information about the corrected run, because nothing it measures depends on the replaced inputs.

**Corrected instrument:**
- In E-173's inputs, only survival_base_kW changes, to the bigger plan's residual after shedding plus the commons: the sum of E-340 partB resid_shed_kW plus E-340 R3 commons_kW, rounded to 0.01 kW as E-173's input was.
- E-136's inputs go back to the originals.
- E-064's basis (47.48 kW) stays as the reference for E-173's frozen 2% growth gate.

Decision rule, predictions and control are unchanged. The first-run files are kept, labelled void.
