#!/bin/bash
# E-472: rebuild the project's patched BioSim (fix10). Usage: build_biosim.sh <repo evidence folder> <work folder>
# AI safety gate not yet passed; human review required (DR-25). Needs git, Java 21 and Maven.
set -e; E=$(realpath "$1"); mkdir -p "$2"; cd "$2"
git clone https://github.com/scottbell/biosim src; cd src; git checkout -q 9a45d55
for p in E266/biosim_counters2 E266/biosim_expfix E267/biosim_dh_setpoint E270/biosim_foodstore_fix E271/biosim_waterproducer_fix E274/biosim_crew_arrival E284/xfrt_bvad E285/food_scale E285/serving_fix E287/crop_cumulative E288/residue_route E289/biomass_store_water; do
  # E-287's patch is the combined change for these three files, so they go back to the original first
  if [ $p = E287/crop_cumulative ]; then git checkout -q -- src/com/traclabs/biosim/server/simulation/food/{DryBean,Peanut,SweetPotato}.java; fi
  git apply "$E/$p.patch"
done
mvn -q -DskipTests package; cp target/biosim-2.0.0-jar-with-dependencies.jar ../biosim_fix10.jar; echo built biosim_fix10.jar
