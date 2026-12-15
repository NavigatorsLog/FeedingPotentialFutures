# E-404 preregistration: check of the five flagged assumptions (OI-537)

AI safety gate not yet passed; human review required (DR-25).

Date: 2026-12-15. Decision DR-136 (Christopher, 14:47): "adopt that rule for all new work, and then check the five flagged assumptions, starting with the 0.20 crew figure". This is the first experiment under the rule: every input number sits in inputs_E404.json with its source.

## Grades (fixed before the arithmetic)
- **CONFIRMED:** a source gives a range that contains the assumed value.
- **BOUNDED:** no exact source, but the worst plausible value flips no downstream check and changes no sized item by more than 10%.
- **OPEN:** the worst plausible value does flip a check or change a sized item by more than 10%; an open item is raised.
- **REPLACE WITH A RULE:** the number is really an operating choice, not a fact about the world; it becomes a stated operating limit.

## Checks
- **A1 crew in the growth rooms at once (E-023: 2, 4, 6):** is it a fact or a choice? Compare the plant-care hours behind it with EDEN ISS per square metre.
- **A2 commons lighting (E-177):** power at the worst of the efficacy and utilisation bands; does any check flip?
- **A3 commons ventilation (E-177):** fan power at the worst efficiency and pressure drop; does the essential feeder (7 A on a 15 A breaker) exceed its continuous rating (80%)?
- **A4 robot power (E-017):** does 200 W sit inside battery energy divided by runtime?
- **A5 tray train times (E-141):** at ten times slower, does the elevator duty still sit under its 10% limit?

## Control
- The script recomputes E-177's lighting (0.61 kW) and fan (0.92 kW) loads from the same inputs; it must match within 1% before any band result is used.

## Honesty note
The sources were looked up before this file was written; only the arithmetic runs after the freeze. The outcome is reported whichever way it lands.
