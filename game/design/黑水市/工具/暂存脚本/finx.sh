#!/bin/bash
# finx.sh <tag> "cam cam" "cam" ... ; X = first the missing street corner
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export SIZE=1280x720; t=$1; shift
[ $t = x ] && LIMIT=1200 bash src/st.sh out/street_final 1280x720 24 2 corner > out/finx_corner.log 2>&1 && echo "done corner $(date +%T)" >> out/finx_$t.log
for r in "$@"; do LIMIT=1700 bash src/ir.sh 24 2 $r > out/finx_$t.last 2>&1; echo "done $r $(date +%T)" >> out/finx_$t.log; done; echo "ALL DONE" >> out/finx_$t.log
