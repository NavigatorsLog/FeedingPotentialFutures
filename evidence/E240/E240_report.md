# E-240 report: mass restatement fixing the OI-308 bookkeeping slips

AI safety gate not passed; human review required (DR-25). Desk restatement by Claude [CL], 2026-12-03. Maturity 1.

## Plain-language summary

The six small bookkeeping slips found by the independent analysts (OI-308) are now fixed in a restatement. Taken together they add 0.2 to 0.5 t. The restated mass range, which replaces the published one, is **Moon 207.1 to 208.7 t** and **Mars 215.8 to 217.4 t** (was 206.8 to 208.8 t and 215.5 to 217.5 t). It also takes in the open, vented drain tanks (DR-92) and the catalogue weights (E-238). One slip can only be bracketed: 1.65 kW of commons load may or may not already be charged elsewhere, so it is carried as 0 to 0.13 t.

## Corrections (Moon / Mars, t)

| # | Slip | Correction |
|---|---|---|
| 1 | DR-44 removed more room-volume charge (1,270 m3) than the base held (1,226 m3) | +0.41 / +0.41 |
| 2 | DR-61 removed the power charge on 4.92 kW of commons load; the galley's 3.27 kW was charged in the kitchen line, the other 1.65 kW may not have been charged anywhere | 0 to +0.13 / 0 to +0.14 |
| 3 | Fan power charged per kW after the fixed reactor fleet replaced power charges | -0.05 / -0.06 |
| 4 | E-233's per-kW power charges on the ethylene filters, mill purge and dryer | -0.01 to -0.14 / -0.01 to -0.16 |
| 5 | P10 power-share removal scaled the commons part with the crops | +0.02 / +0.03 |
| 6 | "Habitat and thermal losses" line renamed "heat rejection on losses" | 0 |

## How it was kept honest

- Every correction and its source were written in the preregistration and hashed with the script before running (FROZEN_HASHES_E240.txt). Disclosed: I had estimated the rough size of the net correction while scoping.
- Rule set in advance: fixing known errors is applied whatever the size; the 0.5 t threshold is only for new estimates.
- C1: with every correction set to zero the script reproduces E-239's working range (206.73 to 208.37 t Moon; 215.42 to 217.08 t Mars). Pass.
- C2 decoy: applying correction 1 with the wrong sign moves the range down 0.82 t, as it should. Pass.

## Result

| | Low | High |
|---|---|---|
| Moon (t) | 207.10 | 208.74 |
| Mars (t) | 215.79 | 217.44 |

Verdict: **PASS**. OI-308 is closed except item 2, which stays open as a range until the embedded power in the automation and biomass-loop lines is traced.

## Limits

- Desk values on E-233, E-238 and E-239 brackets; spares still on Rev P (open under OI-270).
- Item 2 is a range, not a fix.
