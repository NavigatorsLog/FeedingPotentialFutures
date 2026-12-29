"""Build a BioSim XML configuration of the Mars to Table food system (the crop plan named in the parameter file, 15 crew).

Element and attribute names follow BioSim's BiosimInitSchema.xsd (commit 9a45d55). Units: power W, water L,
food and biomass kg, environment volume L, 1 tick = 1 h. Weekly planting cohorts are BioSim shelves with
staggered startTick. Pepper runs as TOMATO and kale as LETTUCE because BioSim has no pepper or kale [CL];
oyster mushroom has no BioSim equivalent and is left to the Python surrogate.
v0.6.6 (E-514): the generated file names the crop plan and version from its inputs, not by hand; no flow or store changed.
v0.6.5 (E-288): design residue route (E-193 Route A, as full carbon return): Residue_Oxidizer takes up to 1.143 kg/h dry residue and 40 mol/h O2 (40 / 35 mol C per kg), returns CO2 mole for mole; with fix9 the processor sends inedible dry matter to Dry_Waste_Store and the oxidizer burns only what it receives (was a fixed 8.5 mol/h O2 to CO2 regardless of waste) [CL].
v0.6.4 (E-282): Earth_Food_Store typed cropType="WHEAT" explicitly. BioSim's schema already defaults a FoodStore to WHEAT, which BioSim counts at 3,300 kcal/kg, not the 1,000 kcal/kg that C-271 assumed; the runner now enters Earth food as design kcal / 3,300 (4,757.6 kg for 15.70 million kcal). E-277 to E-281 gave the crew 3.3 times the design's Earth calories.
v0.6.3 (E-281): O2_To_Habitat maximum 32.8 mol/h (was 16.4, twice the nominal crew need) so a runner-side controller can hold habitat O2 at a setpoint; the fixed 16.4 mol/h feed let habitat O2 slide ~0.014 kPa/day (E-280) [CL].
v0.6.2 (E-280): Greenhouse_BiomassPS biomassProducer rate 1,000,000 kg/h (was 1,000). BioSim delivers each shelf harvest only up to rate / number of shelves (BiomassProducerDefinition.pushFractionalResourceToBiomassStore, Shelf.harvest) and drops the rest; at 1,000 kg/h and 103 shelves that was 9.7 kg per harvest, so ~91% of harvested mass and its water were lost (E-279 logs). New per-shelf limit ~9,700 kg [CL].
v0.6.1 (E-278): crew food consumer limit computed at BioSim 1 kcal/g (3.92 kg/h per store) instead of the design 4.72 kcal/g (0.83 kg/h) [CL].
v0.6.0 (E-277): ConOps make-up water 59.8 kg/d (C-275, E-052 A2; design 60 kg/d C-290) = 2.4917 L/h into Potable_Water_Store from a 10,000,000 L allowance store via the Mars_Water_Makeup injector, all run including the precursor; a stand-in for Mars water supply, not a sized plant [CL].
v0.5.3 (E-276): O2_From_Growth_Rooms maximum 46.9 mol/h (was 19.2), matching the design CO2 supply at a photosynthetic quotient of 1 (E-084 CO2 46.9 mol/h) [CL].
v0.5.2 (E-275): precursor CO2 supply standing in for Mars-air capture (OI-328): Mars_CO2_ISRU injector (max 46.9 mol/h) from a 10,000,000 mol allowance store into CO2_Store, rate set by the runner before crew arrival only; a model allowance, not a sized ISRU plant [CL].
v0.5.1 (E-273): CO2_To_Growth_Rooms maximum 46.9 mol/h (was 19.2), the design CO2 supply: 4 growth modules x RO-CO2-Gn nominal flow 0.516 kg/h (E-084 R3, Cd 0.62) = 2.064 kg/h [CL choice of nominal over the 2.83 kg/h Cd-0.85 bound].
v0.5.0 (E-268): growth-room condensate on a local loop per DR-71 (E-185 option A). Greenhouse_Dehumidifier fills GH_Condensate_Store (2,000 L); GH_Condensate_Treatment (a BioSim WaterRS, the only BioSim module that turns dirty water into usable water) treats up to 100 L/h back to Potable_Water_Store, which the crop shelves draw after grey. 100 L/h = design transpiration 2,337 kg/d (C-253) / 24, rounded up [CL]. The design treatment is a 5 um filter and UV (E-187), tens of watts; BioSim's WaterRS costs 1,540 W per 4.26 L/h, so it runs on its own 36,150 W Condensate_Power_Allowance: a model artifact, not design power, kept off the design generator [CL].
v0.4.0 (E-264): grey water starts at 21,996 L, of which 16,996 L is a BioSim shelf-reservoir allowance (50 L/m2 x 339.9 m2, Shelf.java), a model artifact, not design water [CL]; grey capacity 40,000 L.
v0.3.0 (E-262): greenhouse and habitat dehumidifiers to Dirty_Water_Store (5,000 and 300 mol/h); VCCR air 5,000 mol/h at 1,100 W [CL, design sizing].
v0.2.0 (E-261): air loop connected; CO2 Injector to the growth rooms, O2 Accumulator from them, O2 Injector to the habitat, residue Incinerator, 300 kg starting CO2 store [CL, design rates].
v0.1.2 (E-051 A2): BioSim's GenericPowerConsumer cannot take a powerConsumer child (it does not implement
PowerConsumer), so greenhouse non-lighting power rides on the BiomassPS power line and the commons load on the
FoodProcessor power line; total power is unchanged.
"""
import math
VERSION = "0.6.6"
from xml.sax.saxutils import quoteattr as qa

NS = 'xmlns="http://www.traclabs.com/biosim" xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"'


def _flow(tag, store_attr, store, rate):
    return f'<{tag} {store_attr}={qa(store)} desiredFlowRates="{rate:.4f}" maxFlowRates="{rate:.4f}"/>'


def crew_people(n, scenario=None, eva_hours_per_14=8):
    """n crewPerson elements; crew changes become arrivalDate/departureDate ticks [CL]."""
    out = []
    add = []
    if scenario:
        for (t0, t1, k) in scenario.get("crew", []):
            if k > n: add.append((t0, t1, k - n))
    eva_day = 1 if eva_hours_per_14 > 8 else 0
    for i in range(n):
        dep = ""
        if scenario:
            for (t0, t1, k) in scenario.get("crew", []):
                if k < n and i >= k: dep = f' departureDate="{int(t0)}"'
        out.append((f"Crew_{i+1:02d}", 40, 75 if i % 2 == 0 else 65, "MALE" if i % 2 == 0 else "FEMALE", "", dep))
    for (t0, t1, extra) in add:
        for j in range(extra):
            dep = f' departureDate="{int(t1)}"' if t1 < 10 ** 8 else ""
            out.append((f"Visitor_{j+1:02d}", 40, 70, "MALE" if j % 2 == 0 else "FEMALE", f' arrivalDate="{int(t0)}"', dep))
    xml = []
    for name, age, w, sex, arr, dep in out:
        sched = ('<activity name="sleep" length="8" intensity="0"/><activity name="hygiene" length="1" intensity="2"/>'
                 '<activity name="exercise" length="1" intensity="5"/><activity name="eating" length="1" intensity="2"/>'
                 '<activity name="mission" length="8" intensity="3"/><activity name="health" length="1" intensity="2"/>'
                 '<activity name="maintenance" length="1" intensity="3"/><activity name="leisure" length="3" intensity="2"/>')
        xml.append(f'<crewPerson name={qa(name)} age="{age}" weight="{w}" sex="{sex}"{arr}{dep}><schedule>{sched}</schedule></crewPerson>')
    return "".join(xml)


def build(P, scenario=None, earth_food_kg=None, crop_map=None):
    """Return the XML text. P = parameters from params.json (crop areas, cycles, lighting, flows)."""
    crop_map = crop_map or P["biosim_crop_map"]
    D_h = int(round(P["mission_days"] * 24))
    shelves = []
    for c, cp in P["crops"].items():
        n = math.ceil(cp["cycle_d"] / 7)
        for k in range(n):
            shelves.append(f'<shelf cropType="{crop_map[c]}" cropArea="{cp["area_m2"] / n:.4f}" startTick="{7 * 24 * k}"/>')
    light_W = P["lighting_kW"] * 1000; nonlight_W = (P["design_kW"] - P["lighting_kW"]) * 1000; commons_W = P["commons_kW"] * 1000
    gen_W = light_W + nonlight_W + commons_W
    transp_L_h = P["transp_kg_d"] / 24
    earth_kg = earth_food_kg if earth_food_kg is not None else P["earth_food_kg_nominal"]
    food_kg_h = P["crew"] * P["demand_kcal_pp_d"] / 1.0 / 1000 / 24  # v0.6.1 (E-278): crew food limit in BioSim calorie units (1 kcal/g for FoodStore food, C-271); was earth_kcal_per_g (4.72), which held intake near 20 BioSim kg/d [CL]
    n_crew = P["crew"]
    hab_L = P["habitat_volume_L"]; gh_L = P["greenhouse_volume_L"]
    env = lambda name, vol: (f'<SimEnvironment moduleName="{name}" initialVolume="{vol:.0f}" dayLength="24">'
                             '<percentageInitialization totalPressure="56.5" o2Percentage="0.34" co2Percentage="0.0012" '
                             'nitrogenPercentage="0.6488" waterPercentage="0.01" otherPercentage="0.0"/></SimEnvironment>')
    x = [f'<?xml version="1.0" encoding="UTF-8"?><biosim {NS}>',
         f'<Globals crewsToWatch="Crew_Group" plantsToWatch="Greenhouse_BiomassPS" runTillN="{D_h}" runTillCrewDeath="false" '
         f'runTillPlantDeath="false" tickLength="1" startPaused="true">'
         f'<comment>Mars to Table food system, crop plan {P.get("plan", "not named in the parameter file")}, {P["crew"]} crew (Navigator\'s Log R&amp;D). Generated by m2t_biosim v{VERSION}.</comment></Globals>',
         '<SimBioModules>',
         '<environment>' + env("Habitat_Environment", hab_L) + env("Greenhouse_Environment", gh_L) + '<Dehumidifier moduleName="Greenhouse_Dehumidifier"><airConsumer inputs="Greenhouse_Environment" desiredFlowRates="5000" maxFlowRates="5000"/><dirtyWaterProducer outputs="GH_Condensate_Store" desiredFlowRates="100000" maxFlowRates="100000"/></Dehumidifier><Dehumidifier moduleName="Habitat_Dehumidifier"><airConsumer inputs="Habitat_Environment" desiredFlowRates="300" maxFlowRates="300"/><dirtyWaterProducer outputs="Dirty_Water_Store" desiredFlowRates="100000" maxFlowRates="100000"/></Dehumidifier></environment>',
         '<air><O2Store moduleName="O2_Store" capacity="100000" level="10000"/><CO2Store moduleName="CO2_Store" capacity="100000" level="6818"/><CO2Store moduleName="Mars_CO2_ISRU_Store" capacity="10000000" level="10000000"/>'
         '<H2Store moduleName="H2_Store" capacity="100000" level="0"/>'
         '<OGS moduleName="OGS_Backup">' + _flow("powerConsumer", "inputs", "Main_Power_Store", 4300) + _flow("potableWaterConsumer", "inputs", "Potable_Water_Store", 1)
         + _flow("O2Producer", "outputs", "O2_Store", 1000) + _flow("H2Producer", "outputs", "H2_Store", 1000) + '</OGS>'
         '<VCCR moduleName="VCCR">' + _flow("powerConsumer", "inputs", "Main_Power_Store", 1100) + _flow("airConsumer", "inputs", "Habitat_Environment", 5000)
         + _flow("airProducer", "outputs", "Habitat_Environment", 5000) + _flow("CO2Producer", "outputs", "CO2_Store", 1000) + '</VCCR></air>',
         '<framework>'
         '<Injector moduleName="Mars_Water_Makeup">' + _flow("potableWaterConsumer", "inputs", "Mars_Water_Allowance_Store", 2.4917) + _flow("potableWaterProducer", "outputs", "Potable_Water_Store", 2.4917) + '</Injector>'
         '<Injector moduleName="Mars_CO2_ISRU">' + _flow("CO2Consumer", "inputs", "Mars_CO2_ISRU_Store", 46.9) + _flow("CO2Producer", "outputs", "CO2_Store", 46.9) + '</Injector>'
         '<Injector moduleName="CO2_To_Growth_Rooms">' + _flow("CO2Consumer", "inputs", "CO2_Store", 46.9) + _flow("CO2Producer", "outputs", "Greenhouse_Environment", 46.9) + '</Injector>'
         '<Accumulator moduleName="O2_From_Growth_Rooms">' + _flow("O2Consumer", "inputs", "Greenhouse_Environment", 46.9) + _flow("O2Producer", "outputs", "O2_Store", 46.9) + '</Accumulator>'
         '<Injector moduleName="O2_To_Habitat">' + _flow("O2Consumer", "inputs", "O2_Store", 32.8) + _flow("O2Producer", "outputs", "Habitat_Environment", 32.8) + '</Injector>'
         '</framework>',
         '<water><PotableWaterStore moduleName="Potable_Water_Store" capacity="20000" level="10000"/><PotableWaterStore moduleName="Mars_Water_Allowance_Store" capacity="10000000" level="10000000"/>'
         '<GreyWaterStore moduleName="Grey_Water_Store" capacity="40000" level="21996"/><DirtyWaterStore moduleName="Dirty_Water_Store" capacity="20000" level="0"/><DirtyWaterStore moduleName="GH_Condensate_Store" capacity="2000" level="0"/>'
         '<WaterRS moduleName="GH_Condensate_Treatment">' + _flow("powerConsumer", "inputs", "Condensate_Power_Allowance_Store", 36150) + _flow("dirtyWaterConsumer", "inputs", "GH_Condensate_Store", 100) + _flow("potableWaterProducer", "outputs", "Potable_Water_Store", 100) + '</WaterRS>'
         + '<WaterRS moduleName="WaterRS">' + _flow("powerConsumer", "inputs", "Main_Power_Store", 2000) + _flow("dirtyWaterConsumer", "inputs", "Dirty_Water_Store", 200)
         + _flow("greyWaterConsumer", "inputs", "Grey_Water_Store", 200) + _flow("potableWaterProducer", "outputs", "Potable_Water_Store", 400) + '</WaterRS></water>',
         '<power><PowerStore moduleName="Condensate_Power_Allowance_Store" capacity="72300" level="36150"/><PowerPS moduleName="Condensate_Power_Allowance" generationType="NUCLEAR" upperPowerGeneration="36150">' + _flow("powerProducer", "outputs", "Condensate_Power_Allowance_Store", 36150) + '</PowerPS>'
         f'<PowerStore moduleName="Main_Power_Store" capacity="{gen_W * 2:.0f}" level="{gen_W:.0f}"/>'
         f'<PowerPS moduleName="Main_Power_Source" generationType="NUCLEAR" upperPowerGeneration="{gen_W:.0f}">' + _flow("powerProducer", "outputs", "Main_Power_Store", gen_W) + '</PowerPS>'
         '</power>',
         f'<food><FoodStore moduleName="Earth_Food_Store" capacity="{earth_kg * 1.5:.0f}" level="{earth_kg:.1f}" cropType="WHEAT"/>'
         '<FoodStore moduleName="Grown_Food_Store" capacity="20000" level="0"/>'
         '<BiomassStore moduleName="Biomass_Store" capacity="20000" level="0"/>'
         '<BiomassPS moduleName="Greenhouse_BiomassPS" autoHarvestAndReplant="true">' + "".join(shelves)
         + _flow("powerConsumer", "inputs", "Main_Power_Store", light_W + nonlight_W) + _flow("potableWaterConsumer", "inputs", "Potable_Water_Store", transp_L_h)
         + _flow("greyWaterConsumer", "inputs", "Grey_Water_Store", transp_L_h) + _flow("airConsumer", "inputs", "Greenhouse_Environment", 0)
         + _flow("dirtyWaterProducer", "outputs", "Dirty_Water_Store", transp_L_h) + _flow("biomassProducer", "outputs", "Biomass_Store", 1000000)
         + _flow("airProducer", "outputs", "Greenhouse_Environment", 0) + '</BiomassPS>'
         '<FoodProcessor moduleName="Galley_Food_Processor">' + _flow("powerConsumer", "inputs", "Main_Power_Store", commons_W)
         + _flow("biomassConsumer", "inputs", "Biomass_Store", 100) + _flow("foodProducer", "outputs", "Grown_Food_Store", 100)
         + _flow("dryWasteProducer", "outputs", "Dry_Waste_Store", 100) + _flow("waterProducer", "outputs", "Grey_Water_Store", 100) + '</FoodProcessor></food>',
         '<crew><CrewGroup moduleName="Crew_Group">' + _flow("potableWaterConsumer", "inputs", "Potable_Water_Store", 3 * n_crew)
         + _flow("airConsumer", "inputs", "Habitat_Environment", 0)
         + f'<foodConsumer inputs="Grown_Food_Store Earth_Food_Store" desiredFlowRates="{food_kg_h * 2:.4f} {food_kg_h * 2:.4f}" maxFlowRates="{food_kg_h * 2:.4f} {food_kg_h * 2:.4f}"/>'
         + _flow("dirtyWaterProducer", "outputs", "Dirty_Water_Store", 100) + _flow("greyWaterProducer", "outputs", "Grey_Water_Store", 100)
         + _flow("airProducer", "outputs", "Habitat_Environment", 0) + _flow("dryWasteProducer", "outputs", "Dry_Waste_Store", 10)
         + crew_people(n_crew, scenario, (scenario or {}).get("eva_per_14_sols_hours", 8)) + '</CrewGroup></crew>',
         '<waste><DryWasteStore moduleName="Dry_Waste_Store" capacity="1000000" level="0"/>'
         '<Incinerator moduleName="Residue_Oxidizer">' + _flow("powerConsumer", "inputs", "Main_Power_Store", 100) + _flow("dryWasteConsumer", "inputs", "Dry_Waste_Store", 1.143) + _flow("O2Consumer", "inputs", "O2_Store", 40) + _flow("CO2Producer", "outputs", "CO2_Store", 40) + '</Incinerator></waste>',
         '</SimBioModules></biosim>']
    return pretty("".join(x))


def pretty(xml_text):
    """Indent the XML one element per line. BioSim's crew loader (SimulationInitializer.createCrewPerson) reads
    node.getFirstChild().getNextSibling() as the schedule, which only works when whitespace sits before
    <schedule>; compact XML passes the schema but crashes BioSim (E-051 run 1). v0.1.1."""
    from xml.dom import minidom
    out = minidom.parseString(xml_text.encode()).toprettyxml(indent="  ", encoding="UTF-8").decode()
    return "\n".join(l for l in out.splitlines() if l.strip())
