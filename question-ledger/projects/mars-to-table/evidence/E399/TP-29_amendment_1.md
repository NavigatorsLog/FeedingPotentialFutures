# TP-29 amendment 1 (A1 to A4), frozen before any planting (E-399, DR-132)

AI safety gate not yet passed; human review required (DR-25). This amends TP-29 (E-382; sha256 in FROZEN_TP29.txt) and is hashed in FROZEN_E399.txt. Christopher approved it on 2026-12-12 (DR-132). Everything in TP-29 not named here is unchanged. [CL] marks Claude's choices.

## A1. One tank and one pump per channel
- Every channel has its own solution tank and its own pump, fitted with a lockable switch. No solution is shared between channels.
- **Why:** the channel is TP-29's independent unit. Shared solution would let disease, oxygen or nutrient differences pass between channels.
- Each tank holds the same starting volume of the same solution batch [CL]. The volume is fixed in the run sheet before planting.

## A2. Dissolved oxygen and solution temperature logging
- In each cell (one crop at one stage), dissolved oxygen and solution temperature are logged every 10 minutes in two tanks:
  - one stopped (6 h) channel's tank;
  - its paired control channel's tank.
- Which pair is logged is chosen by the random draw.
- This replaces TP-29's "in the tank". This is Claude's recommended, cheaper variant [CL], approved under DR-132.

## A3. Scorer agreement
- A fixed quarter of the plants in each cell is chosen by the random draw. Scorer B scores that quarter at the 6 h point and at the 2 h after-restart point, without seeing Scorer A's scores.
- **Reported:** the share of plants where the two scores are equal, and the share where they differ by more than one point. There is no pass mark.
- The decision uses Scorer A's scores, as TP-29 says. Scorer B's subset scores are used only for the decoy rescoring that TP-29 already provides for.

## A4. What the lettuce shakedown counts as
- The lettuce shakedown (39 channels: 13 per stage x 3 stages, one planting) counts as lettuce's first campaign only if nothing in TP-29 or this amendment changes after it.
- "Nothing changes" includes the tray build, which must match the approved tray specification (see the open item below).
- If anything changes, the shakedown is reported in full as a shakedown only, and lettuce runs again in campaign 1.

## Not changed
These all stand as written in TP-29:
- treatments, stop times, scoring scale and times;
- root and growth measures;
- blinding, decoy, pass rule, verdicts, extension rule;
- fail consequences, maturity rule.

## Found while freezing this (not an amendment)
TP-29 requires channels "in the same material and slope, with the same draining fall back to the tank and the same solution recipe and flow rate" as D-300. No drawing or record gives the tray's root-zone specification:
- channel profile and depth;
- length;
- slope;
- material;
- flow per tray;
- plant spacing per crop.

D-300 says only that "trays are open channels". OI-529 is opened for this. Until it is closed, a bench tray cannot claim to match the design. So under A4, the shakedown can be a shakedown only.
