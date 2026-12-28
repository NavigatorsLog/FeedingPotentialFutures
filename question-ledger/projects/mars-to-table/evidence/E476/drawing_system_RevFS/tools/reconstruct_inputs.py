"""Rebuild the small result tables whose files were lost on 2026-12-28, from the values printed on the Rev FL sheets
(and the kept reports). Every file says so. Values are only as precise as the printed ones; anything not listed here
stays a named gap, and its text is pinned from the sheet record. Usage: reconstruct_inputs.py BUILD_ROOT"""
import json,os,sys
B=sys.argv[1]; NOTE="RECONSTRUCTED 2026-12-28 [CL] from printed values on the Rev FL sheets; the original file was lost with the workspace. Printed precision only."
def W(p,d,src):
    p=os.path.join(B,p); os.makedirs(os.path.dirname(p),exist_ok=True)
    if os.path.lexists(p) and not os.path.islink(p): os.remove(p)
    if os.path.exists(p): print('kept original',p); return
    json.dump(dict({"_reconstructed":NOTE,"_source":src},**d),open(p,'w'),indent=1)
E349=json.load(open(B+'/E349/results_E349.json')); D63=json.load(open(B+'/E348/results_DR106.json')); R160=json.load(open(B+'/E348/results_E160_n10.json')); R173=json.load(open(B+'/E368/results_E173_P10.json'))
eth={'G1':(86,1.9,1.2,14,8.4,54),'G2':(89,2.0,1.2,15,8.1,42),'G3':(89,2.0,1.2,15,7.6,31),'G4':(78,1.7,1.1,13,7.4,29)}
W('E189/results_E189.json',{"H44":{g:dict(zip(("B_Qs_m3_h","B_charge_kg","B_carbon_kg","B_fan_W","B_ppb_peak_with_exchange","A_ppb_peak"),v)) for g,v in eth.items()}},"D-311, ethylene filter table")
half={1,3,8,9}; W('E137/results_E137.json',{"R1":{"register":[{"law":"g^0.5" if i in half else "g^1.0","moon_vs_mars":0.66 if i in half else 0.44,"earth_vs_mars":1.63 if i in half else 2.64} for i in range(10)]}},"D-405, gravity register")
W('E149/results_E149.json',{"R1":{"G1_spare_m2":0.8,"control_commons_spare_m2":1.89},"R2":{"rooms":{"G1":{"harvests_per_day":2.22,"one_way_m":0.0,"round_trip_min":0.0},"G2":{"harvests_per_day":2.89,"one_way_m":28.7,"hatches_one_way":3,"round_trip_min":3.43,"min_per_day":9.9},"G3":{"harvests_per_day":2.70,"one_way_m":28.7,"hatches_one_way":3,"round_trip_min":3.43,"min_per_day":9.3},"G4":{"harvests_per_day":2.44,"one_way_m":40.0,"hatches_one_way":4,"round_trip_min":4.67,"min_per_day":11.4}},"carry_min_per_day":30.6,"e132_allowance_min_per_day":102.4},"R4":{"modules":{"slowest":{"nominal_min":9.64,"conservative_min":20.68}}}},"D-415, both tables")
cargo=[("Starship cargo (SpaceX)",100,8.0,True),("NASA HLS cargo landing",15,6.3,False),("Blue Moon MK2 cargo, reusable",20,6.3,False),("Blue Moon MK2 cargo, one way",30,6.3,False),("Blue Moon MK1",3,None,False),("ESA Argonaut",1.5,None,False),("CLPS lander, Moon Base Phase 1",2,None,False),("CLPS lander, Phase 2",5,None,False),("CLPS lander, Phase 3",8,None,False)]
W('E131/results_E131.json',{"R2":[dict(vehicle=a,cargo_t=b,usable_D_m=c,native_vessels_fly=d) for a,b,c,d in cargo],"R3":{"baseline_area_per_vessel_m2":116.2,"each_vessel_t":[5.7,8.4]},"R4":[{"PIO2_mmHg":128.1},{"PIO2_mmHg":128.1},{"PIO2_mmHg":127.3,"shell_thickness_ratio":1.06},{"PIO2_mmHg":149.7,"shell_thickness_ratio":1.53}],"R5":{"I_at_120V_A":2232,"feeder_mass_ratio_120_vs_160":1.78},"R6":{"area_m2":4.3,"mass_kg":[None,387]},"R7":{"area_m2":2.55,"outfit_kg":[None,193],"power_kW":1.5}},"D-800 tables")
W('E139/results_E139.json',{"R1":{"resized":{"D_out_m":5.9,"R_in_m":2.799,"floor_width_m":4.98,"crown_m":4.07,"area_per_vessel_m2":67.5,"vessels_needed":7,"shell_change_pct":[-9.97]}}},"D-800 and the E-139 report; R_in from the 0.151 m wall of E-112, checked against the printed floor and crown")
W('E140/results_E140.json',{"R1":{"L_max_m":8.40},"R2":{"floor_below_axis_m":1.67,"floor_width_m":4.50,"check_full_length_tier":{"vessels":6}},"R3":{"with_tier":{"vessels":14,"mass_t":4.4},"no_tier":{"vessels":18,"mass_t":3.6},"commons_vessels":4,"spine_segments":4},"R6":{"landings_with_tier":22,"landings_no_tier":26}},"D-800 Section C")
W('E180/results_DR69.json',{"rows":{},"feeders":{}},"both tables are replaced by the kept E-344 values in the program")
W('E181/results_DR70.json',{"enclosure_added_kg":0.0},"D-205 prints only the sum with E-158 and E-182 (3,792 kg); the whole sum is carried in E-158")
W('E182/results_impl_E182.json',{"added_kg":0.0},"see results_DR70.json")
W('E158/results_E158.json',{"R5":{"final_kg":3792.0}},"D-205, switchboards row (sum of E-158, E-181 and E-182)")
bat=2*D63["pack_kg_each"]; bays=2*R160["R4"]["kg_each"]["moon"]; al=1265.6
W('E156/results_E156.json',{"items_kg":{"ride_through_converters":{"kg":544},"bond_straps":{"kg":14},"transmission_cable":{"kg":4438},"base_station":{"kg":697},"switchgear":{"kg":0.0},"ride_through_batteries":{"kg":0.0},"habitat_cable":{"kg":0.0}},"moon|B2":{"hardware_kg":15556-3792-bat-bays-E349["converters_added_kg_P10"]-al,"losses":{"thermal_t":2.9}}},"D-205, electrical mass table; items the sheet does not print are 0 and the total is set to the printed 15,556 kg")
W('E156/results_DR61.json',{"fleet_t":44.0,"power_share_removed_t":20.7},"D-205, cost table")
W('E168/results_E168.json',{"R3":{"moon":{"row_t":0.5}}},"D-205, spine fan coils row (sum of E-168 and E-169)")
W('E169/results_E169.json',{"R6":{"moon":{"delta_t":0.0}}},"see results_E168.json")
W('E172/results_E172.json',{"R4":{"worst_t":0.6-R173["R3"]["added_t"]}},"D-205, emergency loop row less the kept E-173 value")
def opt(m,e,b,lost,bad,kg): return {"option":{"MDP":m,"ESB2":e,"BKP2_entry":b},"R1":{"pass_":True},"R2":{"pass_":not lost,"rooms_lost":[0]*lost},"R3":{"cabinets":dict({"MDP":{"pass":not bad}},**({"C1":{"pass":False}} if bad==2 else {}))},"R4_kg":kg}
W('E151/results_E151.json',{"options":{"A":opt("SP1","SP1","habitat end",4,1,916.1),"B":opt("SP1","SP3","habitat end",4,1,1369.6),"C":opt("SP1","SP3","far end",0,1,1119.6),"D":opt("SP2","SP3","far end",1,1,1245.1),"F":opt("SP1","C1","habitat end",4,2,1067.5)}},"D-206, layouts table")
W('E151/asdrawn_C.json',{"options":{"C_as_drawn":opt("SP1","SP3","far end",0,0,1176.7)}},"D-206, layouts table")
W('E151/asdrawn/inputs_frozen.json',{"spine":{"r_room_m":1.620378,"len_m":26.1},"segments":{"SP1":[0.0,8.7],"SP2":[8.7,17.4],"SP3":[17.4,26.1]}},"D-206, section check; D-400")
fz=[("SP1",0,1,"G2 G3 G4","G1"),("SP2",1,1,"G1 G4","G2 G3"),("SP3",1,0,"G1 G2 G3","G4"),("G1",1,1,"G2 G3 G4","G1"),("G2",1,1,"G1 G3 G4","G2"),("G3",1,1,"G1 G2 G4","G3"),("G4",1,1,"G1 G2 G3","G4"),("C1",1,1,"G1 G2 G3 G4","")]
p=B+'/E151/fire_C_as_drawn.json'
if not os.path.islink(p): json.dump([dict(zone=a,ESB01_live=bool(b),ESB02_live=bool(c),fed=d.split(),inside_or_hatch_in_zone=e.split(),_reconstructed=NOTE) for a,b,c,d,e in fz],open(p,'w'),indent=1)
nx={"MDP-01 bus":8518,"ESB-01 bus":8518,"ESB-02 bus":8518,"module feeder far end":8518}; nm={k:5529 for k in nx}
W('E154/rerun_e153/results_E153_rerun.json',{"max":{"nodes":nx,"Is_A":4582},"min":{"nodes":nm,"Is_A":2577}},"D-207, fault currents")
rl=[("R-MDP-02 (bus feeder to ATS-01)",1600,2131,.1),("R-MDP-08 (bus feeder to ATS-02)",1600,2131,.1),("R-MDP-01 (main)",4000,None,.2),("R-BKP-01 (backup feeder to ATS-01)",1600,1571,.1),("R-BKP-02 (backup feeder to ATS-02)",1600,1571,.1)]
W('E154/rerun_e153/settings_E153_rerun.json',{"relays":[dict(relay=a,long_time_pickup_A=b,short_time_pickup_A=c,delay_s=d) for a,b,c,d in rl]},"D-207, protection relays")
print('written')
