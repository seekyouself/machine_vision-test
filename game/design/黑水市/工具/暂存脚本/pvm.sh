#!/bin/bash
# pvm.sh <sheet> "cams of job 1" "cams of job 2" : two previews side by side, then a contact sheet
cd /tmp/claude-0/s/546979038065/scratchpad; n=$1; a=$2; b=$3
bash src/pv.sh ${SMP:-5} 2 $a & [ -n "$b" ] && bash src/pv.sh ${SMP:-5} 2 $b & wait
PYTHONPATH=deps/img venv/bin/python src/pvs.py $n $a $b
