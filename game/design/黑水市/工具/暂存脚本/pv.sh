#!/bin/bash
# pv.sh <samples> <threads> cams... : quick look, kept apart from the finals in out/
S=/tmp/claude-0/s/546979038065/scratchpad; G=/home/user/machine_vision-test/game/tools; cd $S
export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
n=$1; th=$2; shift 2; l=out/pv/$1.log
timeout ${LIMIT:-240} venv/bin/python $G/render_rooms.py assets out/pv --cam "$@" --size ${SIZE:-640x360} --samples $n --threads $th > $l 2>&1 || grep -vE "render  |^$" $l | tail -6
for c in "$@"; do timeout 30 venv/bin/python $G/grade.py out/pv/$c.exr out/pv/$c.png 2>&1 | tail -1; done
