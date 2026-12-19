# TP-38: AI garden assistant triage test (annex to BT-1)

AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Frozen before any model or hardware exists. Nothing here approves spending.

**Decision:** DR-171. Christopher, 2026-12-18 21:13: "monitoring the plants would best be done by staged cameras and sensors working with their own AI model and integrating that with the robotics already in the cycle. This way, yes humans are still needed to confirm but tedious inspections are less critical and more additive. Then the humans could essentially have an open line of communication with their built in garden assistant caretakers."

## Plain-language summary
- **The idea:** cameras and sensors in every growth room feed an AI "garden assistant". It sorts what it sees into "fine" and "look at this", works with the robots, and talks with the crew. People confirm the flagged items and spot-check the rest, instead of reviewing every image.
- **What it has to prove:**
  - it saves people time; just 7 to 10% of today's 12.8-hour daily check closes the plant-care gap;
  - it doesn't miss problems a person would catch.
- **No time is credited until the test runs.** Plant care stays at 48.23 to 48.64 h a week in the books until then. If the test passes at the level E-421 modelled, plant care drops to about 42.2 to 42.6 h: inside the 47.4 h budget, with about 5 hours to spare.

## How the test runs, on the bench runs already planned (TP-29, TP-31, BT-1)
- **Fair comparison:** two ways of doing the daily check, alternated day by day by a fixed random schedule:
  - **H**, a person reviews everything;
  - **A**, the assistant triages, a person confirms its flags, and a person spot-checks a random 10% of the "fine" items [CL].
- **Independent unit:** one room-day.
- **Planted problems:** at least 40 across the run [CL], placed by someone who is not the reviewer, on days the reviewer doesn't know in advance. Examples: a wilting tray, leaf discoloration, a nutrient pump slowed, a light panel off, a small leak.
- **Model freezing:** the AI model is frozen and hashed for each test window. It may learn from the crew's confirmations only between windows, and each new version starts a new window. Learning stays an advantage without moving the yardstick mid-test.

## Decision rules (fixed now)
- **Time:** mean person-minutes per room-day in A against H, with a 90% interval [CL].
- **Safety:**
  - detection of planted problems in A must be no more than 5 points below H [CL];
  - no problem that the E-440 rule would call RED may be missed in A.
- **PASS:** A saves at least 10% of H's time (the upper end of the gap), and both safety rules hold. Plant care is then recomputed with the measured saving.
- **FAIL:** a RED problem is missed, or detection is more than 5 points worse. Then no credit, whatever the time saved.
- **NOT SHOWN:** anything else. Extend once by the same number of days, then report as it lands.
- **Learning measure:** the share of flags the crew confirms, per window, is reported each window, as is the share of the crew's own finds the assistant had missed. This shows whether the assistant and the people are actually learning from each other.

## Open points
- Which model and cameras: not chosen. This test is written to work with any.
- How the conversation channel is built, and the crew-wellbeing side of it, needs its own spec [CL].
- The robot integration uses the harvest-cell work (TP-30).
