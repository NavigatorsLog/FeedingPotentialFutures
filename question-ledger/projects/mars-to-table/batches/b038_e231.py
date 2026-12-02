"""Release E-231 (2026-12-02): six answers restated with E-231, which replaces E-230 after blind review P079
(old starting chain and power charged twice). Q-2018's basis no longer calls the restatement one consistent basis."""
from helpers import *
N("Q-0388","Page values were relabelled in E-222 and the mass totals restated on P10 in E-231 (Moon 204.8 t, Mars 213.4 t, replacing E-230), but per-room re-sizing (HOLD 151), hardware added after E-181 and a line-by-line mass register are not done.",["CF"],"OI-270",["E-222","E-231","HOLD 151"])
N("Q-0909","P10's effects on energy, water and materials were traced (E-213, E-217) and the mass totals restated (E-231: +1.8% Moon, +2.1% Mars), but cost exists only as ESM and schedule is not tracked.",["MI"],"OI-294",["E-213","E-217","E-231"])
N("Q-1071","P10 changes were traced through OI-262 (still open) with the mass totals now restated (E-231), but some affected items are not redone (startup share, per-room re-sizing).",["MI"],"OI-262",["OI-262","E-231"])
N("Q-1365","The system mass total is restated on P10 by element line (E-231: Moon 204.8 t, Mars 213.4 t), but hardware added after E-181 is not costed and the complete budget with every line's boundary, source, maturity and uncertainty is not documented.",["MI"],"OI-270",["E-231"])
N("Q-1888","The mass estimate is a desk restatement (E-231, maturity 1) that already needed one correction (E-230 was about 1 t high), leaves post-E-181 hardware uncosted and uses stand-in converters and battery packs (HOLD 135); it is not confirmed.",["NT"],"OI-270",["E-231","E-230"])
N("Q-2018","Mass boundaries are not shown consistent across alternatives: the totals rest on a chain of incremental changes (E-157 to E-181, then E-231 for P10) that already needed correction (E-230), and post-E-181 hardware is outside it; only food carried (DR-91 margin) is set clearly outside the ESM boundary.",["CF"],"OI-270",["E-231","E-230"])
emit("b038_e231.jsonl")
