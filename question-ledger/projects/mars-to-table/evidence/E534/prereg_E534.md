# E-534 preregistration: a fresh test of the weekly sowing forecast

AI safety gate not yet passed; human review required (DR-25). Written 2026-12-30 before any run. Inputs with sources: inputs_E534.json (DR-136). [CL] marks Claude's own choices.

## Why
E-530 found a weekly forecast that needs no extra CO2, but only after four simpler rules had failed, and it was tried in the same model it was designed in. Its forecast and its world were the same sums, so it could not be surprised. OI-629 asks for a fresh test: crew calendars it has not seen, a second crop model, late and uneven burning, and crew hours.

While looking for sources a further gap showed. The suits planned for outside work give up the CO2 they collect to vacuum, and up to 24 hours of outside work a person a week is planned for. E-019 said that it left this out; no later record counts it. The rule believes that every breath feeds the plants.

## What is tested, and with what
**The rule, frozen:** "Forecast, calendar" exactly as in E-530 (file hashes in the inputs), with its old beliefs. It is told how much CO2 is in the store each week and who has landed, nothing else.

**The world is now separate from the rule's beliefs.** Three worlds:
- **W0:** as the rule believes.
- **W1:** each crop takes up CO2 along its growth curve in NASA's crop model (little when young, most when the canopy is closed, less near the end), with the same total.
- **W2, the one that counts:** W1, and for every calendar its own draw of how fast wheat and the other crops grow, how much people breathe out, 0 to 24 h of outside work a person a week lost to vacuum, how late waste is burned, how much of it burns, and a burner that stops for 30 days about once a year.

**The unit is one crew calendar**, drawn at random: half Moon, half Mars, with landings cancelled, late, smaller or longer, and a few crews that leave early. The rule learns of each only on the day.

**Two sets.** Set A, 150 calendars, for this test. Set B, 300 calendars, stays undrawn until a repaired rule, if one is needed, has been frozen.

## Rules
- A calendar **passes** if at most 100 kg of CO2 has to be brought beyond the full stores and at most 5% of the sown area is lost.
- **The rule holds up** if it passes in W2 on set A with a one-sided 95% lower bound of at least 0.90 on the share of calendars.
- **Fair baseline:** a rule of thumb, sow only while no more than 25 m2 is lit for each person there now, and only what can be harvested before the base empties. The forecast is worth its trouble only if it passes and feeds people at least 5% more, by the median calendar, than the rule of thumb does; if both pass and it does not, the rule of thumb is chosen.
- **If the forecast fails in W2,** repairs may be tried on set A only, in any order, from this list, alone or together: (a) count the planned outside work as breath lost; (b) correct the forecast each week by how far the last four weeks came out different; (c) dim the lights in step when the store is under a quarter; (d) a higher line than a quarter; the same line, dimming and outside work may be given to the rule of thumb too. The one that passes in W2 on set A with the most food is frozen, then run once on set B. Whatever B gives is reported as the result.
- **Crew hours:** with E-407's central task times, hours each week for sowing, harvest and upkeep against the two food specialists' time. It fits if in the median calendar at most 5% of weeks go over the nominal allowance. Reported for crews of up to 6 and for all.

## Controls
- C1 (run before freezing, on E-530's own calendars only, no new calendar drawn: PASS, all eleven to the last digit). With E-530's five calendars and six upsets the new script must give E-530's numbers (brought, lowest store, food share) to the last printed digit.
- C2. **Must fail:** all open rooms kept full, in W2.
- C3. Bookkeeping: store change equals breath plus burning plus brought minus uptake minus let out, to 0.1 kg, in every run. The carbon each crop takes up beyond its waste is set beside the food it is planned to give and any gap is reported (reworded before freezing: the script does not weigh food apart from its energy, so the 3% I first wrote could not be checked).
- C4. The growth curves keep each crop's life total to 0.1%.

## Predictions
- P1. The forecast passes in W0 and in W1.
- P2. It fails in W2, and outside work matters most.
- P3. The rule of thumb also fails in W2, and in W0 feeds people less than the forecast.
- P4. Outside work and dimming together (a and c) are enough on set A.
- P5. The repaired rule passes on set B but feeds people less than the 38 to 66% of E-530.
- P6. For crews of up to 6 the garden fits the nominal hours but not the conservative ones.

Desk study. A pass on set B would be a second look at the idea of a forecast, in models only: maturity 1, not more.
