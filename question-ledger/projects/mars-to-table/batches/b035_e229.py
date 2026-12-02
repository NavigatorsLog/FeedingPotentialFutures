"""Release E-229 (2026-12-02): answers updated with E-229 (crop loss with a late flight, later failures, Earth food margin)."""
from helpers import *
OPEN = "Read as: can the project answer this for the items it applies to? [CL]"
N("Q-2285","On the Moon late flights are combined with every reactor state (E-228) and with the loss of a whole crop (E-229: with wheat lost the reserve covers 107 days late at full power, 69 with one reactor out, 26 with two out, 1 with one left); Mars has no resupply plan to combine.",["MI"],"OI-306",["E-228","E-229"])
N("Q-2236","Resupply delay is modelled for the Moon day by day, alone (E-228) and with crop loss, later failures and an Earth food margin (E-229); whether flights carry a margin is not decided, and Mars has no resupply plan in the record.",["MI"],"OI-306",["E-228","E-229"])
N("Q-1992",OPEN+" For the Moon, yes (E-228, E-229: a one-month slip is absorbed at full power or one reactor out even with a crop lost; with two out over 26 to 54 days, or one left over 1 to 15 days, empties the reserve); for Mars no resupply plan exists to analyse.",["MI"],"OI-306",["E-228","E-229"])
emit("b035_e229.jsonl")
