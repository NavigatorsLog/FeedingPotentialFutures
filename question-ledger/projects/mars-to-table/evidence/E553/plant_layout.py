"""E-553: the control and three planted faults for judge553.py. AI safety gate not yet passed; human review required (DR-25)."""
import json, copy
A = json.load(open("sp_4.json"))
def w(n, f): B = copy.deepcopy(A); f(B); json.dump(B, open(n, "w"))
def no_drain(B): B["things"] = [t for t in B["things"] if t["id"] != "FC-SP-09D"]
def over_board(B):
    I = json.load(open("inputs_E553.json"))["boards_x"]["v"]; x0, x1, s = list(I.values())[1]
    t = next(t for t in B["things"] if t["id"] == "FC-SP-08"); t["c"] = [(x0 + x1) / 2, t["c"][1], s * abs(t["c"][2])]
def short(B): t = next(t for t in B["things"] if t["id"] == "CD-SP-01"); t["pts"] = t["pts"][:-2]
w("p_no_drain.json", no_drain); w("p_over_board.json", over_board); w("p_short.json", short)
