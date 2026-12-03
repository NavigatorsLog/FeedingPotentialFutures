You are an independent analyst. Task: split the mass line M-01 of the Mars to Table food system (the last P9-crop total, Moon 201.173 t and Mars 209.073 t equivalent system mass) into subsystems, working only from original records. AI safety gate not passed; human review required (DR-25).

Records you may use (all under /home/claude/m2t_research/ unless noted):
- E046/E046_partA_results.json and E046/e046_partA.py, E045/, E034/ (the base formula e034_run.py and its frozen inputs: BVAD factors, 70.2 kg/m2 growth mass, LED kg/kW, unshielded volume 9.16 kg/m3). /tmp/m2tc may not exist; if you need the base split into parts (growth_hw, kitchen_stores_hw, automation, biomass_loop, o2_backup, spares, fertilizer, crew), work it out from the formula and the physical values (area, volume, lighting kW, design kW) yourself.
- E071/sizing_dr46.json (DR-44 vessels, DR-46 tier), E156/results_E156.json (electrical hardware items, losses, reactor fleet and power-charge removal), E157/e157_run.py and results (the chain through DR-61), and the results files of E158 to E181 for later changes. The catalog rows for E-156 to E-181 in /home/claude/feedingpotentialfutures/site/assets/data/catalog.json may help.

Do NOT open: /home/claude/m2t_research/E234, /home/claude/m2t_research/E235, /home/claude/feedingpotentialfutures/evidence/E234, any mass_register_v1_3.csv, site/reports/E-234.html, the catalog row E-234, the OI-270 row text, or the question-ledger folder. Another analyst has done this; your value is that you have not seen their numbers.

Use exactly these subsystem names (put each piece in one):
- structure and volume: room volume charge, pressure vessels, tiers
- power generation: power-factor charges, reactor fleet, and their removals
- thermal: heat-rejection charges (including on losses), fan coils, emergency loop, radiators and their cleaning
- crop growth hardware: the per-area growth mass
- kitchen and food stores
- power distribution: switchboards, cables, converters, panels and enclosures, bonding, base station
- crew time
- lighting: LED fixtures
- power storage: ride-through batteries and battery bays
- automation and robots
- biomass loop
- air (O2 backup)
- consumables (fertilizer)
- spares (OGA and oxidizer only)
plus "rounding in published chain steps" for any unexplained remainder.

Also report: (a) your base total before DR-44 for each body (should be E-046's figure); (b) your chain total through DR-61 for each body, and whether it rounds to the published 201.0 t and 208.6 t; (c) every line you used, with its source file and value.

Write JSON to /home/claude/m2t_research/E235_independent/independent_split.json (create the folder) in this shape:
{"analyst": "independent agent", "moon": {"<subsystem>": t, ...}, "mars": {...}, "base_moon_t": x, "base_mars_t": x, "after_DR61_moon_t": x, "after_DR61_mars_t": x, "lines": [{"what": "...", "subsystem": "...", "moon_t": x, "mars_t": x, "source": "..."}], "notes": "judgment calls you made"}
Then reply with a short summary. Do not edit any other file.
