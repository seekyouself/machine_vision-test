#!/bin/bash
# final.sh <tag> cams... : one process per room so a failure costs one room
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export LIMIT=1500 SIZE=1280x720; t=$1; shift
for r in "$@"; do bash src/ir.sh 24 2 $r > out/final_$t.last 2>&1; echo "done $r $(date +%T)" >> out/final_$t.log; done
echo "ALL DONE" >> out/final_$t.log
