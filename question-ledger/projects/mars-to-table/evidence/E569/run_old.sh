export PYTHONPATH=/home/claude/e563w CLOUDS=/home/claude/e569w/clouds_new INPUTS=inputs_E568.json DUMP=/tmp/dl_569 JOINRULE=1; W=/home/claude/e568w; O=/home/claude/e569w; rm -f $O/old_done
cd /home/claude/e563w; for g in G1 G2 G3 G4; do ROOMS=$g python3 $W/run563j.py $O/r563_$g.json > $O/r563_$g.log 2>&1; done
cd /home/claude/e564w; for g in G1 G2 G3 G4; do python3 $W/reach564j.py $O/clouds_new $O/r564_$g.json no $g > $O/r564_$g.log 2>&1; done; echo done > $O/old_done
