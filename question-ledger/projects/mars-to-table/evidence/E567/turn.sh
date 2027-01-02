# build, dump, float, ends
cd /home/claude/e567w; bash /home/claude/e502_walk/build.sh /home/claude/feedingpotentialfutures /home/claude/e567w/out > build.log 2>&1 || tail -5 build.log; rm -rf /tmp/dl_567; python3 /home/claude/e525w/dump_lines.py out /tmp/dl_567 > /tmp/d567.log 2>&1; python3 /home/claude/e558w/floats.py /tmp/dl_567 C1 floats.json 2>/dev/null | cut -c1-230
python3 /home/claude/e525w/ends.py /tmp/dl_567 ends.json app=/home/claude/e502_walk/src/app.js > ends.log 2>&1; python3 cmp_ends.py
