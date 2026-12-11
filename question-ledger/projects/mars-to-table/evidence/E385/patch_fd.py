"""Rev FD (E-385): battery mode switching K-BM-Gn on D-210; HOLD 165 resolved."""
src = open("draw_fc.py").read(); n = 0
def rep(a, b, count=1):
    global src, n
    assert src.count(a) == count, (a[:90], src.count(a)); src = src.replace(a, b); n += 1
IT = "Battery mode switching and control logic (DR-124)"
rep('REV = "FC"', 'REV = "FD"')
rep(f'sh.hold(7.5, 3.28, "{IT}", "OI-521")', f'resolved_new(sh, "{IT}", "(E-385): K-BM-Gn-A and -B, see D-210 notes"); sh.t(7.5, 3.28, "E-385", size=6, role="ref", va="center", src=["E-385"])')
a = src[src.index('  (f"Battery mode (DR-124): with MDP-01'):]; a = a[:a.index('["E-383"]),') + len('["E-383"]),')]
rep(a, '''  (f"Battery mode (DR-124, E-385): normally closed K-BM-Gn-A and -B stop the fans and coolant pumps only on a CTL-Gn command with a hardwired permissive (both ATS 'no source', K-LED-Gn open); P-NS-Gn runs; HTR-Gn to 12 degC.", ["E-383", "E-385"]),''')
rep('("FC", "2026-12-11", "Battery mode after loss of both sources on D-210; HOLD 165 (DR-124, E-384)")]', '("FC", "2026-12-11", "Battery mode after loss of both sources on D-210; HOLD 165 (DR-124, E-384)"), ("FD", "2026-12-11", "Battery mode switching K-BM-Gn on D-210; HOLD 165 resolved (E-385)")]')
open("draw_fd.py", "w").write(src); print("replacements", n)
