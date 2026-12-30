#!/bin/bash
# redraw.sh PROGRAM TABLES_DIR NAME : redraw all 57 sheets with other tables, as the normal build does (label shifts and saved values), in a sandbox that links to everything else
B=/home/claude/draw_build; mkdir -p /home/claude/e520w/sb/run_$3; cd /home/claude/e520w/sb/run_$3
for b in $B/*; do n=$(basename $b); case $n in E485|E071|out_*) ;; *) ln -sfn $b $n;; esac; done
mkdir -p E485; cp -rT $2 E485/tables; cp -rT $B/E071 E071; cd E071
M2T_NUDGES=$B/nudges_FY.json M2T_PINS=$B/tools/pins_FL.json python3 ../tools/harness.py $1 /home/claude/e520w/sheets_$3 2>&1 | tail -2
