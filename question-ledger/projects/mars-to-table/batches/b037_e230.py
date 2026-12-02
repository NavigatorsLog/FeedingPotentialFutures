"""Release E-230 (2026-12-02): answers updated with E-230 (P10 restatement of the mass totals, OI-270 step 1)."""
from helpers import *
N("Q-0388","Page values were relabelled in E-222 and the mass totals restated on P10 in E-230 (Moon 205.8 t, Mars 214.3 t), but per-room re-sizing (HOLD 151) and a line-by-line mass register are not done.",["CF"],"OI-270",["E-222","E-230","HOLD 151"])
N("Q-0909","P10's effects on energy, water and materials were traced (E-213, E-217) and the mass totals restated (E-230: +2.4% Moon, +2.7% Mars), but cost exists only as ESM and schedule is not tracked.",["MI"],"OI-294",["E-213","E-217","E-230"])
N("Q-1071","P10 changes were traced through OI-262 (still open) with the mass totals now restated (E-230), but some affected items are not redone (startup share, per-room re-sizing).",["MI"],"OI-262",["OI-262","E-230"])
N("Q-1365","The system mass total is restated on P10 (E-230: Moon 205.8 t, Mars 214.3 t, by element line), but the complete budget with every line's boundary, source, maturity and uncertainty is not documented.",["MI"],"OI-270",["E-230"])
N("Q-1888","The mass estimate is a desk restatement (E-230, maturity 1) with stand-in switchboard weights (E-156) and power hardware not re-sized for P10; it is not confirmed.",["NT"],"OI-270",["E-230","E-156"])
N("Q-2018","Mass boundaries are consistent within the ESM model, and E-230 restates the totals on one P10 basis with food carried (DR-91 margin) kept outside the boundary, but totals across older documents are not reconciled line by line.",["CF"],"OI-270",["E-230"])
emit("b037_e230.jsonl")
