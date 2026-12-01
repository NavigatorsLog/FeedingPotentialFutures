"""Answers re-recorded for release E-222 whose cited requirement or source rows changed in E-222."""
from helpers import *
N("Q-0373","Operational requirements come from the challenge (REQ-001 crew, REQ-007 work week, REQ-009 fail-safe on power loss, REQ-013 operating phases); the 14-day unattended rule (REQ-026) is only proposed and REQ-025 is a design baseline, so environmental requirements are incomplete.",["MI"],"OI-284",["REQ-001","REQ-009","REQ-013","REQ-026"])
N("Q-0413","SR28 is held as a third-party SQLite mirror (SRC-155), not in original form; other preservation is off the repository.",["ME"],"OI-283",["SRC-155"])
N("Q-0873","Not cleanly: the requirements table also holds design baselines (REQ-025, REQ-027, REQ-028, REQ-034); E-222 flags them in their notes, but they are not yet separated.",["CT"],"OI-284",["REQ-025","REQ-028","REQ-034","E-222"])
N("Q-0885","Requirements are updated only when someone finds them stale (E-222 marked REQ-028 superseded and gave REQ-032 DR-87's basis after a reviewer flagged them); there is no periodic reassessment.",["ND"],"OI-274",["REQ-028","REQ-032","E-222"])
emit("b013_e222.jsonl")
