import json,os,sys
os.environ["M2T_ROOT"]="/home/claude/feedingpotentialfutures"; sys.path.insert(0,'.'); import check_room_numbers as c
A="E205.SB_DR82.avg_kW"; S=[]
def s(at,says): S.append(dict(at=at if isinstance(at,list) else [at],says=says))
R="E188k.K1[g].share"; ro="e062.partB.modules[g].resid_shed_kW"; cp="e062.partB.modules[g].A.R2_capacity_kW"; nl="e062.partA.modules[g].nonlight_design"
s("D-200","running {lo(lambda g: E188k.K1[g]['share'])|.0%} to {hi(lambda g: E188k.K1[g]['share'])|.0%} of it, a start at most {max(E188k.K2['E-G4-02']['start_A'], E188k.K2['E-G3-02']['start_A'])|.0f} A per feeder, bus restart about {E188k.K3.drive.A|.0f} A")
s(["D-201","D-202"],"Food system connected design load (kW) {E205.SB_DR82.avg_kW|.1f}")
s("D-202","Steady load, design (kW) {E049.rules.R2.totals.design_kW|.1f}"); s("D-202","Steady load, target (kW) {E049.rules.R2.totals.target_kW|.1f}")
s("D-203","Design load with harvest, average (kW) {E205.SB_DR82.avg_kW + 2.6|.1f} to {E205.SB_DR82.avg_kW + 7.7|.1f}")
s("D-203","Peak with harvest, lights staggered / all on (kW) {E205.SB_DR82.peak_kW + 10|.1f} / {peaks_e058fmt.peak_connected + 10|.1f}")
s("D-205","MDP-01 main bus peak load (kW) {E342.kW|.1f} MDP-01 peak current (A) {E342.A|.0f}"); s("D-205","E-HAB-01 PWR-HAB MDP-01 {E342.kW|.1f} {E342.A|.0f}"); s("D-205","E-HAB-01 carries {E342.A|.0f} A")
s("D-210","whole design non-lighting load on one bus, about {bus_kW * 1000 / 160|.0f} A at 160 V")
s("D-409","kW against {E205.SB_DR82.avg_kW|.0f} kW for the food system alone (D-202): food system {E205.SB_DR82.avg_kW|.1f} + harvest 7.7")
P="{lo(lambda g: e062['partB']['modules'][g]['resid_shed_kW'])|.1f} to {hi(lambda g: e062['partB']['modules'][g]['resid_shed_kW'])|.1f} kW"; Q="{lo(lambda g: e062['partB']['modules'][g]['A']['R2_capacity_kW'])|.1f} to {hi(lambda g: e062['partB']['modules'][g]['A']['R2_capacity_kW'])|.1f} kW"; L="{lo(lambda g: e062['partA']['modules'][g]['nonlight_design'])|.0f} to {hi(lambda g: e062['partA']['modules'][g]['nonlight_design'])|.0f} kW"
s("D-600","lights off and load shed leave "+P+" against "+Q+" of remaining capacity"); s("D-600","Lights off alone would leave "+L)
s("D-803","G4's ducts are the largest, {E188.options.B.rooms.G4.day.V_m3_s / 6|.2f} m2 each way")
s(["mars.html","drawings.html"],"Crop lighting {E049.rules.R2.totals.lighting_kW|.1f} kW on average, {peaks_e058fmt.total_peak_light|.1f} kW with every light on")
s(["mars.html","drawings.html"],"must accept {E205.SB_DR82.peak_kW|.1f} kW at the staggered light schedule ({peaks_e058fmt.peak_connected|.1f} kW if every room were lit at once)")
s("drawings.html","Design load {E049.rules.R2.totals.design_kW|.1f} kW average, {peaks_e058fmt.total_peak_design|.1f} kW peak; the leaner target operation {E049.rules.R2.totals.target_kW|.1f} kW")
s("drawings.html","G4 is the heaviest at {e062.partA.modules.G4.peak_design|.1f} kW peak, G2 the lightest at {e062.partA.modules.G2.peak_design|.1f} kW")
s("drawings.html","{E205.SB_DR82.avg_kW + 2.6|.1f} to {E205.SB_DR82.avg_kW + 7.7|.1f} kW on average with harvest and {E205.SB_DR82.peak_kW + 10|.1f} kW at the staggered peak, or {peaks_e058fmt.peak_connected + 10|.1f} kW with every light on")
s("drawings.html","Main bus {E342.kW|.1f} kW peak, {E342.A|,.0f} A"); s("drawings.html","{peaks_e058fmt.total_peak_design|.1f} kW of heat at peak across the four rooms"); s("drawings.html","The habitat loop must carry about {E195.hab_total_kW|.0f} kW at peak")
s("drawings.html","G4's exchangers grow to {E195.HX.G4.duty_kW|.1f} kW each"); s("drawings.html","each room is left with "+P+" once lights are shed, against the "+Q)
s(["earth.html","drawings.html"],"carries the {E342.kW|.0f} kW bus peak"); s(["earth.html","drawings.html"],"food system {E205.SB_DR82.avg_kW|.1f} kW plus harvest")
s("answers.html","needs about {E049.rules.R2.totals.lighting_kW|.0f} kW of growth light"); s("answers.html","gives {E049.rules.R2.totals.design_kW|.1f} kW design load"); s("readiness.html","{E049.rules.R2.totals.design_kW|.1f} kW totals")
s("drawings.html","Each room drops to "+P+" of heat once lights are shed"); s("drawings.html","diode ORs up to {hi(lambda g: DR69['rows_P10'][g]['dor_A'])|.0f} A")
for t,x in (("Crop lights only, daily average","E049.rules.R2.totals.lighting_kW"),("Four growth rooms, daily average","E049.rules.R2.totals.design_kW"),("Food system, daily average: rooms and commons","E205.SB_DR82.avg_kW"),("with the rooms' days staggered as planned","E205.SB_DR82.peak_kW"),("Food system with every light on at once","peaks_e058fmt.peak_connected"),("plus harvest robots and the galley at full use","E342.kW"),("One essential bus: what keeps rooms alive","bus_kW")): s("claims.html",t+" {"+x+"|.0f}")
T="question-ledger/projects/mars-to-table/evidence/E485/tables"; d=dict(about="E-517: each typed copy of a room number and the table value it comes from; read by tools/check_room_numbers.py",tables=T,sheets_drawn_from=c.digest(os.path.join(c.ROOT,T)),sentences=S)
json.dump(d,open("room_numbers.json","w"),indent=1,ensure_ascii=False); print(len(S),"sentences",sum(len(x["at"]) for x in S),"places")
