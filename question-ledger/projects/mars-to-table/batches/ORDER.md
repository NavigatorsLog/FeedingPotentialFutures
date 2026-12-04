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
b062_added: release E-245: first answers to the added questions AQ-0001 to AQ-0004 (tools/add_question.py).
b063_ledgertools: release E-245: four answers about the ledger's own files restated after add_question.py and added_questions.json.
b064_fix: release E-245: after P102: AQ-0003 basis corrected and fix OI-314; Q-1677 rests on new rule L11; Q-1703 basis corrected; Q-1711 now No, fix OI-315.
b065_stale: release E-245: 31 answers that cite check_ledger.py re-confirmed unchanged after rule L11 was added.
b066_polarity: release E-245: Q-1727, Q-1734, Q-1742 and Q-1743 re-recorded with their codes and fix (problem questions, where Yes needs them); b065 had dropped them.
b067_fix: release E-245: after P103: Q-2170 rests on the null-field fix (DEC-15 to DEC-18); Q-1683 and Q-2166 to No; fixes moved to new OI-316 and OI-317 (Q-3014, Q-1734, Q-1743, Q-2803); Q-1728 and Q-2160 scoped (site/ and README pinned to release; 43 not 16); Q-2721 rests on every experiment's limits.
b068_stale: release E-245: 26 answers citing check_ledger.py or the decoy file re-confirmed after the null-field fix; Q-1679 notes DEC-15 to DEC-18.
b069_fix: release E-245: after P104: checker handles a review given as text and fact values given as a list (DEC-19, DEC-20); DEC-21 plants a wrong evidence hash; Q-2170, Q-1679, Q-2721, Q-2272 restated; Q-2276 to No (fix OI-271, scope added); the rest re-confirmed after the checker changed.
b070_fix: release E-245: after P105: checker fails malformed answer files by name and refuses empty, folder and climbing references (DEC-22 to DEC-24); Q-2170, Q-1679, Q-1680 restated; Q-2171 and Q-1693 to No (fix new OI-318, placeholder hashes); the rest re-confirmed after the checker changed.
b071_fix: release E-245: after P106: checker counts an answer given as a list or map as invalid (DEC-25) and refuses absolute paths (DEC-26); CQ-36 and Q-2224 to No (fix new OI-319, synthetic data not marked in the record); Q-2170, Q-1679, Q-1680 restated; the rest re-confirmed after the checker changed.
b072_fix: release E-245: after P107: NUL character in a reference fails L6 (DEC-27); Q-3017 to No (only the ledger checker is attacked every run; fix OI-271); Q-2170, Q-1679, Q-1680 restated (Q-2170 now says test-run and review records are not schema-checked); OI-318 scope widened; the rest re-confirmed after the checker changed.
b073_fix: release E-245: after P108: Q-2170 and Q-1677 to No (event-record schema checks and duplicate answer records, OI-298 scope widened); Q-3017 basis notes the drawing checker's one attack (E-245) and failure.
b074_fix: release E-245: after P109: Q-3017 basis names the earlier checker attacks (E-058, E-109, E-111, E-212, E-219) and leaves the release gate and hold checker as the untested gap.
b075_fix: release E-245: E-246 setup: Q-2276 re-confirmed unchanged after export_site.py gained automation counts (counts only; no decoy content leaves the ledger).
b076_fix: release E-245: E-246 dry run: Q-1709 re-confirmed unchanged after report.py learned to read two-model review logs (the status page still states the release beside every count).
b077_nightly: release E-245: E-246 night 0 (attended dry run): 8 answers sent back by two-model second look P111 re-answered: partial work named (Q-0489, Q-2207, Q-0414, Q-2515, Q-1361), fixes corrected (Q-2356 to OI-292, Q-2393 to OI-310, Q-2515 to OI-293), CQ-09 Yes to No (E-218's release-gate change carried no post hoc label).
b078_e248: release E-247: E-248 hashed the 379 placeholder evidence IDs from their records (OI-318); the 157 answers that went STALE re-recorded: 154 cite a now-hashed ID and are re-confirmed unchanged, Q-2160 cites the changed index builder and is re-confirmed unchanged, Q-1693 and Q-2171 restated (placeholders gone; site/ files cited by path and the ledger README still never hashed).
b079_e248fix: release E-247: after blind reviews P114 to P116: fixes corrected (Q-2483 and Q-0587 to OI-303, Q-1037 to OI-312, Q-1066 to OI-278, Q-2679 to OI-301), Q-2103 Yes to No (OI-302), stale or mis-cited bases corrected (Q-1561, Q-0525 to D-612; Q-0645 DR-22; Q-2717 S0 to S8), Q-1824 put on the polarity list and answered Yes (not ruled out), Q-2865 N/A re-confirmed for review.
b080_reopen: release E-249: the 15 answers sent back by P113, P118 and E-249 re-answered against the record: fixes corrected (Q-3141 OI-266; Q-1472, Q-1536 new OI-322 drills; Q-2563 OI-312; Q-0230 OI-273; Q-1920 new OI-323 amino acids; Q-2937 OI-269; Q-0219 OI-295; Q-0628 new OI-324 software register; Q-1763 OI-307); bases corrected (Q-2876, Q-0230, Q-2937, Q-2348); Q-1104 count three to four; Q-1336 Yes to No; Q-0601 No to Yes (integrity bands set on D-610, design targets only).
b081_reopen: release E-249: Q-1763 corrected after blind review P119 (E-066 does include LED dimming, about 3.7% over the mission, and lamps and drivers as spares, for Rev P; not redone for P10).
- b082_reopen.jsonl: 8 send-backs re-answered after blind reviews P119 to P121 and E-250 [CL]; reviewed in P122 (7 written, Q-1380 split).
- b083_reopen.jsonl: Q-1380 re-answered after P122 (scoped to the pre-P10 CO2 account) [CL]; passed P123.
- b084_DR93.jsonl: Q-0873, Q-1994, Q-2527 re-answered after DR-93 restated REQ-034 [CL]; passed P124.
