"""E-488 drawing check: are the open findings of the 2026-12-21 review fixed on the sheets? Reads tags, line ids and texts from a build's manifests, never the drawing program. Usage: check_drawings_E488.py BUILD_DIR"""
import json, sys, os, re
D = sys.argv[1]; M = {}
def m(s):
    if s not in M: M[s] = json.load(open(os.path.join(D, f"manifest_{s}.json"), encoding="utf-8"))
    return M[s]
ids = lambda s: [l.get("id") for l in m(s)["lines"] if l.get("id")]
tags = lambda s: {x.get("tag") for x in m(s)["symbols"]}
T = lambda s: [t["text"] for t in m(s)["texts"]]
txt = lambda s: " ".join(T(s))
has = lambda s, *w: all(x in txt(s) for x in w)
no = lambda s, *w: all(x not in txt(s) for x in w)
r = {}
r["F5 G4 on two feeders that fit the named breakers"] = {"E-G4-01", "E-G4-04"} <= set(ids("D-200")) and has("D-200", "PNL-G4 has the top row twice") and has("D-205", "E-G4-04", "350") and "700" not in T("D-205") and has("D-206", "six ComPacT", "1.86") and has("D-207", "350 A to 600 A")
cw = lambda s: set(ids(s)) & {f"CW-Gn-{k}" for k in (15, 16, 17, 18)}
r["F6 cold-plate lines have one number each and join D-320"] = cw("D-320") == {"CW-Gn-15", "CW-Gn-16", "CW-Gn-17", "CW-Gn-18"} and cw("D-311") == {"CW-Gn-15", "CW-Gn-16"} and has("D-311", "half loop B alike: CW-Gn-17, CW-Gn-18") and {"CW-Gn-21", "CW-Gn-22", "CW-Gn-23"} <= set(ids("D-320")) and "D-311" in T("D-320")
r["F8 thermal-mass loop carried to line list, panel and shed list"] = has("D-300", "W-TM-Gn-01", "OI-547") and has("D-200", "P-TM-Gn", "UV-TM-Gn") and has("D-210", "P-TM-Gn")
r["F9 twin supplies 4 degC"] = has("D-409", "chilled water header, 4 degC supply", "2.52") and no("D-409", "10 degC supply", "HOLD 120")
r["F12 Mars power sheet on today's loads"] = has("D-203", "291.0 to 296.1", "325.2 / 344.4") and no("D-203", "326.7")
r["F13 resolved holds no longer used as open"] = no("D-202", "HOLD 156") and no("D-302", "HOLD 154") and no("D-501", "HOLD 158", "6.88 kg/d")
r["F14 bay size printed as numbers"] = has("D-210", "1.3 x 1.19 x 1.6") and no("D-210", "s x p x i")
r["F15 battery time described one way"] = has("D-210", "about 1.3 h on one unit or 2.6 h on both", "about 25 min") and has("D-003", "at least 1 h on one unit alone") and no("D-003", "whole bus for one hour")
r["F16 safety feeders sized or held"] = has("D-210", "HOLD 184")
r["F17 devices drawn in circuit"] = {"K-LED2-Gn", "K-BM-Gn-A", "K-BM-Gn-B", "K-HTR-Gn"} <= tags("D-200") and "HTR-EB-01" in tags("D-210") and "E-EB-01" in ids("D-210")
r["F20 one tag, one item"] = "E-ATS-01" not in ids("D-202") and "RAD-EM-01" in txt("D-401") and no("D-401", "RAD-EM-M1") and "E-TX-01" not in ids("D-204") and no("D-620", "F-ET-Gn")
r["F22 galley water agrees on three sheets"] = has("D-300", "154") and has("D-301", "154 kg/d") and has("D-511", "158 L of water") and no("D-301", "109 kg/d")
r["F23 one radiator area"] = has("D-100", "813 to 1,473") and has("D-403", "813 to 1,473") and no("D-100", "767 to 1,390")
r["F27 dimming goes to the controllers that dim"] = has("D-512", "asks each CTL-Gn") and no("D-512", "CTL-PCS-01")
r["F28 twin heat includes the commons"] = has("D-409", "296.1") and has("D-402", "296.1") and no("D-402", "283.4")
r["F30 earlier-plan figures updated or labelled"] = has("D-800", "2,787 A", "plan of E-139") and has("D-415", "2.92") and has("D-410", "per lit crop area, E-485") and has("D-402", "earlier plan; 86.7")
r["F31 pairs of numbers agree"] = no("D-302", "60 min", "10 bins") and no("D-301", "9.4 d", "2,290") and no("D-204", "81 to 84%") and has("D-210", "977 A") and no("D-210", "935 A") and has("D-200", "754 A") and no("D-200", "720 A") and no("D-414", "2.71")
r["F32 housekeeping"] = has("D-002", "101 to 154", "361 to 364", "401 to 432") and has("D-001", "AWG, kcmil", "fluoropolymer wire insulation") and has("D-300", "HOLD 183") and has("D-512", "Full Belly Project open design)")
r["A9, A10 tolerances and spine movement stated on D-400"] = has("D-400", "no tolerances are set", "72 mm", "114 mm")
r["E-478 leftover: D-206 cabinets stand where the section puts them"] = has("D-206", "cabinets drawn where the section puts them")
print(json.dumps(r, indent=1)); print("ALL" if all(r.values()) else "NOT ALL"); print("failed on this set:", len([k for k in r if not r[k]]), "of", len(r))
