"""E-336 texts for HOLD 163 and HOLD 164: minimal claims, each checked in code against the files
before any reviewer sees them (self_check below). Lesson from E-333 to E-335: every added clause was a
new claim that could be wrong; texts now carry only what is needed for P1 to P8 and is verified."""
import json, re, hashlib
SITE = "/home/claude/m2t_site2/site/assets/data/"
MAN = "/home/claude/m2t_research/E071/revEI/manifest_{}.json"
calc = json.load(open("../E335/calc_164.json")); L, Hh = calc["low"], calc["high"]

E = (round((267.8 + L["rise"]) * 8.76, 0), round((267.8 + Hh["rise"]) * 8.76, 0))
S = (round(1386 * (267.8 + L["rise"]) / 267.8, 0), round(1488 * (267.8 + Hh["rise"]) / 267.8, 0))
T = {
 "163": {
  "register": "First habitat connector: length, route, structure and interface",
  "sheets": ["D-400"],
  "open_item": "OI-278: INTERFACE CONTROL SHEETS (one per by-others connection)",
  "P1": "Length (m), route, pressure structure, owner and interface values of the connector from HT-SP-01 to the habitat. The HT-SP-01 hatch size is HOLD 93.",
  "P2": "Sets the walk between the habitat and the food system. D-400 draws the connector 'about 20 m' with no source (E-332 F2).",
  "P3": "No range on record. REQ-026 limits the walk (farthest working point at most 330 m from the shelter door, at most 4 hatches) and the evacuation time (target 16 min, limit 30 min); the connector counts toward both.",
  "P4": "The habitat partner (work by others), agreed with Christopher.",
  "P5": "OI-278; asked for in OI-431.",
  "P6": "D-400 plan label; D-700 egress times; D-415 escape rows; E-164's cable mass, which leaves the connector length out.",
  "P7": "HOLD bubble on D-400 at the connector label, marked by others.",
  "P8": "D-700's egress formula adds a flat 20 m to every path (D-700 note 1). The note does not name it; it is taken here to be this connector [CL]. On that reading D-700's egress times and D-415's escape rows carry the connector length as unknown until it is set. D-700 note 3's respirator ratio and D-610's escape-gas margin rest on the longest fire-case route (24.0 min); they move if a longer connector makes a route through it the longest."},
 "164": {
  "register": "Earth twin loads and cooling re-sized for the bigger crop plan (DR-87)",
  "sheets": ["D-202", "D-409"],
  "open_item": "OI-433 (new): EARTH TWIN LOADS AND COOLING RE-SIZE",
  "P1": "Food-system design load (kW), chiller duty (kW), chiller size and count, and site service (kW) for the Earth twin after DR-87. Solar sizing is HOLD 83; chiller selection is HOLD 119.",
  "P2": "D-202 (272.7 kW connected) and D-409 (duty 275.5 kW, three 137.8 kW chillers) are on E-138's loads from before DR-87. On the printed values two chillers carry 275.6 kW, 0.1 kW above the duty, so any rise above 0.1 kW leaves no spare chiller.",
  "P3": (f"Rise in heat to reject {L['rise']} to {Hh['rise']} kW [CL]: the low end is E-213's design power rise for DR-87 "
         f"(283.4 - 267.8); the high end is a pessimistic guess, 7.5% (E-213's crop-light rise) of E-138's 275.5 kW duty. "
         f"Duty {L['duty']} to {Hh['duty']} kW, so each of three chillers needs {L['per_chiller_two_of_three']} to "
         f"{Hh['per_chiller_two_of_three']} kW for two to carry it. At D-202's 100.6 kW chiller power and the same "
         f"efficiency: chiller power {L['chiller_power']} to {Hh['chiller_power']} kW, condenser heat {L['condenser_heat']} "
         f"to {Hh['condenser_heat']} kW (D-409: 376.1), site load {L['site']} to {Hh['site']} kW (D-202: 388.6), other "
         "loads unchanged [CL] (the harvest re-size is HOLD 156). A first scaling, not E-138's rerun."),
  "P4": "Claude reruns E-138's method on the DR-87 loads (E-213); Christopher decides chiller count and service size; chiller makers for the selection (HOLD 119).",
  "P5": "OI-433 (new), part of DR-87's follow-on work (OI-262).",
  "P6": "D-202's design load, design energy and solar-to-match-design rows, chiller and site load rows and notes; D-409's chiller table, condenser heat, site load and notes; D-402's cooling rows. Whether D-202's target and survival rows change is for the re-size to say.",
  "P7": "HOLD bubble beside D-202's load table and D-409's chiller table; their values stay at E-138's until re-sized.",
  "P8": (f"Until re-sized, any Earth twin figure taken from D-202 or D-409 carries: duty {L['duty']} to {Hh['duty']} kW; site load {L['site']} to {Hh['site']} kW; design energy {E[0]:,.0f} to {E[1]:,.0f} MWh a year and solar to match it {S[0]:,.0f} to {S[1]:,.0f} kWp (D-202: 2,346 MWh, 1,386 to 1,488 kWp, scaled with the 267.8 kW design row by the same rise [CL]).")}}

# ---- self check: every quoted record fact, in code ----------------------------------------------
def texts(s): return [t["text"] for t in json.load(open(MAN.format(s)))["texts"]]
def has(s, pat): return any(re.search(pat, t) for t in texts(s))
cat = json.load(open(SITE + "catalog.json")); dec = {d["id"]: d for d in json.load(open(SITE + "decisions.json"))}
def row(tab, i): return next(r for r in (cat[tab]["rows"] if isinstance(cat[tab], dict) else cat[tab]) if r[0] == i)
hold = dict((n, t) for n, t in json.load(open("../E333/E333_holds_rev_EH.json")))
rep = {x["id"]: x["text"] for x in json.load(open(SITE + "reports.json"))}
checks = [
 ("D-400 about 20 m, no source", has("D-400", r"about 20 m")),
 ("E-332 F2 is the 20 m finding", "F2" in rep["E-332"] and "20 m" in rep["E-332"]),
 ("REQ-026 330 m, 4 hatches, 16/30 min", all(k in row("Requirements", "REQ-026")[1] for k in ("330 m", "at most 4 hatches", "16 min", "limit 30 min"))),
 ("HOLD 93 is HT-SP-01", "HT-SP-01" in hold[93]),
 ("OI-278 interface control sheets", "INTERFACE CONTROL" in row("OpenItems", "OI-278")[1]),
 ("OI-431 asks for connector hold", "first habitat connector" in row("OpenItems", "OI-431")[1]),
 ("D-700 note: + 20 m", has("D-700", r"x 1\.3 \+ 20 m")),
 ("D-700 longest 24.0 min conservative", has("D-700", r"longest is 24\.0 min conservative")),
 ("D-415 escape rows", has("D-415", r"Slowest escape with a tray dropped")),
 ("D-202 272.7 / 267.8 / 100.6 / 388.6", all(has("D-202", p) for p in (r"^272\.7$", r"^267\.8$", r"^100\.6$", r"^388\.6$"))),
 ("D-409 275.5, 137.8, 376.1", all(has("D-409", p) for p in (r"275\.5", r"137\.8", r"^376\.1$"))),
 ("2 x 137.8 - 275.5 = 0.1", abs(2 * 137.8 - 275.5 - 0.1) < 1e-9),
 ("E-213 283.4 and +7.5% light", "283.4" in rep["E-213"] and "+7.5%" in rep["E-213"]),
 ("DR-87 follow-on is OI-262", "OI-262" in dec["DR-87"]["text"]),
 ("HOLD 83 solar, 119 chiller selection", "solar" in hold[83].lower() and "Chiller selection" in hold[119]),
 ("D-202 solar to match design energy row", has("D-202", r"Solar to match design energy")),
 ("D-402 cooling rows", has("D-402", r"dry cooler bank")),
 ("D-202 2,346 MWh = 267.8 x 8.76", has("D-202", r"^2,346$") and round(267.8 * 8.76) == 2346),
 ("D-202 solar 1,386 to 1,488", has("D-202", r"^1,386 to 1,488$")),
 ("D-700 note 3 respirator on longest route", has("D-700", r"3\.75 times the longest route")),
 ("D-610 escape gas margin on 24.0 min route", has("D-610", r"margin at least 1\.5 on the 24\.0 min route")),
 ("E-164 connector length not counted", "connector length outside the spine is still not counted" in rep["E-164"]),
 ("HOLD 156 harvest re-size", "Harvest" in hold[156]),
 ("arith", abs(L["duty"] + L["chiller_power"] - L["condenser_heat"]) < 0.051 and abs(Hh["duty"] + Hh["chiller_power"] - Hh["condenser_heat"]) < 0.051
          and abs(388.6 + L["rise"] + L["chiller_power"] - 100.6 - L["site"]) < 0.051 and abs(388.6 + Hh["rise"] + Hh["chiller_power"] - 100.6 - Hh["site"]) < 0.051),
]
bad = [c for c, ok in checks if not ok]
print("self-check:", "PASS" if not bad else f"FAIL {bad}")
assert not bad
json.dump(T, open("holds_E336.json", "w"), indent=1, ensure_ascii=False)
json.dump([c for c, _ in checks], open("self_check_E336.json", "w"), indent=1)
for f in ("holds_E336.json", "self_check_E336.json", "write_minimal.py"):
    print(f, hashlib.sha256(open(f, "rb").read()).hexdigest()[:12])
