"""E-374: build draw_ey.py from Rev EX by exact, counted replacements (HOLD 152: room air on the bigger crop plan)."""
import os, shutil
os.chdir("/home/claude/m2t_research/E071")
shutil.copy("draw_ex.py", "draw_ey.py"); shutil.copy("d311_section_dy.py", "d311_section_ey.py")
def rep(fn, old, new, count=1):
    s = open(fn).read(); n = s.count(old); assert n == count, (fn, old[:70], n); open(fn, "w").write(s.replace(old, new))
F = "draw_ey.py"; S = "d311_section_ey.py"
rep(F, 'REV = "EX"', 'REV = "EY"')
rep(F, '("EX", "2026-12-10", "Residue loop sheets on the bigger plan; HOLD 158 resolved (E-373)")',
       '("EX", "2026-12-10", "Residue loop sheets on the bigger plan; HOLD 158 resolved (E-373)"), ("EY", "2026-12-10", "Room air sheet on the bigger plan; HOLD 152 resolved (E-374)")')
rep(F, 'exec(open("d311_section_dy.py").read())', 'exec(open("d311_section_ey.py").read())')
for f in ("inputs_frozen.json", "knockon_results.json", "results_E188.json"): rep(S, f'"../E188/{f}"', f'"../E374/p10/E188/{f}"')
rep(S, 'sh = S("D-311"); ', 'sh = S("D-311"); resolved_new(sh, _H152, "(E-374): bigger crop plan, see D-311"); ')
rep(F, 'EARLIER_MARK = {"D-311": _H152, "D-340": _H159}', 'EARLIER_MARK = {"D-340": _H159}')
rep(F, "room air (D-311) HOLD 152;", "room air (D-311) now re-sized, HOLD 152 resolved (E-374);")
print("patched")
