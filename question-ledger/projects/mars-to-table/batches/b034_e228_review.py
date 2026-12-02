"""Release E-228 (2026-12-01): four answers restated after E-228's post hoc review notes (robots on: one out tolerates 109
days; none left on the no-lag floor runs out on day 135, before an on-time flight)."""
from helpers import *
OPEN = "Read as: can the project answer this for the items it applies to? [CL]"
N("Q-2236","Resupply delay is modelled for the Moon day by day (E-228: the reserve covers a flight 162 days late at full power, 109 with one reactor out and robots on, 54 with two out, 17 with one left; with none left it runs out even with an on-time flight); Mars has no resupply plan in the record, and the Earth stock margin per shift is assumed.",["MI"],"OI-306",["E-228"])
N("Q-1992",OPEN+" For the Moon, yes (E-228: a one-month slip is absorbed at full power or one reactor out; with two out a slip over 54 days empties the reserve, with one left over 17 days, and with none left the reserve is short even on time); for Mars no resupply plan exists to analyse.",["MI"],"OI-306",["E-228"])
N("Q-2285","Late or failed flights are combined with every reactor state on the Moon (E-228); combinations with crop loss, and failures later in the gap, are not run (OI-306).",["MI"],"OI-306",["E-228"])
N("Q-1780","Only if called early and if a service exists: with one reactor left and no regular flight the reserve lasts to about day 189 (E-228, harvest-lag model; about 157 without lag, E-216), so a 72-day flight must be called by day 117 (or about 85); with none left, by about day 63; and no launch-on-need service exists (E-099).",["MI"],"OI-199",["E-228","E-216","E-099"])
emit("b034_e228_review.jsonl")
