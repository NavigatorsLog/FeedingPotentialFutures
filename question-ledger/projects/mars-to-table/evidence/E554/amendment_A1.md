# E-554, amendment A1 (after the first run, before the second)

AI safety gate not yet passed; human review required (DR-25). [CL]

**First run (results_E554_first.json): nothing passes.** The control and both decoys behave. W0, W1 and W2 fail on where things are (door, holes, reach). W3 fails only on three sizes under rule 8, each by a little. No limit is changed. The parts are:

1. **Water joint, 5.62 kPa against 5.** The converter station stands outside, so its 17 kW never pass this door: 345 kW, not 362. The joint is no longer the cam-type dry disconnect. It is a lever coupling with a full-bore ball valve on each side (loss factor 0.5 [CL], against 3). It spills what stands between the two valves, about 1 L. Outside there is no floor to wet.
2. **Cables, 75.5 degC against 75.** The power leg grows from 0.50 x 0.35 to 0.60 x 0.45 m.
3. **Air through the adapter, 140 Pa against 100.** Its four lines get rounded mouths (loss factor 1.4 [CL]: 0.1 in, 1.0 out, 0.3 for the joint; it was 2.5).

The same parts go to W1 and W2, so the comparison stays fair.
