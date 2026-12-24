#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S
until grep -q "ALL DONE" out/final_a.log || grep -q "ALL DONE" out/final_b.log; do sleep 5; done
bash src/final.sh c "park1 park2" "subway1 subway2" "apartment1 apartment2"
