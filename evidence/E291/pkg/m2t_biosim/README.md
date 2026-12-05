# m2t_biosim: Mars to Table food system model for BioSim

Python model of the Mars to Table food system (final P9 crop plan, 15 crew, 500-sol stay, startup A1), built to
the BioSim library (github.com/scottbell/biosim, checked against commit 9a45d55). Standard library only, plus
`lxml` if you want schema validation.

## What is in it

| File | Purpose |
|---|---|
| `config.py` | Writes a BioSim XML configuration: two environments at 56.5 kPa and 34% O2, power, water, air, food stores, a BiomassPS with 103 shelves (weekly planting cohorts of every crop), a FoodProcessor, and a 15-person crew. Validates against BioSim's `BiosimInitSchema.xsd`. |
| `client.py` | REST client for every documented BioSim endpoint used: start, tick, state, module, consumer and producer flow updates, malfunctions. |
| `scenarios.py` | The four REQ-015 stresses as data: power outage (1 to 21 days, and intermittent), water interruption (7 to 90 days), crew size change (+3, -3, +3 permanent), metabolic load (doubled EVAs, +10% energy, EVA campaign). |
| `surrogate.py` | Hourly Python surrogate with BioSim's own crop-stress rules (light and water death buffers from `Plant.java`), so the benchmarks run without a BioSim server. |
| `biosim_runner.py` | Runs a scenario on a live BioSim server: power outages as power-source producer changes (lighting shed first), water interruptions as consumer changes, crew and metabolic changes written into the configuration. |

## Crop mapping

BioSim has 9 crop types. Wheat, white potato, sweet potato, peanut, dry bean and lettuce map directly. Pepper runs
as TOMATO and kale as LETTUCE in BioSim [CL]. Oyster mushroom has no BioSim equivalent and is modeled only in the
surrogate.

## Run the benchmarks on the surrogate

```python
import json
from m2t_biosim import scenarios, surrogate
P = json.load(open("params.json"))
for s in scenarios.build(200):
    r = surrogate.FoodSystemModel(P, s, earth_initial_kcal=None).run()
    print(s["name"], round(r["grown_share"] * 100, 1))
```

## Run on a live BioSim server

1. Build and start BioSim as its README describes (`mvn clean package`, then `bin/start-biosim-server`, port 8009).
2. Then:

```python
import json
from m2t_biosim import client, scenarios, biosim_runner
P = json.load(open("params.json"))
c = client.BioSimClient("http://localhost:8009")
out = biosim_runner.run(c, P, scenarios.build(200)[4])   # B1_lights_off_14d
```

A full 513.75-day run is 12,330 ticks.

## Status

Schema validation and the REST contract are tested (E-050). A live BioSim run has not been made yet. Crop survival
in darkness follows BioSim's constants, which cite no plant data (open item OI-83).

Navigator's Log R&D, Mars to Table. [CL] marks choices that originated with Claude.
