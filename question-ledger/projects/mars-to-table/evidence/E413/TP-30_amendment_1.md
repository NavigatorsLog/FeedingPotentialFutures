# TP-30 amendment 1: real trays at a lower rate, and the cell without elevators (E-413, DR-143)

AI safety gate not yet passed; human review required (DR-25). This amends TP-30 (E-410; sha256 9be8fbf3 in FROZEN_TP30.txt) and is hashed in FROZEN_E413.txt before any build. Christopher approved the direction on 2026-12-17 (DR-143). Everything in TP-30 not named here is unchanged. [CL] marks Claude's choices.

## Why
E-412 found that TP-30's tray rate (E-132's 2.2 to 2.9 trays per room per day, for 28 days) needs 62 to 82 mature trays. Keeping that rate with sweet potato means 188 to 247 trays growing at once, which is a whole growth room (OI-545).

## B1. Test article: the D-410 cell without tray elevators
- Gantry with a tool changer and all four tools (tray gripper, knife, fruit picker, uprooting gripper).
- Stations: tuber and pod drum, cutting table, picking stand, wash, reseed.
- 4 handoff shelves; produce bins, residue bins and the crew bench.
- No tray elevators (TEL). Trays reach the handoff shelves by hand at 0.9 m. That hand step is logged under L (loading) and reported on its own line, so it can be removed when elevators exist.

## B2. Crop and rate
- **Crop:** sweet potato first, as DV-189 sets. Other crops may follow in later campaigns, each reported on its own.
- **Average rate:** 1 mature tray per operating day [CL], replacing "the E-132 rate of 2.2 to 2.9 trays per room per day".
- **Burst days (the scaling check):** 4 operating days are drawn at random before the test and kept from the operator. On each, 3 trays are presented. These come from trays held ripe in their channels for up to 3 days [CL]. Other days carry 0 or 1 trays so that the 28 test days use 28 trays.
- **Trays growing:** one tray is planted a day for as many days as trays are needed: 42, or 56 with the extension. Because the cycle (85 days) is longer than the run, at most 56 trays are growing at once. With 10% spare that is 62 trays [CL].

## B3. Every logged event is tagged tray-linked or day-linked
- **Tray-linked:** the event concerns a named tray, such as a failed pick, a jammed tray, cleaning after a tray, or loading a tray.
- **Day-linked:** the event concerns no single tray, such as watching the screen, scheduled cleaning, scheduled service, a software restart, or a repair not caused by a tray.
- The tag is part of the event form, chosen with the category. The auditor tags the audited video minutes in the same way and without seeing the operator's tags. The agreement between the two is reported.

## B4. How the result is scaled to the design rate
For each operating day d, the record holds its day-linked minutes D_d, its tray-linked minutes T_d and its tray count n_d.

Tending at a design rate r (trays per room per day) is:

- per day = mean(D_d) + r x (sum of T_d / sum of n_d)

It is worked out at r = 2.2 and r = 2.9. The 90% interval comes from resampling whole days (bootstrap, 10,000 draws), as in TP-30. TP-30's verdict bands and budget check are then applied to the scaled result at both rates.

## B5. Scaling check (the control for B4)
- Per-tray tray-linked minutes on burst days are compared with those on all other days. The ratio is reported.
- If burst-day minutes per tray are more than 1.5 times the other days' [CL], tray-linked tending is not proportional to the tray count. The scaled result is then labelled "scaling not supported" and cannot earn the verdict E-132 SUPPORTED. The measured per-day numbers are still reported in full.
- The planted faults (TP-30's 6) are drawn from non-burst days, so that faults do not inflate the scaling check [CL].

## B6. Lengths and the extension (unchanged except as stated)
- 28 test days after a shakedown of up to 14 days. The shakedown runs at 1 tray a day.
- With the shakedown, about 42 trays are harvested. With the extension, about 56.
- The extension rule is unchanged.

## What this costs in honesty
- The result is a measured rate at 1 tray a day, scaled to 2.2 to 2.9. The scaling rests on B3's tags and is checked only by the 4 burst days.
- "Measured at the design rate" may not be claimed until a campaign runs at the design rate (a growth room, as originally written).
