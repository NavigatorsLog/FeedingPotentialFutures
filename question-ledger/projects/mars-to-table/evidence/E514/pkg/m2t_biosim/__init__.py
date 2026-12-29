"""m2t_biosim: Mars to Table food system model compatible with BioSim (github.com/scottbell/biosim).

Parts:
  config.py     builds a BioSim XML configuration (validated against BioSim's BiosimInitSchema.xsd)
  client.py     REST client for the documented BioSim endpoints (start, tick, state, flows, malfunctions)
  scenarios.py  the four REQ-015 benchmarks as data (events usable by both runners)
  surrogate.py  hourly Python surrogate of the food system with BioSim's crop-stress rules
  biosim_runner.py  runs a scenario on a live BioSim server through client.py

Navigator's Log R&D, Mars to Table, 2026. Choices that originated with Claude are marked [CL] in the docs.
"""
__version__ = "0.1.2"  # 0.1.1 indented XML (E-051 A1); 0.1.2 no GenericPowerConsumer (E-051 A2)
