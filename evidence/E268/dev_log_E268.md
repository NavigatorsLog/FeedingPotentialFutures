# E-268 development log

- Dev 1: Injector moving GH_Condensate_Store (dirty) to Grey_Water_Store read 1.13 L/h in and produced 0 out: BioSim ResourceMover moves each resource into the same type only (ResourceMover.java lines 184 to 191). Abandoned.
- Dehumidifier output stores are typed (DirtyWaterProducerDefinition takes DirtyWaterStore), so it cannot write to grey directly.
- Dev 2: GH_Condensate_Treatment as a WaterRS on its own 36,150 W allowance: 10 days, 2.83 L/h in and out, condensate store 2.8 L, design main power untouched.
- Runner adapted from run_e267.py; not run before freezing.
