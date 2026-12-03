# Batch order

Run batches in name order (b001 ... b010, then b011_fix). A later batch supersedes an earlier answer to the same question.
b011_fix.py holds the corrections after blind review packets P010 to P018 and a self-sweep for the same faults; its
docstring lists the lessons. Never rerun an older batch alone without rerunning every later one after it.
b012_fix follows b011_fix.
b013_e222 records four answers for release E-222 (after carry_forward from E-221).
b014_remap.jsonl (generated) moves resource-closure and units answers from OI-271 (checker fault injection, a wrong fix) to OI-297.
b015
b016_fix
b017
b018
b019
b020
b021
b022
b023_fix (corrections after P019-P023, P034-P038)
b024_fix (corrections after P024-P033)
b025_e223_reconfirm.jsonl (generated): 32 answers re-confirmed for release E-223 after their cited records were struck or corrected; content checked unchanged.
b026_fix: corrections after review packets P039 to P045 and P060 to P066 (122 answers; Q-1681 and Q-1703 reconfirmed after the CQ-04 text fix), plus E-224.
b027_fix: corrections after review packets P053 to P059 (75 answers).
b029_e225: release E-225 restatements after DR-90 (Moon in days), plus three reconfirmed.
b030_fix: release E-226: corrections after review packets P067 to P071 (66), Q-2922 added to polarity.json, and the 44 answers made STALE by E-226 (41 reconfirmed unchanged from b030_stale_ids.json, Q-0049 and Q-1872 restated).
b031_fix: release E-227: corrections after review packets P072 and P073 (11).
b032_e228: release E-228: four answers updated with E-228 (late Moon flights).
b033_oi199: Q-0247 restated after the OI-199 re-check.
b034_e228_review: four answers restated after E-228 post hoc review notes.
b035_e229: release E-229: three answers updated with E-229.
b036_dr91: release E-229: three answers restated after DR-91 and the P077 review note.
b037_e230: release E-230: six answers updated with the P10 mass restatement.
b038_e231: release E-231: six answers restated with E-231 (replaces E-230).
b039_e232: release E-232: six answers restated with the mass register (E-232).
b040_fix: release E-232: wording and evidence fixes after review P081 (Q-1810 'inside the boundary', Q-0018 cites OI-263).
b041_e233: release E-233: seven answers restated after the post-E-181 hardware and spares were costed as ranges (E-233).
b042_e234: release E-234: four answers restated after the post hoc subsystem split of the base line (E-234, run VOID).
b043_e235: release E-235: four answers restated after the independent second look confirmed the base split (E-235).
b044_fix: release E-235: Q-1810 and Q-1072 corrected after review P085 (only M-01 is split by subsystem).
b045_e236: release E-236: three answers restated after the P10 lines were split by subsystem (E-236).
b046_fix: release E-236: Q-1810 and Q-1072 wording corrected after review P087.
b047_e237: release E-237: Q-1810 to Yes (every in-boundary line has a subsystem, E2); Q-1072 and Q-1365 restated (OI-308 grew).
b048_fix: release E-237: Q-1810 notes crew time and rounding are accounting lines; Q-1072 cites E-236; Q-1365 names the concrete gaps (after review P089).
b049_e238: release E-238: Q-1888 and Q-1365 restated after the catalogue re-bracketing (E-238).
b050_e239: release E-239: Q-1365 and Q-1888 restated after DR-92 (vented drain tanks) and E-239.
b051_e240: release E-240: four answers restated after the OI-308 restatement (E-240).
b052_e241: release E-241: three answers restated after the last OI-308 slip was traced (E-241).
b053_fix: release E-241: Q-0388 fix is OI-262 (the open per-room re-sizing); Q-1072 cites E-236 and E-240 (after review P094).
b054_e243: release E-243: five answers restated after the drain-down nitrogen hazard entry G216 (E-242 VOID, E-243 AGREE) and OI-309.
b055_fix: release E-243: Q-0777 and Q-1080 fix is OI-303 (OI-266 is the occupancy-hold register; after review P096).
b056_e244: release E-244: 40 answers moved off OI-266 by the E-244 rule (OI-303, OI-200, new OI-310 safety case, new OI-311 fire and escape); answers and bases unchanged.
b057_fix: release E-244: Q-2553 basis corrected (water mist is drawn, not a hold) and moved to OI-311; Q-3061 re-answered after the OI-309 link to OI-277.
b058_fix: release E-244: after P098: Q-1100 stays OI-303 (scope added: recheck statuses on the current revision); Q-1097 basis answers the data question, fix OI-307; Q-3061 fix new OI-312 trace contaminants; Q-1086 basis notes the AI desk review.
b059_stale: release E-244: Q-0777 and Q-1080 re-confirmed unchanged after OI-303's scope was widened (they cite it).
b060_e245: release E-245: Q-1100 names the current revision (Rev EA, E-245); six answers re-confirmed unchanged after OI-303 and OI-271 gained progress notes.
b061_fix: release E-245: Q-1080 names each addendum group's status (all unreviewed by a person, three drafts); Q-2749 notes E-194's near-tautological water balance (reviewer notes P097, P100).
