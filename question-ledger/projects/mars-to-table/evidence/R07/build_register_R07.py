import json,csv
M=json.load(open('match_EA.json'))
S501="D-501 is the digester and residue-oxidation sheet (BR-C1, PR-C1, TOX-C1, NIT-C1): no oxygen stream, urine, UPPA, BCR, HTC-C1 or WC-C1 rows exist"
S511="D-511 has a machine-use table (dishes using each machine, busy hours per sol) and 11.8 kWh per sol of galley energy; no yield ratios and no kWh-per-meal table"
S512="D-512 lists 17 machines by kW (no kVA or power factor); every machine on at once 28.7 kW, 13.5 kW with power manager PM-GAL-C1, average over a sol 0.48 kW"
S610="D-610's escape table is in mmHg and minutes: inspired O2 79.1 to 179.8 mmHg, 23.0 to 53.8 min, margins 0.96 to 2.24 (rechecked: margin = duration / 24.0 min route, all rows agree)"
S611="D-611's design point is 36% O2 at 56.5 kPa (design 75.0 kPa max, proof 112.5, ultimate 150.0); no 14.7 psia, 8.0 psia or 38% values"
S611T="D-611's time-to-floor table is real but its values are 10 mm hole: about 440 / 2,250 / 34 min; 25 mm: 70 / 360 / 5.5; 100 mm: 4.5 / 22 / 0.35. Rows scale with volume and hole area as they should"
S612="D-612 is for case A, 56.5 kPa and 34% O2: O2 alarms near 33.4 to 34.8%, CO2 in mmHg (alarm 2.00 to 2.35, trip 2.50 to 2.85, limit 3 mmHg for 1 h), no humidity, trace-contaminant, radiation or obscuration rows"
S620="D-620 uses fixed fine water mist with de-energize; D-611 bars CO2 or inert-gas discharge where crew wear filtering masks; no CO2 flooding, FC-C1, N2 or battery-agent quantities"
S700="D-700's egress table lists paths of 51.6 to 75.3 m and times of 9.2 to 10.0 min nominal, 19.7 to 20.5 min conservative, within the 16 and 30 min limits; note 1 says times include open-bay latency, safing and three hatch passages. No fire-size table"
NS="Not on sheet"; CD="Correct as drawn"
rows={}
for i in range(1,15): rows[i]=(NS,S501)
rows[12]=(NS,S501+"; the real dryer figures are 0.35 kW (normal) and about 1.7 kW (outage)")
rows[15]=(CD,"Counter 0.9 m and hood 2.0 m are on the sheet; 1.18 m is not (aisle 1.58 m). No error claimed")
for i in (16,17,19,22,23): rows[i]=(NS,"D-510 has no walk-in chiller, batch freezer, oven element pair, WB-C1 or refrigerator/freezer powers; the cold store CS-C1 is 0.7 x 0.8 m on D-512")
rows[18]=(NS,"Cookers are PC-C1-1 and PC-C1-2, 15 L, 2.0 kW each; no PC-C2 or 12 L")
rows[20]=(NS,"84.5 degC is on the sheet; 124 degC is not. Note 2 does state the pressure: held at 170 kPa absolute (water then boils near 115 degC)")
rows[21]=(NS,"No 18 min rice time on the sheet. The concern (cooking times at cabin pressure) is already open as HOLD 123, a timed cooking trial of all dishes")
for i in range(24,32): rows[i]=(NS,S511)
for i in (32,33,34,35,37,38,39): rows[i]=(NS,S512+"; rechecked: the kW column sums to 28.705 kW")
rows[36]=(CD,"120 V dc is on the sheet, but the galley runs on 230/400 V ac behind inverter INV-GAL-C1, so the kVA concern does not arise")
rows[40]=(CD,"CM-C2 is not on the sheet. D-600 says SIS-01 is independent of CTL-GN software, not of D-600; no self-reference")
rows[41]=(CD,"The relay path is real (Rev AC, E-081, not E-085 or S-95). It backs up SIS-01 against its own common-cause failure; it does not contradict SIS-01's independence from control software")
rows[42]=(NS,"No MP-C1 or CV-C1 relief settings on D-600")
for i in (43,44,45,46): rows[i]=(NS,S610)
for i in (47,49,52): rows[i]=(NS,"No duct differential in mm H2O, psi decay rate or 30%-at-1-atm row on D-610")
rows[48]=(NS,"No 20.9% O2 or 0.4% CO2 set points on D-610; case A runs at 34% O2 and 56.5 kPa")
rows[50]=(NS,"No 12 V, 100 Ah battery on D-610; batteries appear only as essential-bus isolators")
rows[51]=(NS,"No HOL 124 with a 2 mm hole; the design hole is 10 mm (OH-06, D-611 and D-700)")
for i in (53,54,55,56,57): rows[i]=(NS,S611)
for i in (58,59,60): rows[i]=(NS,S611T+". The audit's 0.04 h, 0.5 h and 6.0 h are not on the sheet. See side check SC-1 for a separate question about this table")
for i in (61,62,63,64): rows[i]=(NS,"D-611 tests are TP-01 to TP-10 (for example TP-01 material flammability at 56.5 kPa and 37% O2); no E-043, E-044, E-046 or E-049 test rows")
for i in range(65,74): rows[i]=(NS,S612)
for i in range(74,83): rows[i]=(NS,S620)
rows[81]=(CD,"No claim to check")
for i in range(83,92): rows[i]=(NS,S700)
rows[83]=(NS,"The 16 and 30 min limits are quoted correctly; the rows are not. "+S700)
rows[92]=(NS,"No HOL 125 spine air line value on D-700")
rows[93]=(CD,"Section A values 7.70, 6.94 and 5.09 m are on the sheet; rechecked, they imply an inside diameter of about 7.46 m, consistent with the shell")
rows[94]=(NS,"Section B vessel is 5.90 m (not 5.98) and the sheet says no upper tier: crown 4.07 m above floor, a tier needs 4.57 m. The audit's 4.97 m berth is not on the sheet")
for i in (95,96,97,98): rows[i]=(NS,"No 3.00 x 2.40 m section, 6-crew 78 m3 volume, 3.0 to 12.0 kW range or HOL 125 on D-800 (78 m3 is a spine segment on D-611)")
cross={"A":"CO2 0.4% vs 2.5 to 3.5%: neither value is on D-610 or D-612","B":"O2 20.9%, 19.5%, 15%, 30 to 38%: none on the sheets; case A is 34% O2, design point 36%","C":"14.7 to 15.2 psia and 0.5 mmHg: not on the sheets; cabin is 56.5 kPa","D":"Galley energy: the real sheets agree, D-511 11.8 kWh per sol and D-512 0.48 kW average over a 24.66 h sol (11.8 kWh)","E":"Egress speeds: the 9 m and fire-size rows are not on D-700; its real paths are 51.6 to 75.3 m with stated hatch and safing time","F":"Leak rate vs hole: the audit's values are not on D-610 or D-611; see SC-1","G":"No radiation set points on D-612","H":"No CO2 suppression on D-620","I":"D-501 has no urine, BR-C1 wet/dry or HTC-C1 rows","J":"No walk-in chiller on D-510","K":"No kVA totals on D-512; its kW total checks (28.7)"}
out=[];cnt={}
for i in range(1,99):
    c,t=rows[i]; cnt[c]=cnt.get(c,0)+1
    out.append((f"R07-{i:02d}",M[str(i)]['sheet'],c,t))
json.dump({"rows":out,"cross":cross,"counts":cnt},open('register_R07.json','w'),indent=1)
with open('register_R07.csv','w',newline='') as f:
    w=csv.writer(f); w.writerow(["ID","Sheet","Class","What the sheet says"]); w.writerows(out)
    for k,v in cross.items(): w.writerow([f"R07-X{k}","cross-sheet","Not on sheet" if k!="D" else "Correct as drawn (real values agree)",v])
print(cnt)
