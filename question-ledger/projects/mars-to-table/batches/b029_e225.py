"""Release E-225 (2026-12-01): stay length per setting decided (DR-90: Mars 500 sols; Moon the same 513.75 days, written in
days; Earth twin by test campaign). Answers that stated the Moon in sols or as 500 days are restated; Q-1681 and Q-1703 are
reconfirmed after the CQ-04 text changed again; Q-1739 is restated after import_reviews.py changed (it now stamps the review
on the carried copy of an unchanged answer too)."""
import json
from helpers import *
Y("Q-0015","The objectives are written as requirements with numbers: crew of 15 (REQ-001), at least half of calories grown (REQ-003; DR-87 sets 52.5% of the menu with EVA days), 500 sols on Mars (REQ-002) and the same 513.75 days on the Moon in three crew shifts of about 171 days (DR-28, DR-90), nutrition standard Jy (DR-06).",["REQ-001","REQ-003","DR-87","REQ-002","DR-28","DR-90"],"E2","If an objective is found without a number or a source.")
Y("Q-0024","The mission is 500 sols (513.75 days) on Mars (REQ-002) and the same 513.75 days on the Moon, written in Earth days and run as three crew shifts of about 171.2 days (DR-28, DR-29, DR-90); the Earth twin runs by test campaign (DR-90).",["REQ-002","DR-28","DR-29","DR-90"],"E2","If a page or model is found using another duration for either base.")
Y("Q-0343","It is: at least 52.5% of calories grown for 15 crew over 500 sols on Mars or the same 513.75 days on the Moon, to nutrition standard Jy (DR-06, DR-87, REQ-003, DR-90).",["DR-06","DR-87","REQ-003","DR-90"],"E2","If a later release or review shows the cited record is wrong or incomplete.")
Y("CQ-04","The stays are stated one way: 500 sols (513.75 days) on Mars and the same 513.75 days on the Moon, never sols for the Moon (DR-90); E-223 and E-225 corrected the pages, claims data and this question's text, and E-225's checker found no other statement.",["DR-90","E-223","E-225"],"E2","If a page states either stay another way.")
N("Q-2504","Crew (15, REQ-001) and stay lengths (REQ-002, DR-90) are fixed, but no audit confirms every balance uses them; E-147 totals chemicals over 500 days, not 513.75 (E-225).",["MI"],"OI-297",["REQ-001","DR-90","E-225"])
Y("Q-1739","No, for the reviews that exist: each blind packet carries planted wrong answers, and a packet is accepted only if every one is caught (364 of 365 caught through P066; P027 rejected for its one miss). Human reviews have no such check yet.",["question-ledger/projects/mars-to-table/reviews/log/P066.json","question-ledger/tools/import_reviews.py"],"E2","If a reviewer's agree verdicts are accepted without the decoy check, or a human review path is added without one.")
OUT[-1]["answer"] = "No"   # Q-1739 is a problem question (polarity list): No is the satisfied answer
for q in ("Q-1681", "Q-1703"):
    h = json.load(open(f"../answers/{q}.json"))["history"][-1]
    Y(q, h["basis"], h["evidence"], h["maturity"], h["reopen_if"], h.get("facts", []))
emit("b029_e225.jsonl")
