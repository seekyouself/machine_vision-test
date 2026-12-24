cd /tmp/claude-0/s/546979038065/scratchpad; rm -f out/pvq.done
for g in "theatre1 theatre2" "tunnel1" "basin2" "ward2" "pier2" "police1 police2" "squad2" "pharm1" "avenue1 avenue2 avenue3"; do bash src/pv.sh 5 2 $g; done; touch out/pvq.done
