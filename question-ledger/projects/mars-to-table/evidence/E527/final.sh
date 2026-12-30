O=/home/claude/e502_walk/${1:-out_e527}; W=/home/claude/e527w; C=$W/chk; date > $C/start
cd $W; python3 same.py $O same_new.json > $C/same_new.log 2>&1; python3 load.py $O load.json > $C/load.log 2>&1
python3 stage_check_E528.py $O $C/stage.json > $C/stage.log 2>&1; python3 soil_check_E528.py $O $C/soil.json > $C/soil.log 2>&1
cd /home/claude/e502_walk; python3 verify_E528.py /home/claude/feedingpotentialfutures $O $C/verify.json > $C/verify.log 2>&1; python3 floor_check_E504.py $O $C/floor.json > $C/floor.log 2>&1; python3 walk_check_E480.py $O $C/walk.json > $C/walk.log 2>&1; python3 xo_check_E482.py $O $C/xo.json > $C/xo.log 2>&1
cd $W; python3 /home/claude/e524w/tap_E524.py $O $W/tap.json > $C/tap.log 2>&1
python3 /home/claude/e525w/dump_lines.py $O /tmp/dl_e527 > $C/dump.log 2>&1; python3 /home/claude/e525w/ends.py /tmp/dl_e527 $W/ends.json app=/home/claude/e502_walk/src/app.js > $C/ends.log 2>&1; python3 /home/claude/e524w/sound_E524.py /tmp/dl_e527 $W/sound.json > $C/sound.log 2>&1; python3 /home/claude/e524w/ground.py /tmp/dl_e527 $W/ground.json > $C/ground.log 2>&1; date > $C/done
