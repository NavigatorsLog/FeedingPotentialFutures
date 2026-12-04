# BioSim model and end-to-end tests: plan v1

AI safety gate not passed; human review required (DR-25). Written by Claude [CL], 2026-12-03, after E-257 (readiness gate), E-258 and DR-93. Christopher: "it would make sense to rerun/run end to end tests, models, simulations etc anyways... meeting the deliverables is a requirement."

## Where things stand

- **What the rules ask for (deliverable D6):** "a functional Python-based model of their proposed solution components" compatible with BioSim (github.com/scottbell/biosim). It must be testable under different crew sizes, power, resource limits and off-nominal conditions.
- **What exists:** m2t_biosim v0.1.2, built for the P9 crop plan with plant-on-arrival start-up (E-051). It has 18 scenario configurations. Run 3 in Christopher's Colab ran all five tested scenarios the full 513.75 days, but the model failed:
  - the crops never grew (no CO2 reached them: the air loop between crew and crops was not connected);
  - the crew stopped eating on day 15, after about 232 kg of Earth food;
  - potable water ran out on day 80;
  - every crewmember died.

  So the food system has never actually run in BioSim.
- **What has changed since:**
  - the crop plan is now P10 (DR-87);
  - start-up is now pre-planting (DR-93);
  - the drawings are at Rev EA.

## Steps

Each step is its own preregistered experiment, with a known-answer control and a decoy, reported either way.

1. **Run BioSim here.** Build the pinned BioSim commit (9a45d55) in this workspace, if Java 21 and Maven install. Then rerun v0.1.2's nominal case.
   - Known answer: it must reproduce E-051's failure (crops at zero, eating stops on day 15).
   - Fallback: if it cannot build here, use Christopher's Colab as in E-051.
2. **Make the base case live.**
   - Connect the air loop: crew CO2 to the crops, crop O2 back to the crew.
   - Size the starting food and water stores.
   - Pass: the 15 crew live the full stay, and the crops grow and are eaten.
   - Decoy: a copy with the lights off all stay must show the crops failing and the stores running down.
3. **Update to the current design.** Move to the P10 crops and the pre-planted start. Then compare BioSim's whole-stay grown share with E-258's 52.5%, a second, independent model of the same number.
   - The agreement tolerance is fixed before running.
   - If they disagree, both models are reported and the cause is traced.
4. **The scenarios the rules name:** crew size up and down, power interruptions, water restrictions, metabolic and EVA load, and failure of the pre-planting precursor (falling back to plant on arrival).
   - Each scenario gets a pass rule written in advance, for example the crew stays fed and alive and reserves stay above a stated floor.
5. **Package for submission.** A clean Python package with instructions, scenario files, frozen results and a one-page method note.

## Other end-to-end checks the gate needs (no BioSim)

| Check | Gate item | What it settles |
|---|---|---|
| Crew hours on P10 against 9 hours per sol for the two food specialists | T8, S05 | The crew-time limit |
| Power totals reconciled with stated boundaries (317, 337, 283.4 kW) | T4 | One power number |
| One closed carbon account on P10 | S11, OI-297 | Circular resources |
| Crop harvest schedule against the menu's ingredient use by day | S18 | Food arrives when the menu needs it |
| Precursor needs for 90 to 132 unattended days | OI-328 | Whether pre-planting is credible |

## Cost

Steps 1 to 4 are desk and compute work by Claude, with no reviewer agents. Blind review comes only when ledger answers change. Steps are paced to Christopher's monthly budget, one or two per session.
