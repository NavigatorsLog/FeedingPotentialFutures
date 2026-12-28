#!/bin/bash
# build.sh PROGRAM OUTDIR NUDGES PINS
cd /home/claude/draw_build/E071 && M2T_NUDGES=$3 M2T_PINS=$4 python3 -W ignore ../tools/harness.py $1 $2 > $2.log 2>&1 < /dev/null; tail -${5:-25} $2.log | cut -c1-200
