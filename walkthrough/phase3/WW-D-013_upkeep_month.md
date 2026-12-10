# WW-D-013: Upkeep month at the twin, month 6 of the yield run (QUARANTINE, horizon piece)

AI safety gate not yet passed; human review required (DR-25). Workforce Walkthrough, not part of the design record (walkthrough/PROTOCOL.md, PROTOCOL_v2.md). Written by Claude [CL] after the control list was sealed (hash 91ff068f). Roles: electrician, fluids technician, chamber operator, growth technician, test technician (WW-R-021, 022, 023, 025, 028).

## 1. Arrive
Month 6 of the roughly 13-month yield run [TP-20]. Nothing has failed. The work this month is keeping things from failing without changing the article mid-test [common rule 1]. The record has no maintenance plan for the twin: what is inspected, how often, by whom (WW-N-0071).

## 2. To-do list
- **Lights.** PPFD is logged each minute [TP-20]. LED output falls with hours run; the record gives no rule for when a fixture is cleaned or replaced, or whether a replacement mid-run counts as a change to the article (WW-N-0072).
- **Gauges and analysers.** Strain gauges [TP-28], O2 and CO2 analysers [TP-21], gas monitors and lab instruments each need a calibration interval; none is set, and there is no calibration schedule that lines up with test windows (WW-N-0073).
- **Filters.** The 5 um filter [TP-12] and air filters wear out; spares need a count and a shelf (WW-N-0074).
- **Vacuum pumps.** The chamber holds 56.5 kPa with one pump out [TP-28 rule 4]. While one pump is down for service the room has no spare margin; the record does not say whether service is allowed during a scored cycle (WW-N-0075, WW-H-0030).
- **Generator.** The standby generator must start on demand [TP-27]; its routine exercise runs and their effect on the essential buses are not planned (WW-N-0076).

## 3. Tools and materials
A spares store with stock levels for wear parts: filters, seals, lamp drivers, pump parts, sensor heads (WW-N-0074). Who orders, and how long parts take to arrive, is not known (WW-N-0077).

## 4. Team talk
- Every service on a shared system needs the growth technician and test conductor told first (WW-H-0030, WW-H-0031).
- Deferred jobs need a single list everyone can see, with who deferred them and why (WW-N-0078).

## 5. The work
Each job is logged so a later yield or O2 shift can be checked against it (WW-N-0079).

## 6. Interfaces
If a deferred pump service turns into a pump failure while the second pump is out, the room loses pressure control, both TP-20 and TP-21 lose cohorts or windows, and those losses cannot be replaced inside the run [CL consequence, from TP-20 and TP-28 rule 4].

## 7. Hand-over and log
Maintenance log to the test data manager (WW-H-0032).
