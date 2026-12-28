# E-469 preregistration (OI-562, DR-189): covering a Mars crew that misses its return
AI safety gate not yet passed; human review required (DR-25). [CL] marks Claude's choices. Fixed before the run.

- **Question:** how could food be on Mars for a crew that misses its ride home and must wait 514 more days after the next ship lands (E-466: 10.9 to 11.5 t)?
- **Instrument:** timeline and mass arithmetic on recorded results only: E-464 (next window on stay day 505, next ship lands on day 780, kit call-by day 445), E-466 (stranded-crew food), E-462 (reserve days with wheat lost), E-285 (crop share), DR-183 and DR-185. The crop-model chain behind E-453 and E-462 was lost with the workspace (DR-189), so nothing is re-modelled.
- **Independent unit:** one missed return, by when it becomes known (any stay day up to departure day 514).
- **Options [CL]:** S1 a standing food module rides every ship and rotates into the next crew's diet when unused; S2 food is called on need with the ready kit; S3 the farm grows extra (10, 25 or 50% [CL]); S4 the mission makes missed returns rarer (BOUNDARY).
- **Cover rule:** an option covers OI-562 only if the full 514-day food is on Mars when the next ship lands, for a missed return found on the departure day itself, without a call made after the next ship has launched.
- **Control C1:** the stranded-crew food rebuilds from 12.29 kg/d, the crop share and 514 days to within 0.01 t of E-466 (10.89 to 11.49 t).
- **Control C2:** the timeline shows the next ship's window (stay day 505) opening before the planned departure (day 514).
- **Decoy D1:** an option that needs a call after the next ship has launched must be scored as not covering.
- **Prediction P1:** only S1 covers a missed return found on the departure day; S2 covers only misses known by stay day 445.
- **Prediction P2:** a 50% farm surge saves less than 3 t of the 10.9 to 11.5 t.
- **Reported either way.**
