#!/bin/bash
# cov.sh <room>...   blind-spot map and colliders of finished sets (tools/cover.py), queued like prev.sh. Colliders go to S/pv/solids_<room>.json
S=/tmp/claude-0/s/546979038065/scratchpad; cd $S; export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
while :; do for k in 1 2; do exec 9>pv/slot$k; flock -n 9 && break 2; done; sleep 1; done
for r in "$@"; do timeout ${LIMIT:-900} venv/bin/python /home/user/machine_vision-test/game/tools/cover.py assets pv/solids_$r.json $r --solids 2>&1 | grep -vE "^\s*$|render  " | tail -80; done
