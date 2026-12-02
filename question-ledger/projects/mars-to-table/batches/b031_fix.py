"""Release E-227 (2026-12-01). Corrections after blind review packets P072 and P073 (both accepted, 10 of 10 planted
answers caught). Lessons: OI-199 is the extra-flight lead time, not OI-281 (Mars reserve basis) or OI-296 (reserve
rebuilding); resupply delay and failure cases now have OI-306; degradation assumptions OI-307; "30 days or more" must be
checked case by case (E-201 water cases are 7 days and 14 to 45 h; E-064 is 14 sols); drawn and desk-sized refuges are not
a tested capability."""
from helpers import *
OPEN = "Read as: can the project answer this for the items it applies to? [CL]"
Y("Q-2031","Recovery pathways are defined for food (reserve and extra flight, DR-52), power (plan v8 restore order), crop failure and replanting (ConOps v1.1) and maintenance repairs (plan v1.1 procedures, OI-134); recovery times are a separate open item (OI-285).",["DR-52",LS,CONOPS,"OI-134"],"E1","If a major failure in E-199 or the load-shed plan is found with no recovery pathway.")
N("Q-2282","Degraded cases of 30 days or more are run for food (E-220), O2 and CO2 (E-199: digester down, no CO2 return) and power (one reactor out over the 171-day gap, E-199, E-216); water (E-201: 7 days and 14 to 45 hours) and heat (E-064: 14 sols) are run for shorter periods only.",["MI"],"OI-297",["E-220","E-199","E-216","E-201","E-064"])
N("Q-2508","The extra food flight is counted as a plan although E-099 found no launch-on-need service.",["MI"],"OI-199",["DR-52","E-099"])
N("Q-2616","One accelerated case is run (E-066: pumps and fans failing 8 times as often, spares 1.56 t), but accelerated degradation assumptions are not set for other parts.",["MI"],"OI-307",["E-066"])
N("Q-1780","The extra food flight's arrival time depends on a launch-on-need service that does not exist (E-099); with a 72-day lead it would have to be called by about day 85 of a one-left outage (E-227).",["MI"],"OI-199",["E-099","E-227"])
N("Q-2394",OPEN+" What follows an inadequate reserve is the extra flight (DR-52), which depends on a launch-on-need service that does not exist (E-099); termination criteria are not set (OI-258).",["MI"],"OI-199",["DR-52","E-099"])
N("Q-2432","Alternatives are drawn and desk-sized (each module a refuge, E-071; the habitat storm shelter within reach, E-023; a second way out, DR-15), but none is tested, so availability is not shown.",["NT"],"OI-269",["E-071","E-023","DR-15"])
N("Q-2285","Resupply failure is combined with reactor loss only through the extra-flight trigger (DR-52); not run as a combined case.",["MI"],"OI-306",["DR-52"])
N("Q-2236","Resupply delay is handled by the extra-flight trigger (DR-52), not modelled as a delay.",["MI"],"OI-306",["DR-52"])
N("Q-1992",OPEN+" Launch delay is covered by the extra-flight trigger (DR-52), but its effect is not analysed beyond the reserve days.",["MI"],"OI-306",["DR-52"])
N("CQ-19","Day by day, with one reactor left the 2.0 t reserve lasts 157 to 206 days against the 171.2-day gap (E-220), so it lasts only with the planned extra food flight (DR-52); the range narrows only when the low-light yield is measured.",["NT"],"OI-280",["E-220","DR-52"])
emit("b031_fix.jsonl")
