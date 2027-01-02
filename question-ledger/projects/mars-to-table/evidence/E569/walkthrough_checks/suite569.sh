O=$1; C=/home/claude/e569w/chk; EV=/home/claude/feedingpotentialfutures/question-ledger/projects/mars-to-table/evidence; mkdir -p $C; rm -f $C/done; touch $C/steps
run() { n=$1; shift; grep -q "^$n ok" $C/steps && return; echo "$n start $(date +%H:%M:%S)" >> $C/steps; "$@"; echo "$n ok $(date +%H:%M:%S)" >> $C/steps; }
through() { cd /home/claude/e569w; timeout 1100 python3 through_E569.py $O $C/through.json > $C/through.log 2>&1; }
walk() { cd /home/claude/e547w; timeout 700 python3 walk_E548.py $O $C/walk_E548.json > $C/walk.log 2>&1; }
walk480() { cd /home/claude/e550w; timeout 900 python3 /home/claude/e502_walk/walk_check_E480.py $O $C/walk_check.json > $C/walk_check.log 2>&1; }
load() { timeout 700 python3 $EV/E528/load.py $O $C/load.json > $C/load.log 2>&1; }
tap() { cd /home/claude/e544w; timeout 1200 python3 /home/claude/e547w/tap_E547.py $O $C/tap.json > $C/tap.log 2>&1; }
verify() { cd /home/claude/e502_walk; timeout 1200 python3 verify_E560.py /home/claude/feedingpotentialfutures $O $C/verify.json > $C/verify.log 2>&1; }
areas() { cd /home/claude/e547w; timeout 600 python3 areas_E547.py $O $C/areas_E547.json > $C/areas.log 2>&1; }
signs() { cd /home/claude/e566w; timeout 590 python3 signs566.py $O $C/signs_E555.json > $C/signs.log 2>&1; }
rib() { timeout 600 python3 $EV/E531/rib_check.py $O $C/rib.json '{"G1":[[1,6]],"G2":[[1,5],[-1,6]],"G3":[[-1,6]],"G4":[[1,6]],"C1":[[-1,5.5]]}' > $C/rib.log 2>&1; }
way() { timeout 600 python3 $EV/E531/way_check.py $O $C/way.json > $C/way.log 2>&1; }
ends() { rm -rf /tmp/dl_569s; timeout 600 python3 /home/claude/e525w/dump_lines.py $O /tmp/dl_569s > $C/dump.log 2>&1; timeout 400 python3 /home/claude/e525w/ends.py /tmp/dl_569s $C/ends.json app=/home/claude/e502_walk/src/app.js > $C/ends.log 2>&1; }
model() { cd /home/claude/e546w/ev; timeout 900 python3 model_check.py $O $C/model_E546.json > $C/model_E546.log 2>&1; }
light() { cd /home/claude/e547w; for s in mars moon; do timeout 500 python3 /home/claude/e547w/light569.py $O $C/light_$s.json $s; done > $C/light.log 2>&1; }
for s in ends verify load through walk walk480 tap areas signs rib way model light; do run $s $s; done; date > $C/done
