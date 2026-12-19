# TP-40: home pilot of the AI garden-assistant check (TP-38 method)

AI safety gate not yet passed; human review required (DR-25). Written under DR-186 for OI-543 option E (E-449). Fixed before any data (FROZEN_E468.txt). [CL] marks Claude's choices.

## Plain-language summary

- **Question:** TP-38 tests whether an AI "garden assistant" that sorts plant photos can save time on the daily check without missing problems. TP-38 itself needs the planned grow benches. This pilot runs the same method small, on plants you already have, to find out early whether it's worth it and whether the method works.
- **Cost:** nothing. It uses a phone camera, plants you have access to, and an AI chat you already use.
- **No crew time is credited from the pilot.** It is too small, and it doesn't use the design's cameras or rooms. It decides only whether to go ahead with TP-38 as written.

## Setup

- **Plants:** at least 6 pots or plots [CL], at home or in a garden you have permission to use.
- **Photos:** one photo per pot or plot each day, from the same marked spot, at about the same time.
- **Helper:** someone who is not the reviewer. They plant problems and keep the answer sheet. The reviewer never sees the helper's notes until the end.
- **Planting problems:** each morning the helper rolls a die and plants a problem on a 1 or 2 (about one day in three). At least 8 problems across the pilot; if fewer, extend.
  - Use harmless stand-ins: a card reading "wilting" or "yellow leaves" placed in the pot, a pot tipped on its side, a dry pot left unwatered for a day, or a plant label moved.
  - The helper notes the day and pot for each one.
- **Days:** 20 review days in the fixed order in TP-40_log.csv. On H days the reviewer checks the photos alone. On A days the reviewer uses the assistant.

## The two ways of checking

- **H, human only:** look at every photo; note anything that needs attention; sign off.
- **A, assistant first:**
  1. Paste the day's photos into the AI chat with the frozen prompt below, unchanged.
  2. Look at every photo it flags.
  3. Spot-check 1 of every 10 photos it calls fine (at least 1).
  4. Sign off.
- **Timed for both:** from opening the photos to sign-off, in minutes.

## Frozen prompt (use exactly; do not change mid-pilot)

> You are checking daily photos of plants for a garden. For each photo, answer with its number and one word: FINE or LOOK. Say LOOK if you see anything that may need a person's attention: wilting, yellowing, spots, pests, a tipped or damaged pot, dry soil, a card or note in the pot, or anything unusual. After the list, give one short line for each LOOK saying what you saw. Do not give care advice.

The AI model and its version are written in the log on day 1. If the model changes mid-pilot (for example, an app update), note the day; those days are reported separately.

## Decision rule (fixed now)

- **Time:** mean minutes per day in A against H, with a 90% interval by bootstrap over days (10,000 draws).
- **Detection:** the share of planted problems found, in A and in H, from the helper's answer sheet.
- **GO to TP-38:** A saves at least 10% of H's time, and A's detection is no more than 5 points below H's (the TP-38 rules).
- **STOP and rethink:** A finds fewer planted problems by more than 5 points, whatever the time saved.
- **UNCLEAR:** anything else. Extend once by 10 days, then report as it lands.
- **Learning measure, reported but not scored:** the share of A's flags that were real, and the planted problems A missed.

## Limits

- A handful of home plants, not growth rooms; phone photos, not fixed cameras.
- A general AI chat, not a model built for crops.
- The stand-in problems are easier to see than real early disease.
