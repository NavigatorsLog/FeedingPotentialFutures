"""Release E-228 (2026-12-01): answers updated with E-228 (late or failed Moon resupply flights, OI-306 progress)."""
from helpers import *
OPEN = "Read as: can the project answer this for the items it applies to? [CL]"
N("Q-2236","Resupply delay is modelled for the Moon day by day (E-228: the reserve covers a flight 162 days late at full power, 116 with one reactor out, 54 with two out, 17 with one left); Mars has no resupply plan in the record, and the Earth stock margin per shift is assumed.",["MI"],"OI-306",["E-228"])
N("Q-1992",OPEN+" For the Moon, yes (E-228: a one-month slip is absorbed at full power or one reactor out; with two out a slip over 54 days empties the reserve, with one left over 17 days); for Mars no resupply plan exists to analyse.",["MI"],"OI-306",["E-228"])
N("Q-2285","Late or failed flights are combined with every reactor state on the Moon (E-228); combinations with crop loss or other failures, and failures later in the gap, are not run.",["MI"],"OI-306",["E-228"])
N("Q-1780","Only if called early and if a service exists: with one reactor left and no regular flight the reserve lasts to about day 189 (E-228, harvest-lag model; about 157 without lag, E-216), so a 72-day flight must be called by day 117 (or about 85), and no launch-on-need service exists (E-099).",["MI"],"OI-199",["E-228","E-216","E-099"])
emit("b032_e228.jsonl")
