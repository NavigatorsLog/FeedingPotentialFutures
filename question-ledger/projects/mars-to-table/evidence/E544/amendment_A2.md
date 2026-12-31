# E-544, amendment A2 (2026-12-31, written before this part was run)
AI safety gate not yet passed; human review required (DR-25).
**Question.** While one dark room has its night boost of 450 m3/h and the commons its 300, one duct (1,164 m3/h) leaves 414 m3/h for the other three rooms. Is that enough for their oxygen?
**Instrument.** The room model of E-522 (room_o2_E522.py and the damper rule of dampers_A4_E522.py), unchanged. New is only the cap: 414 m3/h for the three other rooms in every hour in which the boosted room is dark, 494 for all four in the other hours.
**Cases.** Each room in turn is the boosted one, for all of its dark hours (longer than any real entry); wheat 56, 78, 96 and 129; dark share 0.1, 0.3, 0.5; both kinds of air path: 4 x 24 = 96.
**Rule.** The three rooms hold if none rises more than 0.5 point above the corridor. A case that already fails in E-522 without a boost is counted apart, because the boost did not cause it.
**Control.** With a cap of 494 and no boost the run must give E-522's numbers exactly. **Decoy.** With 150 m3/h for the three rooms it must fail.
**What happens if it fails.** Then the boost ends, or the lamps of the fullest room dim, at 0.4 point; that goes on D-310.
