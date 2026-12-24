#!/bin/bash
S=/tmp/claude-0/s/546979038065/scratchpad; G=/home/user/machine_vision-test/game/tools; cd $S
export PYTHONPATH=deps/numpy:deps/requests:deps/img PYTHONWARNINGS=ignore
n=$1; shift
timeout 280 venv/bin/python $G/build_street.py assets out --cam "$@" --size ${SIZE:-960x540} --samples $n > out/draft.log 2>&1 || tail -8 out/draft.log
for c in "$@"; do timeout 30 venv/bin/python $G/grade.py out/$c.exr out/$c.png 2>&1 | tail -3 & done; wait
