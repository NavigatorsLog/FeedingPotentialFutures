# E-381: how long the crops tolerate loss of nutrient flow (OI-519, DR-121)

AI safety gate not yet passed; human review required (DR-25).

## Plain-language summary
- **The question:** when the batteries run out and the nutrient pumps stop, do the crops last longer than the 5.6 hours a Mars module stays warm on its own?
- **The literature can't say for most of them.**
  - For 7 of the 8 crops, no study measures how long they survive with the flow stopped. That covers lettuce, kale, pepper, white potato, sweet potato, peanut and dry bean.
  - Only wheat has a usable number. It tolerates oxygen-poor standing solution for 10 to 14 days with little harm to the shoots, so wheat is not the weak link on Mars.
- **The closest direct evidence is lettuce, and it is short.** In film culture, lettuce took repeated 1 h 45 min pauses with no harm; nobody tested longer pauses. In deeper channels, repeated 4-hour pauses cut one variety's yield by about a fifth.
- **Why it matters:** our trays drain when the pump stops, so roots are left in damp, still air. Any solution that stays in the trays loses its oxygen quickly. Nothing in the literature shows the crops last the 5.6 hours, and nothing shows they don't.
- **So OI-519 stays open, and the honest next step is a test, not more reading.** Stop the pumps on the Earth twin, in the dark, and watch for wilting and root damage. Options are below.

## Instrument (frozen before searching; prereg_E381.md, sha256 a7d93c75)
- **Searches:**
  - three fixed query families: pump failure or flow interruption; hydroponic low oxygen with time to harm; waterlogging in hours;
  - PubMed and the web;
  - a cap of 30 searches. 19 were used.
- **Evidence classes:**
  - A: a direct flow-stop study in film or recirculating culture;
  - B: hydroponic low oxygen or root drying, with a time to harm;
  - C: soil waterlogging (indicative only).
- **Two failure modes:**
  - M1: roots drying in drained channels. This is the design case, because D-300's open-channel trays drain back to their tanks.
  - M2: low oxygen in any solution left standing.
- **Rule:**
  - CROP-LIMITED if class A or B harm starts before 5.6 h;
  - NOT LIMITING ON MARS if 5.6 h or more passes without lasting harm;
  - otherwise UNKNOWN.

## Controls
- **Positive control: passed.** The sources agree that rice can germinate and grow under anoxia while wheat cannot (R9), the expected ranking.
- **Second look with a planted error: passed.**
  - An independent reviewer checked all nine extracted rows against their sources.
  - It caught the planted wrong number: the table said lettuce was harmed at a 2 h pause, and the source says 4 h.
  - It confirmed the other eight rows.
  - Two notes from the reviewer: R4's 3-day figure comes from the authors' earlier study, cited in that paper, and R6's author and year were not visible on the page used.

## Result by crop
| Crop | Best evidence | What it shows | Verdict |
|---|---|---|---|
| Wheat | B (R3, R4) | 10 to 14 d of low-oxygen solution, little shoot harm; seminal root tips die within about 3 d of stagnant low oxygen | NOT LIMITING ON MARS |
| Lettuce | A (R1), B (R2) | Repeated 1.75 h no-flow pauses in film culture, no harm; repeated 4 h pauses in deep channels cut 'Robusta' yield about 22% (not at 2 h) | UNKNOWN (no single-pause test of 5.6 h or more) |
| Pepper | B (R6) | Sensitive to low oxygen, but no time to harm | UNKNOWN |
| Kale | B (R7) | Extra oxygen had no effect; no time to harm | UNKNOWN |
| White potato | C | Flood-sensitive | UNKNOWN |
| Sweet potato | none | Grown in film culture by NASA and Tuskegee; no interruption data | UNKNOWN |
| Peanut | C | Field waterlogging over weeks only | UNKNOWN |
| Dry bean | C (R8) | Leaves near wilting within the first hours of soil waterlogging | UNKNOWN (indicative of fast harm) |
| Mushroom | n/a | Grows on substrate with no nutrient flow | N/A |

- **Tally:** 0 crop-limited, 1 not limiting (wheat), 7 unknown.
- **The prediction written in advance held:** few direct studies, most crops unknown, and OI-519 stays open.
- **Moon:** wheat root tips may die within about 72 h, which is inside the Moon's 105 h warm hold, though the shoots tolerate far longer. Everything else on the Moon is unknown too.

## Supporting point (R5)
Without bubbling or flow, the oxygen in planted nutrient solution falls below 1 mg per litre quickly (Langenfeld and Bugbee 2025). So letting the trays hold standing solution would swap drying for suffocation. It is not an easy fix.

## Disclosures
- **Rule and classifier:** the rule was fixed in prose before searching. The small script that applied it (results_E381.json) was written afterwards.
- **Repeated pauses versus a single outage:** the lettuce studies used pauses repeated every day for weeks, not one long outage. That is a different dose, so they neither show nor rule out harm from a single 5.6 h stop.
- **Unranked sources:** grower guides found in the search (for example, stress within 2 to 4 hours of pump failure in warm rooms) were read but not counted as evidence.
- **Scope:** a desk study, one search pass plus one independent check, maturity 1.

## Ledger and drawings
- No answer cites OI-519 or rests on crop no-flow tolerance, so no answer changes.
- No drawing change.
- OI-519 is updated: partly answered, and a test is needed.
