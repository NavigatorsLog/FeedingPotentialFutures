"""E-519 F13b: E-503's end-beam check with other rack positions. Usage: python3 endbeam_E519.py now|D2 OUT.json"""
import os, sys
E = "/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence/E503"; which, outf = sys.argv[1], os.path.abspath(sys.argv[2]); os.chdir(E); sys.path.insert(0, E); sys.dont_write_bytecode = True
import run_E503 as M
if which == "D2": M.ROWS, M.W2 = [-3.30, -1.106, -1.104, 1.104, 1.106, 3.30], .03        # feet stand on the post lines
sys.argv = ["run_E503_A3.py", outf]; exec(compile(open("run_E503_A3.py").read(), "run_E503_A3.py", "exec"))
