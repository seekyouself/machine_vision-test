#!/bin/bash
# plates_par.sh <cam>...  : convert in three processes
cd /tmp/claude-0/s/546979038065/scratchpad; export PYTHONPATH=deps/numpy:deps/requests:deps/img
printf '%s\n' "$@" | nice -n 5 xargs -P 3 -n 6 venv/bin/python /home/user/machine_vision-test/game/tools/make_plates.py out/pv /home/user/machine_vision-test/game/web/assets
