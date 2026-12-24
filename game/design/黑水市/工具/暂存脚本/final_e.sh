#!/bin/bash
# street plates: one process, only once at most one other room render is left (the street needs ~5 GB)
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S
until grep -q "ALL DONE" out/final_a.log && grep -q "ALL DONE" out/final_b.log; do sleep 5; done
until [ $(pgrep -fc "python.*render_rooms.py") -le 2 ]; do sleep 5; done
mkdir -p out/street_final
LIMIT=3000 bash src/st.sh out/street_final 1280x720 24 2 street alley corner
for c in street alley corner; do [ -s out/street_final/$c.exr ] && echo "done $c $(date +%T)"; done
echo "ALL DONE"
