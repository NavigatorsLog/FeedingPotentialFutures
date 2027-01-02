# E-568: both old reach tests with and without the rule. bash run_all.sh TAG [PLANT]
T=$1; export PLANT=$2 PYTHONPATH=/home/claude/e563w CLOUDS=/home/claude/e568w/clouds_new INPUTS=inputs_E568.json DUMP=/tmp/dl_568 JOINRULE=1; W=/home/claude/e568w; cd /home/claude/e563w
for g in G1 G2 G3 G4; do ROOMS=$g python3 $W/run563j.py $W/r563_${T}_$g.json > $W/r563_${T}_$g.log 2>&1; done &
cd /home/claude/e564w; for g in G1 G2 G3 G4; do python3 $W/reach564j.py $W/clouds_new $W/r564_${T}_$g.json no $g > $W/r564_${T}_$g.log 2>&1; done; wait; echo done > $W/done_$T
