# WW-D-005: Chamber operator, a TP-21 oxygen window in the true-pressure room (QUARANTINE)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough, not part of the design record (walkthrough/PROTOCOL.md). Role WW-R-023. Site: Earth twin, VC-E-01. Written by Claude [CL].

## 1. Arrive
The operator runs the true-pressure room in VC-E-01 at 56.5 kPa and 34% O2 [TP-20]. Before a TP-21 window they must know the chamber has passed its outside-pressure proof [TP-28]; the record has no certificate or tag showing the chamber is cleared for use, or who signs it (WW-N-0033).

## 2. To-do list
Close the room as a gas-exchange chamber for 48 hours: stop exchange air, dose CO2, know the leak rate [TP-21]. One window in the set is run with lights dimmed 20%, unlabelled to the analyst [TP-21]. The operator needs to know who sets the dimming and who keeps that secret from the analyst (WW-N-0034, WW-H-0016).

## 3. Tools and materials
Paramagnetic O2 and NDIR CO2 analysers logging each minute; a tracer gas for the free volume; pressure decay with plants in the dark for the leak rate [TP-21]. The CO2 dosing supply and its rate are not stated (WW-N-0035). The 0.20 kg/d metered O2 bleed for the empty-room control [TP-21] needs an oxygen supply and a meter of known accuracy (WW-N-0036).

## 4. Team talk
- **Growth technician:** the window stops exchange air for 48 hours; the crops' CO2, humidity and temperature limits during that time are not stated (WW-N-0037, WW-H-0017).
- **EHS officer:** oxygen at 34% raises fire risk [TP-08, D-611], and the chamber is below outside pressure; entry rules during a window are not written (WW-N-0030, WW-H-0018).
- **High-voltage electrician:** no bus that feeds the chamber's pumps or analysers may be isolated during a window (WW-H-0011).
- **Test data manager:** the minute logs and the dimming key go to separate places (WW-H-0019).

## 5. The work
Hold pressure with the vacuum pumps, sized to hold 56.5 kPa with one pump out [TP-28 rule 4, G203]. During a 48-hour window the room's oxygen rises by design [TP-21]; the record gives no upper oxygen limit at which the window is ended, and no one with authority to end it (WW-N-0038, WW-N-0010).

## 6. Interfaces
If the operator does not tell the growth technician: crops sit in a sealed room with rising O2 and falling CO2 for two days with no one watching their limits; a stressed crop lowers both the O2 result and the TP-20 yield result from the same room [TP-20, TP-21]. A false low O2 result would trigger the fail path: the habitat oxygen supply must grow [TP-21, IR-10].

## 7. Hand-over and log
Log the window, leak rate and any interruptions; an interrupted window is still reported [common rule 2] (WW-H-0019).
